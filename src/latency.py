#!/usr/bin/env python3
"""Collect Bedrock latency samples from the per-region probe Lambdas into docs/data/latency.json.

Runs hourly. Each model is measured every third hour, and the hour shifts by one each day,
so three days cover all 24 hours at a third of the cost of measuring every hour.
Each region calls the model the way a client there would on the "Auto" path:
in-region on-demand first, then a geo inference profile, then a global one.
Samples older than 30 days are dropped.

usage: AWS_PROFILE=... AWS_BEARER_TOKEN_BEDROCK=... python3 src/latency.py [--all]    (--all measures every model now)
The profile only invokes the Lambdas. The model calls inside them use the Bedrock API key, passed in the payload.
needs: src/latency_probe/deploy.sh run once with the same profile
"""
import concurrent.futures as cf, datetime, json, os, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
CAT = os.path.join(HERE, "..", "docs", "data", "catalog.json")
OUT = os.path.join(HERE, "..", "docs", "data", "latency.json")
MODELS = [  # ponytail: fixed list of 10 representative models, edit here to change scope.
    # Fable 5.2 is left out: the probe role gets AccessDenied (Marketplace check) even with aws-marketplace:Subscribe.
    "anthropic.claude-opus-5-5", "anthropic.claude-sonnet-5-5", "anthropic.claude-haiku-5-5", "moonshotai.kimi-k2.5",
    "openai.gpt-6.2-sol", "openai.gpt-oss-120b-1:0", "amazon.nova-2-lite-v1:0", "deepseek.v3.2",
    "mistral.mistral-large-3-675b-instruct", "qwen.qwen3-32b-v1:0",
]
KEEP_DAYS = 30


def auto_path(cat, mid, region):
    """(path, id) a client in region would call, or None. Same order as the page's pick()."""
    m = cat["models"][mid]
    if "ON_DEMAND" in (m["regions"].get(region) or []):
        return "in", mid
    found = {}
    for p in m.get("profiles", []):
        pp = cat["profiles"].get(p)
        if pp and region in pp["from"]:
            found.setdefault("global" if pp["scope"] == "global" else "geo", p)
    for k in ("geo", "global"):
        if k in found:
            return k, found[k]
    return None


def invoke(region, calls):
    with tempfile.NamedTemporaryFile(suffix=".json") as f, tempfile.NamedTemporaryFile("w", suffix=".json") as p:
        json.dump({"token": os.environ["AWS_BEARER_TOKEN_BEDROCK"], "calls": calls}, p)  # a file (mode 600), so the key stays out of argv
        p.flush()
        r = subprocess.run(["aws", "lambda", "invoke", "--region", region, "--function-name", "bedrock-latency-probe",
                            "--cli-binary-format", "raw-in-base64-out", "--cli-read-timeout", "320",
                            "--payload", "file://" + p.name, "--query", "FunctionError", "--output", "text", f.name],
                           capture_output=True, text=True)
        out = open(f.name).read()
    if r.returncode or r.stdout.strip() not in ("", "None"):
        raise RuntimeError(f"{region}: {r.stdout.strip()} {r.stderr.strip()[:200]} {out[:200]}")
    return json.loads(out)


def main():
    cat = json.load(open(CAT))
    now = datetime.datetime.now(datetime.timezone.utc)
    due = [m for i, m in enumerate(MODELS) if m in cat["models"]
           and ("--all" in sys.argv or (now.hour + now.timetuple().tm_yday) % 3 == i % 3)]
    plan = {}  # region -> calls
    for r in cat["regions"]:
        for mid in due:
            p = auto_path(cat, mid, r)
            if p:
                plan.setdefault(r, []).append({"key": mid, "id": p[1], "path": p[0]})
    data = json.load(open(OUT)) if os.path.exists(OUT) else {"models": {}}
    t = int(time.time())
    failed = []
    with cf.ThreadPoolExecutor(len(plan) or 1) as ex:
        futs = {ex.submit(invoke, r, calls): r for r, calls in plan.items()}
        for fu in cf.as_completed(futs):
            r = futs[fu]
            try:
                res = fu.result()
            except Exception as e:  # one region's Lambda failing must not drop the others
                failed.append(str(e))
                continue
            for call, x in zip(plan[r], res):
                rec = data["models"].setdefault(call["key"], {}).setdefault(r, {"s": []})
                rec.update(path=call["path"], via=call["id"])
                rec["s"].append([t, x["ttft"], x["e2e"], x["otps"]] if "err" not in x else [t, None, None, None, x["err"]])
    cut = t - KEEP_DAYS * 86400
    for regs in data["models"].values():
        for rec in regs.values():
            rec["s"] = [s for s in rec["s"] if s[0] >= cut]
    data.update(measured_at=now.strftime("%Y-%m-%dT%H:%MZ"), max_tokens=256, keep_days=KEEP_DAYS)
    s = json.dumps(data, separators=(",", ":"), sort_keys=True).replace("],[", "],\n[")  # one sample per line keeps git diffs small
    open(OUT, "w").write(s + "\n")
    n = sum(len(c) for c in plan.values())
    print(f"latency: {len(due)} models, {n} calls in {len(plan)} regions, {len(failed)} region failures")
    for f in failed:
        print("  " + f, file=sys.stderr)
    return 1 if failed and len(failed) == len(plan) else 0


if __name__ == "__main__":
    sys.exit(main())
