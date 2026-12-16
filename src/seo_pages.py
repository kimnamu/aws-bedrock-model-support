#!/usr/bin/env python3
"""Write static, crawlable pages from docs/data: one per model, one per region, plus sitemap.xml.

The explorer renders with JavaScript, so search engines see one page. These answer
"which ID do I call for <model> in <region>" as plain HTML. Built in the Pages workflow,
not committed (see .gitignore). Routing is regions_md.best(), the same rule as REGIONS.md.
usage: python3 src/seo_pages.py [docs_dir]
"""
import json, os, sys
from html import escape as e

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from regions_md import best, SITE  # noqa: E402

REPO = "https://github.com/kimnamu/aws-bedrock-model-support"
PROBE_LABELS = {"system": "system prompt", "temperature": "temperature", "top_p": "top_p", "stop_sequences": "stopSequences",
                "tool_auto": "tool choice auto", "tool_forced": "tool choice forced", "cache_point": "cache point", "prefill": "assistant prefill"}


def slug(mid):
    return mid.replace(":", "-")


def page(title, desc, path, body, depth):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}og.png"><link rel="stylesheet" href="{up}style.css"></head>
<body class="viz-root"><main class="wrap" style="padding:24px 20px">
<p><a href="{up}">Bedrock Model Explorer</a> · <a href="{up}model/">All models</a> · <a href="{up}region/">All regions</a> · <a href="{REPO}">GitHub</a></p>
{body}
<p style="margin-top:24px">Independent community project, not an AWS page. Data from the public Bedrock APIs, checked hourly.
Corrections: <a href="{REPO}/issues">issues</a>. If this answered your question, a <a href="{REPO}">star on GitHub</a> helps others find it.</p>
</main></body></html>
"""


def table(head, rows):
    th = "".join(f"<th>{e(h)}</th>" for h in head)
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>' + "".join(
        "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>"


def build(cat, probes=None):
    """Return {relative path: html}."""
    profiles, regions, gen = cat["profiles"], cat["regions"], cat["generated_at"]
    pm = (probes or {}).get("models", {})
    ms = {mid: {**m, "_id": mid} for mid, m in cat["models"].items() if m.get("status") != "LEGACY"}
    routes = {mid: [(r, *best(m, r, profiles)) for r in regions] for mid, m in ms.items()}
    routes = {mid: [x for x in rs if x[1]] for mid, rs in routes.items()}
    ms = {mid: m for mid, m in ms.items() if routes[mid]}
    assert len({slug(k) for k in ms}) == len(ms), "slug collision"
    out = {}
    for mid, m in ms.items():
        name = m["name"] or mid
        rows = [[f'<a href="../../region/{r}/">{r}</a>', f"<code>{e(i)}</code>", e(k)] for r, i, k in routes[mid]]
        body = (f"<h1>{e(name)} on Amazon Bedrock: model ID by region</h1>"
                f"<p>{e(m['provider'] or '')} · base model ID <code>{e(mid)}</code>. Callable from {len(rows)} of {len(regions)} tracked regions. "
                f"Use the bare ID where the route says in-region; elsewhere call the inference profile shown. As of {e(gen)}.</p>"
                + table(["Calling from", "ID to call", "Route"], rows))
        pr = pm.get(mid)
        if pr and not pr.get("baseline"):
            prow = [[e(PROBE_LABELS.get(k, k)), "accepted" if ok else "rejected", e(msg or "")] for k, (ok, msg) in pr["results"].items()]
            body += (f"<h2>Converse API parameters</h2><p>One request per parameter from {e(probes.get('region', ''))} via "
                     f"<code>{e(pr.get('via', mid))}</code>, measured {e(probes.get('measured_at', ''))}. "
                     "Accepted means the API returned no error, not that the model honored the value.</p>" + table(["Parameter", "Result", "Error"], prow))
        if m.get("eol"):
            body += f"<p>End of life: {e(str(m['eol'])[:10])}.</p>"
        body += f'<p><a href="../../#model={e(mid)}">Open {e(name)} in the explorer</a> for profiles, quotas and history.</p>'
        out[f"model/{slug(mid)}/index.html"] = page(f"{name} Bedrock model ID by region ({mid})",
                                                     f"Which ID to call for {name} on Amazon Bedrock from each AWS region: bare model ID or inference profile, plus Converse parameter support.",
                                                     f"model/{slug(mid)}/", body, 2)
    order = sorted(ms, key=lambda k: ((ms[k]["provider"] or ""), ms[k]["name"] or k))
    for r in regions:
        rows = [[f'<a href="../../model/{slug(mid)}/">{e(ms[mid]["name"] or mid)}</a>', e(ms[mid]["provider"] or ""), f"<code>{e(i)}</code>", e(k)]
                for mid in order for rr, i, k in routes[mid] if rr == r]
        body = (f"<h1>Amazon Bedrock model IDs to call from {r}</h1><p>{len(rows)} active models. As of {e(gen)}.</p>"
                + table(["Model", "Provider", "ID to call", "Route"], rows))
        out[f"region/{r}/index.html"] = page(f"Bedrock model IDs in {r}: which ID or inference profile to call",
                                            f"Every active Amazon Bedrock model callable from {r} and the exact model ID or inference profile to use.",
                                            f"region/{r}/", body, 2)
    out["model/index.html"] = page("All Amazon Bedrock models: model IDs by region", "Index of Amazon Bedrock models with per-region model IDs.", "model/",
                                   "<h1>Amazon Bedrock models</h1>" + table(["Model", "Provider", "Regions"], [
                                       [f'<a href="{slug(k)}/">{e(ms[k]["name"] or k)}</a>', e(ms[k]["provider"] or ""), str(len(routes[k]))] for k in order]), 1)
    out["region/index.html"] = page("Amazon Bedrock regions: model IDs to call", "Index of AWS regions with the Bedrock model IDs to call from each.", "region/",
                                    "<h1>AWS regions</h1>" + table(["Region", "Models"], [
                                        [f'<a href="{r}/">{r}</a>', str(sum(1 for k in ms if any(x[0] == r for x in routes[k])))] for r in regions]), 1)
    urls = [""] + [p[: -len("index.html")] for p in out]
    out["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                          + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{gen[:10]}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    return out


def main():
    docs = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
    with open(os.path.join(docs, "data", "catalog.json")) as f:
        cat = json.load(f)
    try:
        with open(os.path.join(docs, "data", "probes.json")) as f:
            probes = json.load(f)
    except (OSError, ValueError):
        probes = None
    files = build(cat, probes)
    for rel, text in files.items():
        p = os.path.join(docs, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            f.write(text)
    print(f"seo_pages: {len(files)} files under {docs}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
