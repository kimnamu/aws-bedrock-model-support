"""Default Bedrock inference quotas (RPM, TPM) per region, model and call path -> docs/data/quotas.json.

Reads AWS *default* quotas (ListAWSDefaultServiceQuotas), so nothing here is account-specific.
Needs IAM credentials (AWS_PROFILE); the Bedrock API key does not work for Service Quotas.
"""
import json, os, re, subprocess, sys
from datetime import datetime, timezone

ROOT = os.path.join(os.path.dirname(__file__), "..")
PAT = re.compile(r"^(On-demand|Cross-region|Global cross-region) model inference (requests|tokens) per minute for (.+)$", re.I)
# exact match after dropping case, punctuation and a trailing "V1" ("GPT-5.4" = "GPT 5.4", "Claude Opus 4.6 V1" = "Claude Opus 4.6")
norm = lambda s: re.sub(r"[^a-z0-9]", "", re.sub(r"\s+v\d+$", "", s.strip().lower()))
PATH = {"on-demand": "in", "cross-region": "geo", "global cross-region": "global"}


def fetch(region):
    out = subprocess.run(["aws", "service-quotas", "list-aws-default-service-quotas", "--service-code", "bedrock",
                          "--region", region, "--query", "Quotas[].[QuotaName,Value]", "--output", "json"],
                         capture_output=True, text=True, timeout=120)
    if out.returncode:
        print(f"{region}: {out.stderr.strip()[:120]}", file=sys.stderr)
        return []
    return json.loads(out.stdout)


def main():
    cat = json.load(open(os.path.join(ROOT, "docs/data/catalog.json")))
    # quota names say "<Provider> <Model name>" or just the model name; prefer the base ID (no ":24k"-style variant)
    names = {}
    for mid, m in sorted(cat["models"].items(), key=lambda x: (x[0].count(":") > 1, x[0])):
        if m["status"] == "ACTIVE":
            for n in (f"{m['provider']} {m['name']}", m["name"]):
                names.setdefault(norm(n), mid)
    data = {}
    for region in cat["regions"]:
        for name, value in fetch(region):
            m = PAT.match(name.strip())
            if not m:
                continue
            mid = names.get(norm(m.group(3)))
            if not mid:
                continue
            k = "rpm" if m.group(2).lower() == "requests" else "tpm"
            data.setdefault(mid, {}).setdefault(region, {}).setdefault(PATH[m.group(1).lower()], {})[k] = int(value)
    out = {"generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "source": "AWS default quotas (ListAWSDefaultServiceQuotas)", "models": data}
    text = json.dumps(out, indent=1, sort_keys=True)
    assert not re.search(r"(?<!\d)\d{12}(?!\d)", text), "12-digit number in output (account ID?) - refusing to write"
    open(os.path.join(ROOT, "docs/data/quotas.json"), "w").write(text + "\n")
    print(f"quotas: {len(data)} models, {sum(len(r) for r in data.values())} model-region pairs")


if __name__ == "__main__":
    main()
