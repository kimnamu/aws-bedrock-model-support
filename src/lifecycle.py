#!/usr/bin/env python3
"""Build docs/data/lifecycle.json from the AWS docs page "Model lifecycle (Legacy)".

The API's modelLifecycle.status lags the docs: AWS lists models as Legacy or past EOL in some
regions while ListFoundationModels still says ACTIVE there. This keeps only the facts the site
needs (model ID, regions, Legacy / extended access / EOL dates) so the two can be shown side by side.
Run daily; writes only when the table changed. Stdlib only.

usage: python3 src/lifecycle.py [out.json]
"""
import datetime, json, os, re, sys, urllib.request

URL = "https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.md"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "data", "lifecycle.json")
FIELD = {"Legacy date": "legacy", "EOL date": "eol", "Public extended access start date": "extended"}


def iso(s):
    try:
        return datetime.datetime.strptime(s.strip().rstrip("."), "%B %d, %Y").strftime("%Y-%m-%d")
    except ValueError:
        return None


def parse(md):
    """Each model block has a Model ID line, then one or more Regions entries; an entry's dates sit
    either on the same line after ' / ' or on the following lines."""
    out, mid, cur = {}, None, None
    for line in md.splitlines():
        for part in line.split(" / "):
            m = re.search(r"\*\*([^*]+?):\*\*\s*(.*)", part)
            if not m:
                continue
            key, val = m.group(1).strip(), m.group(2).strip()
            if key == "Model ID":  # sometimes two IDs: "deepseek.v3-v1:0 (bedrock-runtime), deepseek.v3.1 (bedrock-mantle)"
                mid, cur = [re.sub(r"\s*\(.*?\)", "", x).strip(" `") for x in val.split(",")], None
            elif key == "Regions" and mid:
                cur = {"regions": [r.strip() for r in val.split(",") if r.strip()], "legacy": None, "eol": None, "extended": None}
                for x in mid:
                    out.setdefault(x, []).append(cur)
            elif key in FIELD and cur is not None:
                cur[FIELD[key]] = iso(val)
    return out


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "bedrock-catalog"}), timeout=30) as r:
        models = parse(r.read().decode())
    if len(models) < 10:  # page layout changed: keep the last good file rather than publish an empty table
        print(f"lifecycle: only {len(models)} models parsed, keeping the old file", file=sys.stderr)
        return 1
    data = {"source": URL, "models": models}
    if os.path.exists(out):
        with open(out) as f:
            if json.load(f).get("models") == models:
                print("lifecycle: no change")
                return 0
    data["fetched_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(out + ".tmp", "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(out + ".tmp", out)
    print(f"lifecycle: {len(models)} models")
    return 0


if __name__ == "__main__":
    sys.exit(main())
