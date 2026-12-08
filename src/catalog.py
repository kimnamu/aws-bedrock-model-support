#!/usr/bin/env python3
"""Build docs/data/catalog.json from the Bedrock control plane.

For every region that answers, calls ListFoundationModels and ListInferenceProfiles
(SYSTEM_DEFINED) and keeps only public catalog facts: model metadata, how each model
can be invoked per region (on-demand vs inference profile), and where each
cross-region profile can be called from and routes to.

Auth: AWS_BEARER_TOKEN_BEDROCK (a Bedrock API key). Stdlib only.
Account-scoped fields (profile ARNs carry the caller's account ID) are dropped,
and the output is checked for any 12-digit number before it is written.

usage: python3 src/catalog.py [out.json]
"""
import datetime, json, os, re, sys, urllib.error, urllib.parse, urllib.request

REGIONS = [  # commercial regions; opt-in regions that return 403 are skipped and reported
    "us-east-1", "us-east-2", "us-west-1", "us-west-2", "ca-central-1", "sa-east-1",
    "eu-central-1", "eu-west-1", "eu-west-2", "eu-west-3", "eu-north-1", "eu-south-1", "eu-south-2", "eu-central-2",
    "ap-northeast-1", "ap-northeast-2", "ap-northeast-3", "ap-south-1", "ap-south-2",
    "ap-southeast-1", "ap-southeast-2", "ap-southeast-3", "ap-southeast-4", "ap-southeast-5", "ap-southeast-7",
    "ap-east-2", "ca-west-1", "il-central-1", "me-central-1", "mx-central-1",
]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "data", "catalog.json")
LIFE = os.path.join(os.path.dirname(OUT), "lifecycle.json")  # AWS docs lifecycle table (src/lifecycle.py), optional


def get(region, path):
    req = urllib.request.Request(f"https://bedrock.{region}.amazonaws.com/{path}",
                                 headers={"Authorization": "Bearer " + os.environ["AWS_BEARER_TOKEN_BEDROCK"]})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def profiles(region):
    out, token = [], None
    while True:
        q = "inference-profiles?maxResults=1000&type=SYSTEM_DEFINED" + (f"&nextToken={urllib.parse.quote(token)}" if token else "")
        d = get(region, q)
        out += d.get("inferenceProfileSummaries", [])
        token = d.get("nextToken")
        if not token:
            return out


def arn_region(arn):
    return arn.split(":")[3]


def reasoning(schema):
    """additionalRequestFieldsSchema is a JSON string; pull the effort/reasoning enum and the sampling flag."""
    try:
        s = json.loads(schema or "{}")
    except ValueError:
        return None, [], False
    hide = bool(s.pop("hideSamplingParameter", False))
    for key, v in s.items():
        node = v.get("effort", v) if isinstance(v, dict) else {}
        if isinstance(node, dict) and node.get("enum"):
            path = f"{key}.effort" if "effort" in v else key
            return path, node["enum"], hide
    return None, [], hide


def model_facts(m):
    cv, api, feat, life = m.get("converse") or {}, m.get("inferenceAPIsSupported") or {}, m.get("featuresSupported") or {}, m.get("modelLifecycle") or {}
    rpath, levels, hide = reasoning(cv.get("additionalRequestFieldsSchema"))
    return {
        "name": m.get("modelName"), "provider": m.get("providerName"), "family": m.get("modelFamily"),
        "input": m.get("inputModalities") or [], "output": m.get("outputModalities") or [],
        "status": life.get("status"), "released": life.get("startOfLifeTime"), "legacy": life.get("legacyTime"),
        "extended": life.get("publicExtendedAccessTime"), "eol": life.get("endOfLifeTime"),
        "max_tokens": cv.get("maxTokensMaximum"), "default_max_tokens": cv.get("maxTokensDefault"),
        "system_role": cv.get("systemRoleSupported"), "images": cv.get("userImageTypesSupported") or [],
        "documents": cv.get("userDocumentTypesSupported") or [], "videos": cv.get("userVideoTypesSupported") or [],
        "reasoning_field": rpath, "reasoning_levels": levels, "no_sampling": hide,
        "streaming": bool(m.get("responseStreamingSupported")),
        "converse": bool((api.get("converse") or {}).get("sync")),
        "openai_chat": bool(api.get("openAiChatCompletions")), "openai_responses": bool(api.get("openAiResponses")),
        "prompt_caching": bool(feat.get("promptCaching")), "count_tokens": bool(feat.get("countTokens")),
        "batch": bool((feat.get("batchInference") or {}).get("inRegion") or (feat.get("batchInference") or {}).get("crossRegion")),
        "guardrails": bool(m.get("guardrailsSupported")), "customization": m.get("customizationsSupported") or [],
    }


TRANSIENT = (urllib.error.URLError, TimeoutError, OSError)
STALE_HOURS = 6  # keep a silent region's last good data this long, then report it as skipped
retryable = lambda code: code >= 500 or code == 429
parse_t = lambda s: datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


def fetch(r):
    """One region's raw answers. A timeout or 5xx is retried once; 4xx (opt-in region not enabled) is not."""
    for attempt in (1, 2):
        try:
            return get(r, "foundation-models").get("modelSummaries", []), profiles(r)
        except urllib.error.HTTPError as e:
            if not retryable(e.code) or attempt == 2:
                raise
        except TRANSIENT:
            if attempt == 2:
                raise


