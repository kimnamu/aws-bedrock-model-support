"""Offline checks for src/catalog.py, src/lifecycle.py, src/regions_md.py and src/seo_pages.py. Run: python3 -m unittest discover -s tests -q"""
import json, os, sys, unittest, urllib.error

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import catalog, lifecycle, readme_md, regions_md, seo_pages  # noqa: E402  diff-guard-ok: import must follow the sys.path insert above

ARN = "arn:aws:bedrock:{}::foundation-model/{}"


def fm(mid, provider="Amazon", types=("ON_DEMAND",)):
    return {"modelId": mid, "modelName": mid.split(".")[1], "providerName": provider, "inferenceTypesSupported": list(types),
            "modelLifecycle": {"status": "ACTIVE"}}


def ip(pid, name, mid, dests):
    return {"inferenceProfileId": pid, "inferenceProfileName": name,
            "models": [{"modelArn": ARN.format(d, mid)} for d in dests]}


class Catalog(unittest.TestCase):
    def setUp(self):
        self.regions = catalog.REGIONS
        catalog.REGIONS = ["us-east-1", "us-west-2", "eu-west-1"]

    def tearDown(self):
        catalog.REGIONS = self.regions

    def run_build(self, answers, old=None, life=None):
        def fetch(r):
            a = answers[r]
            if isinstance(a, Exception):
                raise a
            return a
        return catalog.build(fetch, old, life)

    def test_per_source_destinations(self):
        d = self.run_build({
            "us-east-1": ([fm("amazon.nova-lite-v1:0")], [ip("us.amazon.nova-lite-v1:0", "US Nova Lite", "amazon.nova-lite-v1:0", ["us-east-1", "us-east-2"])]),
            "us-west-2": ([fm("amazon.nova-lite-v1:0")], [ip("us.amazon.nova-lite-v1:0", "US Nova Lite", "amazon.nova-lite-v1:0", ["us-east-1", "us-east-2", "us-west-2"])]),
            "eu-west-1": urllib.error.HTTPError("u", 403, "x", {}, None),
        })
        p = d["profiles"]["us.amazon.nova-lite-v1:0"]
        self.assertEqual(p["to_by_from"], {"us-east-1": ["us-east-1", "us-east-2"], "us-west-2": ["us-east-1", "us-east-2", "us-west-2"]})
        self.assertEqual(p["to"], ["us-east-1", "us-east-2", "us-west-2"])
        self.assertEqual(d["skipped_regions"], {"eu-west-1": 403})

    def test_global_profile_has_no_per_source_list(self):
        g = {"inferenceProfileId": "global.amazon.nova-lite-v1:0", "inferenceProfileName": "Global Nova Lite",
             "models": [{"modelArn": "arn:aws:bedrock:::foundation-model/amazon.nova-lite-v1:0"}, {"modelArn": ARN.format("us-east-1", "amazon.nova-lite-v1:0")}]}
        d = self.run_build({r: ([fm("amazon.nova-lite-v1:0")], [g]) for r in catalog.REGIONS})
        self.assertNotIn("to_by_from", d["profiles"]["global.amazon.nova-lite-v1:0"])

    def test_profile_only_model_gets_stub(self):
        prof = [ip("us.amazon.ergo-1.0", "US Amazon Ergo 1.0", "amazon.ergo-1.0", ["us-east-1", "us-west-2"]),
                ip("us.meta.llama3-2-1b-instruct-v1:0", "US Meta Llama 3.2 1B Instruct", "meta.llama3-2-1b-instruct-v1:0", ["us-east-1"])]
        life = {"models": {"meta.llama3-2-1b-instruct-v1:0": [{"regions": ["us-east-1"], "legacy": "2026-01-01", "eol": "2026-07-01", "extended": None}]}}
        d = self.run_build({r: ([fm("amazon.nova-lite-v1:0"), fm("meta.llama3-1-8b-instruct-v1:0", "Meta")], prof) for r in catalog.REGIONS}, life=life)
        s = d["models"]["amazon.ergo-1.0"]
        self.assertTrue(s["profile_only"])
        self.assertEqual((s["name"], s["provider"], s["regions"], s["profiles"]), ("Ergo 1.0", "Amazon", {}, ["us.amazon.ergo-1.0"]))
        self.assertEqual(s["input"], [])
        old = d["models"]["meta.llama3-2-1b-instruct-v1:0"]
        self.assertEqual((old["status"], old["eol"], old["provider"]), ("LEGACY", "2026-07-01", "Meta"))

    def test_timeout_retries_once_then_carries_forward(self):
        calls = []
        good = ([fm("amazon.nova-lite-v1:0")], [ip("us.amazon.nova-lite-v1:0", "US Nova Lite", "amazon.nova-lite-v1:0", ["us-east-1", "us-west-2"])])
        first = self.run_build({r: good for r in catalog.REGIONS})

        def fetch(r):
            calls.append(r)
            if r == "us-west-2":
                raise TimeoutError("timed out")
            return good
        d = catalog.build(fetch, first, None)
        self.assertIn("us-west-2", d["regions"])
        self.assertEqual(d["stale"], {"us-west-2": d["generated_at"]})
        self.assertIn("us-west-2", d["models"]["amazon.nova-lite-v1:0"]["regions"])
        self.assertEqual(d["profiles"]["us.amazon.nova-lite-v1:0"]["to_by_from"]["us-west-2"], ["us-east-1", "us-west-2"])
        d["stale"]["us-west-2"] = "2026-12-08T00:00:00Z"
        again = catalog.build(fetch, d, None, now=catalog.parse_t("2026-12-08T05:00:00Z"))  # stays stale since the first miss
        self.assertEqual(again["stale"], {"us-west-2": "2026-12-08T00:00:00Z"})
        late = catalog.build(fetch, d, None, now=catalog.parse_t("2026-12-08T07:00:00Z"))  # past the limit: stop pretending
        self.assertEqual(late["stale"], {})
        self.assertEqual(late["skipped_regions"], {"us-west-2": "timed out"})
        self.assertNotIn("us-west-2", late["models"]["amazon.nova-lite-v1:0"]["regions"])

    def test_fresh_facts_win_over_stale(self):
        ok = lambda st: ([{**fm("amazon.nova-lite-v1:0"), "modelLifecycle": {"status": st}}], [])
        first = self.run_build({r: ok("ACTIVE") for r in catalog.REGIONS})
        d = self.run_build({"us-east-1": TimeoutError("timed out"), "us-west-2": ok("LEGACY"), "eu-west-1": ok("LEGACY")}, old=first)
        self.assertEqual(d["models"]["amazon.nova-lite-v1:0"]["status"], "LEGACY")
        self.assertEqual(d["regions"], catalog.REGIONS)

    def test_global_profile_keeps_stale_destination(self):
        g = {"inferenceProfileId": "global.x.m", "inferenceProfileName": "Global M",
             "models": [{"modelArn": "arn:aws:bedrock:::foundation-model/x.m"}]}
        first = self.run_build({r: ([fm("x.m")], [{**g, "models": g["models"] + [{"modelArn": ARN.format(r, "x.m")}]}]) for r in catalog.REGIONS})
        d = self.run_build({"us-east-1": TimeoutError("t"), "us-west-2": ([fm("x.m")], [{**g, "models": g["models"] + [{"modelArn": ARN.format("us-west-2", "x.m")}]}]),
                            "eu-west-1": ([], [])}, old=first)
        self.assertIn("us-east-1", d["profiles"]["global.x.m"]["to"])

    def test_stub_with_undated_docs_entry(self):
        life = {"models": {"x.gone": [{"regions": ["us-east-1"], "legacy": None, "eol": None, "extended": None}]}}
        d = self.run_build({r: ([fm("amazon.a")], [ip("us.x.gone", "US Gone", "x.gone", ["us-east-1"])]) for r in catalog.REGIONS}, life=life)
        self.assertEqual((d["models"]["x.gone"]["status"], d["models"]["x.gone"]["eol"]), ("LEGACY", None))

    def test_fetch_retries_transient_once_not_403(self):
        calls, real = [], catalog.get

        def get(r, path):
            calls.append(path)
            if len(calls) == 1:
                raise TimeoutError("timed out")
            if r == "eu-west-1":
                raise urllib.error.HTTPError("u", 403, "x", {}, None)
            if r == "us-west-2" and len(calls) == 3:
                raise urllib.error.HTTPError("u", 429, "slow down", {}, None)
            return {"modelSummaries": []} if path == "foundation-models" else {"inferenceProfileSummaries": []}
        catalog.get = get
        try:
            self.assertEqual(catalog.fetch("us-east-1"), ([], []))
            self.assertEqual(calls[0], calls[1])
            calls.clear(); calls.append("x")
            with self.assertRaises(urllib.error.HTTPError):
                catalog.fetch("eu-west-1")
            self.assertEqual(len(calls), 2)  # the 403 is not retried
            calls.clear(); calls.append("x"); calls.append("y")
            self.assertEqual(catalog.fetch("us-west-2"), ([], []))  # the 429 is
        finally:
            catalog.get = real

    def test_timeout_without_old_data_is_skipped(self):
        d = self.run_build({"us-east-1": ([], []), "us-west-2": TimeoutError("timed out"), "eu-west-1": ([], [])})
        self.assertEqual(d["skipped_regions"], {"us-west-2": "timed out"})
        self.assertEqual(d["stale"], {})


