# Amazon Bedrock Model Explorer

Which Bedrock model ID or inference profile to call from your region, what each model accepts on the Converse API, and what is retiring.

[한국어](README.ko.md)

### [Open the explorer →](https://kimnamu.github.io/aws-bedrock-model-support/)

[![Bedrock Model Explorer](explorer.png)](https://kimnamu.github.io/aws-bedrock-model-support/)

A model and region can go in the URL, for example [Claude Opus 5.5 called from eu-central-1](https://kimnamu.github.io/aws-bedrock-model-support/#model=anthropic.claude-opus-5-5&region=eu-central-1).

The data comes from the public `ListFoundationModels` and `ListInferenceProfiles` APIs in 17 regions, plus a small baseline Converse call and one call per parameter for each active text model, every day in us-east-1.

| File | What it holds | Refreshed |
|---|---|---|
| [catalog.json](https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json) | every model and inference profile, with the ID to call from each region | hourly check, committed on change |
| [probes.json](https://kimnamu.github.io/aws-bedrock-model-support/data/probes.json) | Converse results for each active text model: system, temperature, top_p, stop_sequences, tool choice (auto and forced), cache point, prefill | daily |
| [history.json](https://kimnamu.github.io/aws-bedrock-model-support/data/history.json) | region additions and removals since 2026-01-26 | hourly check, committed on change |
| [lifecycle.json](https://kimnamu.github.io/aws-bedrock-model-support/data/lifecycle.json) | the Legacy and EOL table from the AWS docs, per model and region, so it can be compared with what the API reports | daily |
| [availability.json](https://raw.githubusercontent.com/kimnamu/aws-bedrock-model-support/main/docs/data/availability.json) | the raw hourly `ListFoundationModels` listing | hourly |

Field meanings, and what stays stable for tools that read these files: [DATA.md](../DATA.md).

```sh
curl -s https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json \
  | jq '.models["anthropic.claude-opus-5-5"].profiles'
```

## Use it from Claude Code

The repo is also a Claude Code plugin. Its skill fetches the same JSON, so the agent picks the right ID for your region instead of guessing one from memory:

```
/plugin install bedrock-model-id --marketplace kimnamu/aws-bedrock-model-support
```

On older Claude Code, run `/plugin marketplace add kimnamu/aws-bedrock-model-support` first, then `/plugin install bedrock-model-id@aws-bedrock-model-support`. Other agents can read [skills/bedrock-model-id/SKILL.md](../skills/bedrock-model-id/SKILL.md) directly.

[REGIONS.md](../REGIONS.md) lists, for every region, each active model and the ID to call from there (the bare ID when it has on-demand throughput, otherwise the geo or global inference profile). It is rebuilt with the catalog.

## Latency dashboard

### [Open the latency dashboard →](https://kimnamu.github.io/aws-bedrock-model-support/latency/)

TTFT, end-to-end latency, output tokens per second and error rate for 10 popular models, measured from a Lambda in each of 17 regions calling ConverseStream the way a client in that region would (in-region, else a geo inference profile, else a global one). Each model is probed every three hours with a 256-token reply, and the results are compared by region, hour of day and model. Measurements started on 2026-12-08, so the hour-of-day views fill in over the first few days. The raw samples are in [latency.json](https://kimnamu.github.io/aws-bedrock-model-support/data/latency.json). These are single requests from one account, not an SLA.

A probe result says whether the API accepted or rejected a parameter. It does not show that the parameter changed the output.

Independent community project, not an AWS page. Issues are welcome. If this saved you a trip through the console, a star helps other people find it.
