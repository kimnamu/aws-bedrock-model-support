"""Lambda deployed in each Bedrock region: time ConverseStream calls from inside that region.

event: {"token": Bedrock API key, "calls": [{"key": catalog model id, "id": model or inference profile id to call}, ...]}
The key comes with each invocation and is not stored here; the function's own role has no Bedrock access.
returns: [{"key", "ttft", "e2e", "otps"} | {"key", "err"}], times in ms, measured from just
before the request is sent. Retries are off so a throttle shows up as an error instead of a
slow success.
"""
import os
import time

import boto3
from botocore.config import Config

PROMPT = [{"role": "user", "content": [{"text": "Count from 1 to 300, separated by spaces."}]}]
MAX_TOKENS = 256
rt = None


def measure(call, debug=False):
    t0 = time.perf_counter()
    try:
        r = rt.converse_stream(modelId=call["id"], messages=PROMPT, inferenceConfig={"maxTokens": MAX_TOKENS})
        first, out = None, 0
        for ev in r["stream"]:
            if first is None and "contentBlockDelta" in ev:
                first = time.perf_counter()
            elif "metadata" in ev:
                out = ev["metadata"].get("usage", {}).get("outputTokens", 0)
        end = time.perf_counter()
    except Exception as e:  # keep only the class name: messages can carry ARNs with the account ID
        out = {"key": call["key"], "err": getattr(e, "response", {}).get("Error", {}).get("Code") or type(e).__name__}
        return {**out, "msg": str(e)[:300]} if debug else out
    if first is None or not out:
        return {"key": call["key"], "err": "EmptyResponse"}
    gen = end - first
    return {"key": call["key"], "ttft": round((first - t0) * 1000), "e2e": round((end - t0) * 1000),
            "otps": round(out / gen, 1) if gen > 0 else None}


def handler(event, _ctx):
    global rt
    if rt is None or os.environ.get("AWS_BEARER_TOKEN_BEDROCK") != event["token"]:  # botocore reads the key when the client is created
        os.environ["AWS_BEARER_TOKEN_BEDROCK"] = event["token"]
        rt = boto3.client("bedrock-runtime", config=Config(retries={"total_max_attempts": 1}, read_timeout=60, connect_timeout=5))
    try:  # open the TLS connection first so the first model does not pay for the handshake
        rt.converse(modelId="warmup", messages=PROMPT)
    except Exception:
        pass
    return [measure(c, event.get("debug")) for c in event["calls"]]