DOC = """
**Models with a scheduled EOL date**
- **Anthropic**
  - **Model name:** Claude 3 Haiku
  - **Model ID:** anthropic.claude-3-haiku-20240307-v1:0
  - **Regions:** ap-northeast-2, ap-south-1 / **Legacy date:** October 10, 2026 / **EOL date:** November 13, 2026 / **Public extended access start date:** October 10, 2026
  - **Regions:** ca-central-1 / **Legacy date:** October 15, 2026 / **EOL date:** November 27, 2026 / **Public extended access start date:** October 15, 2026
- **AI21 Labs**
  - **Model name:** Jamba 1.5 Mini
  - **Model ID:** ai21.jamba-1-5-mini-v1:0
  - **Regions:** us-east-1
  - **Legacy date:** May 26, 2026
  - **EOL date:** November 26, 2026
  - **Public extended access start date:** August 26, 2026

- **DeepSeek**
  - **Model name:** DeepSeek V3
  - **Model ID:** deepseek.v3-v1:0 (bedrock-runtime), deepseek.v3.1 (bedrock-mantle)
  - **Regions:** us-west-2
  - **Legacy date:** September 1, 2026
  - **EOL date:** March 1, 2027
  - **Public extended access start date:** December 1, 2026

**Customized Models and Lifecycle Behavior**
"""


