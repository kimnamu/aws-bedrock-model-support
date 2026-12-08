#!/usr/bin/env python3
"""Write REGIONS.md from docs/data/catalog.json: for each region, every active model and the ID to call from there.

Same rule as the site: the bare model ID when the region has on-demand throughput, else the geo
inference profile callable from that region, else the global one. Legacy models are left out.
usage: python3 src/regions_md.py [catalog.json] [REGIONS.md]
"""
import json, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://kimnamu.github.io/aws-bedrock-model-support/"


def best(m, r, profiles):
    if "ON_DEMAND" in (m["regions"].get(r) or []):
        return m["_id"], "in-region"
    ps = [(pid, profiles[pid]) for pid in m.get("profiles", []) if pid in profiles and r in profiles[pid]["from"]]
    for want in ("geo", "global"):
        for pid, p in ps:
            if (p["scope"] == "global") == (want == "global"):
                return pid, "global profile" if want == "global" else p["scope"].upper() + " profile"
    return None, None


def render(cat):
    profiles = cat["profiles"]
    ms = [{**m, "_id": mid} for mid, m in cat["models"].items() if m.get("status") != "LEGACY"]
    ms.sort(key=lambda m: m["name"] or "")
    ms.sort(key=lambda m: m.get("released") or "", reverse=True)
    ms.sort(key=lambda m: m["provider"] or "")
    lines = ["# Which Bedrock model ID to call, by region", "",
             f"Generated from [catalog.json](docs/data/catalog.json) at {cat['generated_at']}. "
             "\"in-region\" means the bare model ID has on-demand throughput there; otherwise call the inference profile shown. "
             f"Legacy models are left out. Search and per-model detail: [the site]({SITE}).", "",
             ", ".join(f"[{r}](#{r})" for r in cat["regions"]), ""]
    for r in cat["regions"]:
        rows = [(m["name"], m["provider"], *best(m, r, profiles)) for m in ms]
        rows = [x for x in rows if x[2]]
        lines += [f"## {r}", "", f"{len(rows)} models.", "", "| Model | Provider | ID to call | Route |", "|---|---|---|---|"]
        lines += [f"| {n} | {p} | `{i}` | {k} |" for n, p, i, k in rows]
        lines.append("")
    return "\n".join(lines)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "docs", "data", "catalog.json")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "REGIONS.md")
    with open(src) as f:
        text = render(json.load(f))
    with open(out + ".tmp", "w") as f:
        f.write(text)
    os.replace(out + ".tmp", out)
    print(f"regions_md: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
