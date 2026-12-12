---
name: bedrock-model-id
description: Look up which Amazon Bedrock model ID or inference profile (bare ID, us./eu./apac./jp./au. geo profile, or global.) to call from a given AWS region, which Converse parameters a model rejects, and when it retires, from hourly-refreshed public JSON. Use when writing or fixing code that calls Bedrock (boto3 bedrock-runtime, Converse, InvokeModel, LangChain/LiteLLM Bedrock clients, Claude Code with CLAUDE_CODE_USE_BEDROCK), when picking a model ID for a region, or when an error says "on-demand throughput isn't supported", "The provided model identifier is invalid", or a parameter such as temperature, top_p or tool_choice is not supported.
---

# Bedrock model ID by region

Data: https://kimnamu.github.io/aws-bedrock-model-support/ (community project, not AWS). No AWS credentials needed. Fetch the JSON each time; it changes hourly, so don't answer model IDs from memory.

## ID to call from a region

Rule: the bare model ID if the region has on-demand throughput, else a geo inference profile callable from that region, else the global profile. Save this filter as `pick.jq`:

```jq
.profiles as $p | .models[$m] as $x
| if $x == null then "unknown model id"
  elif (($x.regions[$r] // []) | index("ON_DEMAND")) then $m
  else ([$x.profiles[]? | select($p[.] and ($p[.].from | index($r)))]
        | (map(select($p[.].scope != "global")) + map(select($p[.].scope == "global")))[0]
        // "not callable from \($r)")
  end
```

```sh
curl -s https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json \
  | jq -r --arg m anthropic.claude-opus-5-5 --arg r ap-northeast-2 -f pick.jq
```

Don't know the exact model ID? List candidates:

```sh
curl -s https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json \
  | jq -r '.models | to_entries[] | select(.value.status == "ACTIVE") | "\(.key)\t\(.value.name)"' | grep -i opus
```

Tell the user where requests go. A `global.` profile can be served from any commercial region, so it matters for data residency. Destinations from a source region: `.profiles[ID].to_by_from[REGION] // .profiles[ID].to`.

## Parameters a model rejects

`probes.json` holds a daily Converse call per parameter from us-east-1. Each result is `[accepted, error message]`:

```sh
curl -s https://kimnamu.github.io/aws-bedrock-model-support/data/probes.json \
  | jq '.models["anthropic.claude-opus-5-5"].results'
```

`false` means Bedrock returned an error for that field (for example `temperature` on several recent Claude and GPT models), so drop it from the request. `true` only means no error; it does not prove the model used the value.

## Retirement

`lifecycle.json` is the AWS docs Legacy and EOL table per model and region. The catalog's `.status` is what the API says, and the two can disagree:

```sh
curl -s https://kimnamu.github.io/aws-bedrock-model-support/data/lifecycle.json \
  | jq '.models["anthropic.claude-3-5-sonnet-20240620-v1:0"]'
```

For a human-readable view, link the site with the model and region in the URL: `https://kimnamu.github.io/aws-bedrock-model-support/#model=<id>&region=<region>`.