class Lifecycle(unittest.TestCase):
    def test_parse_both_layouts(self):
        m = lifecycle.parse(DOC)
        self.assertEqual(m["anthropic.claude-3-haiku-20240307-v1:0"], [
            {"regions": ["ap-northeast-2", "ap-south-1"], "legacy": "2026-10-10", "eol": "2026-11-13", "extended": "2026-10-10"},
            {"regions": ["ca-central-1"], "legacy": "2026-10-15", "eol": "2026-11-27", "extended": "2026-10-15"}])
        self.assertEqual(m["deepseek.v3-v1:0"], m["deepseek.v3.1"])
        self.assertEqual(m["deepseek.v3-v1:0"][0]["eol"], "2027-03-01")
        self.assertEqual(m["ai21.jamba-1-5-mini-v1:0"], [{"regions": ["us-east-1"], "legacy": "2026-05-26", "eol": "2026-11-26", "extended": "2026-08-26"}])


class RegionsMd(unittest.TestCase):
    def test_table_has_active_rows_only(self):
        cat = {"generated_at": "2026-12-08T00:00:00Z", "regions": ["us-east-1", "ap-northeast-2"], "profiles": {
            "apac.x.b": {"from": ["ap-northeast-2"], "scope": "apac", "to": [], "models": ["x.b"]}},
            "models": {
                "x.a": {"name": "A", "provider": "X", "status": "ACTIVE", "released": "2026-01-01", "regions": {"us-east-1": ["ON_DEMAND"]}},
                "x.b": {"name": "B", "provider": "X", "status": "ACTIVE", "released": "2026-02-01", "regions": {}, "profiles": ["apac.x.b"]},
                "x.c": {"name": "C", "provider": "X", "status": "LEGACY", "released": "2025-01-01", "regions": {"us-east-1": ["ON_DEMAND"]}},
                "x.d": {"name": "D", "provider": "X", "status": "ACTIVE", "released": "2025-01-01", "regions": {"us-east-1": ["PROVISIONED"]}}}}
        md = regions_md.render(cat)
        seoul = md.split("## ap-northeast-2")[1]
        self.assertIn("| B | X | `apac.x.b` | APAC profile |", seoul)
        self.assertNotIn("| A |", seoul)
        us = md.split("## us-east-1")[1].split("## ")[0]
        self.assertIn("| A | X | `x.a` | in-region |", us)
        self.assertNotIn("| C |", md)
        self.assertNotIn("| D |", md)

        return cat

    def test_seo_pages(self):
        cat = self.test_table_has_active_rows_only()
        cat["models"]["x.a"]["name"] = "A <b>"
        out = seo_pages.build(cat, {"region": "us-east-1", "measured_at": "t", "models": {
            "x.a": {"baseline": "", "via": "x.a", "results": {"temperature": [False, "400"]}}}})
        self.assertEqual(sorted(out), ["model/index.html", "model/x.a/index.html", "model/x.b/index.html", "region/ap-northeast-2/index.html",
                                       "region/index.html", "region/us-east-1/index.html", "sitemap.xml"])
        self.assertIn("<code>apac.x.b</code>", out["region/ap-northeast-2/index.html"])
        self.assertNotIn("x.a", out["region/ap-northeast-2/index.html"])
        a = out["model/x.a/index.html"]
        self.assertIn("A &lt;b&gt;", a)
        self.assertIn("<td>temperature</td><td>rejected</td>", a)
        self.assertIn("aws-bedrock-model-support/model/x.b/</loc>", out["sitemap.xml"])
        self.assertEqual(seo_pages.slug("amazon.nova-lite-v1:0"), "amazon.nova-lite-v1-0")



