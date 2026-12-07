# Amazon Bedrock Model Explorer

Which Bedrock model ID or inference profile to call from your region, what each model accepts on the Converse API, and what is retiring.

### [Open the explorer →](https://kimnamu.github.io/aws-bedrock-model-support/)

[![Bedrock Model Explorer](explorer.png)](https://kimnamu.github.io/aws-bedrock-model-support/)

A model and region can go in the URL, for example [Claude Opus 5.5 called from eu-central-1](https://kimnamu.github.io/aws-bedrock-model-support/#model=anthropic.claude-opus-5-5&region=eu-central-1).

The data comes from the public `ListFoundationModels` and `ListInferenceProfiles` APIs in 17 regions, plus a small baseline Converse call and one call per parameter for each active text model, every day in us-east-1.

| File | What it holds | Refreshed |
|---|---|---|
| [catalog.json](https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json) | every model and inference profile, with the ID to call from each region | hourly check, committed on change |
| [probes.json](https://kimnamu.github.io/aws-bedrock-model-support/data/probes.json) | Converse results for each active text model: system, temperature, top_p, stop_sequences, tool choice (auto and forced), cache point, prefill | daily |
| [history.json](https://kimnamu.github.io/aws-bedrock-model-support/data/history.json) | region additions and removals since 2026-01-26 | hourly check, committed on change |
| [availability.json](https://raw.githubusercontent.com/kimnamu/aws-bedrock-model-support/main/docs/data/availability.json) | the raw hourly listing behind the table in the root README | hourly |

```sh
curl -s https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json \
  | jq '.models["anthropic.claude-opus-5-5"].profiles'
```

The hourly table in the [root README](../README.md) is the raw `ListFoundationModels` listing, so a checkmark there can still need an inference profile. The explorer and `catalog.json` show the ID that works from each region.

## Latency dashboard

### [Open the latency dashboard →](https://kimnamu.github.io/aws-bedrock-model-support/preview/latency.html)

TTFT, end-to-end latency, output tokens per second and error rate for 10 popular models, measured from a Lambda in each of 17 regions calling ConverseStream the way a client in that region would (in-region, else a geo inference profile, else a global one). Each model is probed every three hours with a 256-token reply, and the results are compared by region, hour of day and model. Measurements started on 2026-12-08, so the hour-of-day views fill in over the first few days. The raw samples are in [latency.json](https://kimnamu.github.io/aws-bedrock-model-support/data/latency.json). These are single requests from one account, not an SLA.

A probe result says whether the API accepted or rejected a parameter. It does not show that the parameter changed the output.

Independent community project, not an AWS page. Issues are welcome.