def stub(mid, e, providers, life):
    """A model that only shows up inside inference profiles (ListFoundationModels lists it nowhere)."""
    name = re.sub(r"^(US|EU|APAC|JP|AU|IN|CA|Global|GLOBAL|US-GOV)\s+", "", e["name"] or mid)
    provider = providers.get(mid.split(".")[0], mid.split(".")[0])
    name = name[len(provider) + 1:] if name.startswith(provider + " ") else name
    s = {**model_facts({}), "name": name, "provider": provider,
         "regions": {}, "profile_only": True}
    docs = (life or {}).get("models", {}).get(mid)
    if docs:  # AWS lists it as Legacy/EOL: say so instead of presenting it as a current model
        s.update(status="LEGACY", legacy=min((d["legacy"] for d in docs if d["legacy"]), default=None),
                 eol=max((d["eol"] for d in docs if d["eol"]), default=None), extended=min((d["extended"] for d in docs if d["extended"]), default=None))
    return s


def build(fetch=fetch, old=None, life=None, now=None):
    models, prof, ok, skipped, stale, late = {}, {}, [], {}, {}, []
    old, now = old or {}, now or datetime.datetime.now(datetime.timezone.utc)
    stamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    for r in REGIONS:
        try:
            fms, ips = fetch(r)
        except urllib.error.HTTPError as e:
            if not retryable(e.code):
                skipped[r] = e.code
                continue
            err = e.code
        except TRANSIENT as e:
            err = str(getattr(e, "reason", e))[:40]
        else:
            ok.append(r)
            for m in fms:
                entry = models.setdefault(m["modelId"], {**model_facts(m), "regions": {}})
                entry["regions"][r] = sorted(m.get("inferenceTypesSupported") or [])
            for p in ips:
                e = prof.setdefault(p["inferenceProfileId"], {"name": p.get("inferenceProfileName"), "from": [], "to": set(), "models": set(), "by": {}})
                e["from"].append(r)
                dests = e["by"].setdefault(r, set())
                for x in p.get("models") or []:
                    if arn_region(x["modelArn"]):          # global profiles also list a region-less ARN (arn:aws:bedrock:::...) meaning "any region"
                        dests.add(arn_region(x["modelArn"]))
                    e["models"].add(x["modelArn"].rsplit("/", 1)[-1])
            continue
        since = (old.get("stale") or {}).get(r) or stamp  # first run this region failed to answer
        if r not in old.get("regions", []) or now - parse_t(since) > datetime.timedelta(hours=STALE_HOURS):
            skipped[r] = err
            continue
        late.append(r)
        stale[r] = since
    # transient failure on a region we covered last time: keep its last good data rather than drop it for an hour.
    # Done after the fresh regions so fresh model facts win.
    for r in late:
        ok.append(r)
        for mid, om in old["models"].items():
            if r in om["regions"]:
                entry = models.setdefault(mid, {**{k: v for k, v in om.items() if k not in ("regions", "profiles")}, "regions": {}})
                entry["regions"][r] = om["regions"][r]
        for pid, op in old["profiles"].items():
            if r in op["from"]:
                e = prof.setdefault(pid, {"name": op["name"], "from": [], "to": set(), "models": set(), "by": {}})
                e["from"].append(r)
                e["models"].update(op["models"])
                e["by"][r] = set((op.get("to_by_from") or {}).get(r) or op["to"])
    ok.sort(key=REGIONS.index)
    providers = {mid.split(".")[0]: m["provider"] for mid, m in models.items() if not m.get("profile_only")}
    for pid, e in prof.items():
        by = e.pop("by")
        e["scope"] = pid.split(".", 1)[0]
        e["from"].sort(key=REGIONS.index)
        e["to"], e["models"] = sorted(set().union(*by.values())), sorted(e["models"])
        if e["scope"] != "global":  # what a caller in each source region actually routes to; differs by source for ~40% of geo profiles
            e["to_by_from"] = {r: sorted(d) for r, d in by.items()}
        for mid in e["models"]:
            if mid not in models:
                models[mid] = stub(mid, e, providers, life)
            models[mid].setdefault("profiles", []).append(pid)
    return {
        "generated_at": stamp,
        "regions": ok, "skipped_regions": skipped, "stale": stale, "models": models, "profiles": prof,
    }


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    old = None
    if os.path.exists(out):
        with open(out) as f:
            old = json.load(f)
    life = None
    if os.path.exists(LIFE):
        with open(LIFE) as f:
            life = json.load(f)
    data = build(fetch, old, life)
    text = json.dumps(data, indent=1, sort_keys=True)
    assert not re.search(r"(?<!\d)\d{12}(?!\d)", text), "12-digit number in output (account ID?) - refusing to write"
    if old and {k: v for k, v in old.items() if k != "generated_at"} == {k: v for k, v in data.items() if k != "generated_at"}:
        print("catalog: no change")
        return 0
    with open(out + ".tmp", "w") as f:
        f.write(text + "\n")
    os.replace(out + ".tmp", out)
    print(f"catalog: {len(data['models'])} models, {len(data['profiles'])} profiles, {len(data['regions'])} regions (skipped {len(data['skipped_regions'])}, stale {len(data['stale'])})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