class ReadmeMd(unittest.TestCase):
    def test_block(self):
        cat = {"generated_at": "2026-12-20T00:00:00Z", "regions": ["us-east-1", "ap-northeast-2"], "profiles": {
            "us.a.opus-2": {"from": ["us-east-1"], "scope": "us", "to": [], "models": ["a.opus-2"]},
            "global.a.opus-2": {"from": ["us-east-1", "ap-northeast-2"], "scope": "global", "to": [], "models": ["a.opus-2"]}},
            "models": {
                "a.opus-1": {"name": "Claude Opus 1", "provider": "A", "status": "ACTIVE", "released": "2026-01-01", "output": ["TEXT"], "converse": True,
                             "regions": {"us-east-1": ["ON_DEMAND"]}},
                "a.opus-2": {"name": "Claude Opus 2", "provider": "A", "status": "ACTIVE", "released": "2026-12-01", "output": ["TEXT"], "converse": True,
                             "regions": {}, "profiles": ["us.a.opus-2", "global.a.opus-2"]},
                "a.old": {"name": "Old", "provider": "A", "status": "LEGACY", "legacy": "2026-06-01", "eol": "2027-01-01T00:00:00Z", "output": ["TEXT"],
                          "converse": True, "regions": {}}}}
        probes = {"region": "us-east-1", "measured_at": "2026-12-19T00:00Z", "models": {
            "a.opus-2": {"baseline": "", "results": {"temperature": [False, "400"], "top_p": [False, "400"], "tool_forced": [True, ""]}}}}
        out = readme_md.render(cat, probes, {}, "en")
        self.assertIn("| Claude Opus 2<br>`a.opus-2` | `us.` | — | — | — | — | `global.` | — | — |", out)  # newest of the family, prefix only
        self.assertNotIn("Claude Opus 1 |", out.split("### How")[0])
        self.assertIn("| `temperature`, `topP` | Claude Opus 2 | 1 of 1 |", out)  # identical rejections share a row
        self.assertIn("| Old | `a.old` | 2026-06-01 | 2027-01-01 | API |", out)
        self.assertNotIn("generated_at", out)
        page = "intro\n<!-- generated:start -->\nold\n<!-- generated:end -->\nrest"
        self.assertEqual(readme_md.splice(page, "X"), "intro\nX\nrest")
        self.assertEqual(readme_md.family("GPT-6.3 Astra"), "GPT Astra")


class DataContract(unittest.TestCase):
    def test_every_catalog_field_is_documented(self):
        root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
        with open(os.path.join(root, "DATA.md")) as f:
            doc = f.read()
        with open(os.path.join(root, "docs", "data", "catalog.json")) as f:
            cat = json.load(f)
        keys = set(cat) | {k for m in cat["models"].values() for k in m} | {k for p in cat["profiles"].values() for k in p}
        self.assertEqual(sorted(k for k in keys if f"`{k}`" not in doc), [], "add these catalog.json fields to DATA.md")


if __name__ == "__main__":
    unittest.main()
