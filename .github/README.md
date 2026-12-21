# Amazon Bedrock model IDs by region

The model ID or inference profile to call for each Amazon Bedrock model from each commercial AWS region, checked every hour against the Bedrock APIs. It also records which Converse parameters each model rejects and when models retire.

[![refreshed hourly](https://img.shields.io/badge/refreshed-hourly-2a78d6)](../DATA.md) [![regions](https://img.shields.io/badge/regions-17-2a78d6)](../REGIONS.md) [![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code) [![MIT](https://img.shields.io/badge/license-MIT-6b6b6b)](../LICENSE)

**[Explorer](https://kimnamu.github.io/aws-bedrock-model-support/)** · [By region](https://kimnamu.github.io/aws-bedrock-model-support/region/) · [By model](https://kimnamu.github.io/aws-bedrock-model-support/model/) · [Latency](https://kimnamu.github.io/aws-bedrock-model-support/latency/) · [JSON](../DATA.md) · [한국어](README.ko.md)

The tables below are regenerated from the data whenever it changes.

<!-- generated:start -->

### Which ID do I call?

`bare` means call the model ID as it is. `us.`, `eu.`, `jp.`, `apac.`, `global.` and so on mean call the inference profile, which is that prefix plus the model ID. `global.` can be served from any commercial region. Newest model of each family; every model and region: [REGIONS.md](../REGIONS.md) or the [region pages](https://kimnamu.github.io/aws-bedrock-model-support/region/).

| Model | [us‑east‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/us-east-1/) | [us‑west‑2](https://kimnamu.github.io/aws-bedrock-model-support/region/us-west-2/) | [eu‑central‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/eu-central-1/) | [eu‑west‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/eu-west-1/) | [ap‑northeast‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-northeast-1/) | [ap‑northeast‑2](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-northeast-2/) | [ap‑southeast‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-southeast-1/) | [ap‑south‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-south-1/) |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.6<br>`anthropic.claude-opus-5-6` | `us.` | `us.` | `global.` | `global.` | `global.` | `global.` | `global.` | `global.` |
| Claude Sonnet 5.6<br>`anthropic.claude-sonnet-5-6` | `us.` | `us.` | `global.` | `global.` | `global.` | `global.` | `global.` | `in.` |
| Claude Haiku 5.5<br>`anthropic.claude-haiku-5-5` | `us.` | `us.` | `eu.` | `eu.` | `jp.` | `global.` | `global.` | `in.` |
| Claude Fable 5.2<br>`anthropic.claude-fable-5-2` | `us.` | `us.` | `global.` | `global.` | `global.` | `global.` | `global.` | `global.` |
| GPT-6.3 Astra<br>`openai.gpt-6.3-astra` | `us.` | `us.` | `global.` | `global.` | `global.` | `global.` | `global.` | `global.` |
| GPT-6.2 Sol<br>`openai.gpt-6.2-sol` | `us.` | `us.` | `global.` | `global.` | `global.` | `global.` | `global.` | `global.` |
| Nova Pro<br>`amazon.nova-pro-v1:0` | bare | `us.` | `eu.` | `eu.` | `apac.` | `apac.` | `apac.` | `apac.` |
| Nova 2 Lite<br>`amazon.nova-2-lite-v1:0` | `us.` | `us.` | `eu.` | `eu.` | `jp.` | `global.` | `global.` | `global.` |
| Mistral Large 3<br>`mistral.mistral-large-3-675b-instruct` | bare | bare | — | — | bare | — | — | bare |
| DeepSeek V3.2<br>`deepseek.v3.2` | bare | bare | — | — | bare | — | — | bare |
| Qwen3 Coder Next<br>`qwen.qwen3-coder-next` | bare | — | — | — | — | — | — | — |
| Kimi K3.1<br>`moonshotai.kimi-k3.1` | `us.` | `us.` | `global.` | `global.` | `global.` | `global.` | `global.` | `in.` |
| GLM 5.3<br>`zai.glm-5.3` | `us.` | `us.` | `global.` | `global.` | `global.` | `global.` | `global.` | `global.` |
| Grok 4.7<br>`xai.grok-4.7` | `us.` | `us.` | `global.` | `global.` | `global.` | `global.` | `global.` | `global.` |
| MiniMax M2.5<br>`minimax.minimax-m2.5` | bare | bare | bare | bare | bare | — | — | bare |

### How each region reaches its models

Active models callable from each region, by the route the table above would pick.

| Region | Models | Bare ID | Geo profile | Global profile only |
|---|---|---|---|---|
| [us-east-1](https://kimnamu.github.io/aws-bedrock-model-support/region/us-east-1/) | 102 | 52 | 50 | 0 |
| [us-east-2](https://kimnamu.github.io/aws-bedrock-model-support/region/us-east-2/) | 91 | 38 | 53 | 0 |
| [us-west-1](https://kimnamu.github.io/aws-bedrock-model-support/region/us-west-1/) | 39 | 0 | 39 | 0 |
| [us-west-2](https://kimnamu.github.io/aws-bedrock-model-support/region/us-west-2/) | 103 | 50 | 53 | 0 |
| [ca-central-1](https://kimnamu.github.io/aws-bedrock-model-support/region/ca-central-1/) | 45 | 7 | 34 | 4 |
| [sa-east-1](https://kimnamu.github.io/aws-bedrock-model-support/region/sa-east-1/) | 73 | 37 | 0 | 36 |
| [eu-central-1](https://kimnamu.github.io/aws-bedrock-model-support/region/eu-central-1/) | 58 | 17 | 16 | 25 |
| [eu-west-1](https://kimnamu.github.io/aws-bedrock-model-support/region/eu-west-1/) | 74 | 33 | 16 | 25 |
| [eu-west-2](https://kimnamu.github.io/aws-bedrock-model-support/region/eu-west-2/) | 79 | 48 | 5 | 26 |
| [eu-west-3](https://kimnamu.github.io/aws-bedrock-model-support/region/eu-west-3/) | 46 | 5 | 16 | 25 |
| [eu-north-1](https://kimnamu.github.io/aws-bedrock-model-support/region/eu-north-1/) | 60 | 20 | 15 | 25 |
| [ap-northeast-1](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-northeast-1/) | 83 | 45 | 10 | 28 |
| [ap-northeast-2](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-northeast-2/) | 43 | 6 | 3 | 34 |
| [ap-northeast-3](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-northeast-3/) | 37 | 1 | 7 | 29 |
| [ap-south-1](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-south-1/) | 80 | 40 | 12 | 28 |
| [ap-southeast-1](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-southeast-1/) | 42 | 3 | 3 | 36 |
| [ap-southeast-2](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-southeast-2/) | 81 | 44 | 10 | 27 |

### Converse parameters that get rejected

One Converse request per parameter from us-east-1, 2026-12-21. Accepted only means the API returned no error. Per model: [probes.json](https://kimnamu.github.io/aws-bedrock-model-support/data/probes.json) or the model pages.

| Parameter | Rejected by | Models |
|---|---|---|
| `temperature`, `topP` | Claude Haiku 5.5, Claude Opus 4.7, Claude Opus 4.8, Claude Opus 5, Claude Opus 5.5, Claude Sonnet 5, Claude Sonnet 5.5, Claude Sonnet 5.6, GPT 5.4, GPT 5.5, GPT-5.6 Luna, GPT-5.6 Sol, GPT-5.6 Terra, GPT-6 Astra, GPT-6 Luna, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra, GPT-6.2 Sol, Grok 4.6, Grok 4.7 | 22 of 66 |
| forced `toolChoice` | Claude Opus 5.5, Claude Sonnet 5.5, Claude Sonnet 5.6, Writer Palmyra Vision 7B | 4 of 66 |
| assistant prefill | Claude Haiku 5.5, Claude Opus 4.6, Claude Opus 4.7, Claude Opus 4.8, Claude Opus 5, Claude Opus 5.5, Claude Sonnet 4.6, Claude Sonnet 5, Claude Sonnet 5.5, Claude Sonnet 5.6, Devstral 2 123B, Magistral Small 2509, Ministral 14B 3.0, Ministral 3 8B, Ministral 3B, Mistral Large (24.02), Mistral Large 3, Mistral Small (24.02), Pixtral Large (25.02), Voxtral Mini 3B 2507, Voxtral Small 24B 2507 | 21 of 66 |
| `cachePoint` | — | 41 of 66 |
| `stopSequences` | — | 48 of 66 |

### Retiring

The 12 soonest end-of-life dates, from the API or, when the API still says active, from the AWS docs lifecycle table. Everything: the [Retiring tab](https://kimnamu.github.io/aws-bedrock-model-support/#tab=lifecycle).

| Model | ID | Legacy since | End of life | Source |
|---|---|---|---|---|
| Claude Opus 4.1 | `anthropic.claude-opus-4-1-20250805-v1:0` | 2026-07-08 | 2027-01-08 | API |
| Palmyra X4 | `writer.palmyra-x4-v1:0` | 2026-09-09 | 2027-03-09 | API |
| Palmyra X5 | `writer.palmyra-x5-v1:0` | 2026-09-21 | 2027-03-21 | API |
| Marengo Embed 3.0 | `twelvelabs.marengo-embed-3-0-v1:0` | 2026-09-22 | 2027-03-22 | AWS docs |
| Pegasus v1.2 | `twelvelabs.pegasus-1-2-v1:0` | 2026-09-22 | 2027-03-22 | API |
| DeepSeek-R1 | `deepseek.r1-v1:0` | 2026-09-30 | 2027-03-30 | API |
| DeepSeek-V3.1 | `deepseek.v3-v1:0` | 2026-09-30 | 2027-03-30 | AWS docs |
| Devstral 2 123B | `mistral.devstral-2-123b` | 2026-09-30 | 2027-03-30 | AWS docs |
| GLM 4.7 | `zai.glm-4.7` | 2026-09-30 | 2027-03-30 | AWS docs |
| GLM 4.7 Flash | `zai.glm-4.7-flash` | 2026-09-30 | 2027-03-30 | AWS docs |
| Gemma 3 12B IT | `google.gemma-3-12b-it` | 2026-09-30 | 2027-03-30 | AWS docs |
| Gemma 3 27B PT | `google.gemma-3-27b-it` | 2026-09-30 | 2027-03-30 | AWS docs |

### New in the last 45 days

| Model | ID | Released | Regions |
|---|---|---|---|
| Claude Opus 5.6 | `anthropic.claude-opus-5-6` | 2026-12-21 | 17 |
| Claude Sonnet 5.6 | `anthropic.claude-sonnet-5-6` | 2026-12-21 | 17 |
| GPT-6.3 Astra | `openai.gpt-6.3-astra` | 2026-12-10 | 17 |
| Ergo 1.0 | `amazon.ergo-1.0` | 2026-12-01 | 17 |
| GPT-6.2 Astra | `openai.gpt-6.2-astra` | 2026-11-16 | 17 |
| GPT-6.2 Sol | `openai.gpt-6.2-sol` | 2026-11-16 | 17 |
| Claude Fable 5.2 | `anthropic.claude-fable-5-2` | 2026-11-09 | 17 |
| Kimi K3.1 | `moonshotai.kimi-k3.1` | 2026-11-06 | 17 |

<!-- generated:end -->

## Use it from code

The JSON is public and needs no AWS credentials. In Python, with the standard library only:

```python
import json, urllib.request

cat = json.load(urllib.request.urlopen("https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json"))

def model_id(model, region):
    m = cat["models"][model]
    if "ON_DEMAND" in m["regions"].get(region, []):
        return model  # bare ID, served in that region
    ps = [p for p in m.get("profiles", []) if region in cat["profiles"][p]["from"]]
    return min(ps, key=lambda p: cat["profiles"][p]["scope"] == "global", default=None)  # geo profile before global

model_id("anthropic.claude-opus-5-5", "eu-central-1")  # 'eu.anthropic.claude-opus-5-5'
```

Or from a shell:

```sh
curl -s https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json \
  | jq '.models["anthropic.claude-opus-5-5"].profiles'
```

[DATA.md](../DATA.md) documents every field and what stays stable for tools that depend on it.

## Claude Code

The repo is also a Claude Code plugin. Its skill reads the same JSON, so the agent picks the ID for your region instead of recalling one:

```
/plugin install bedrock-model-id --marketplace kimnamu/aws-bedrock-model-support
```

On older Claude Code, run `/plugin marketplace add kimnamu/aws-bedrock-model-support` first, then `/plugin install bedrock-model-id@aws-bedrock-model-support`. Other agents can read [skills/bedrock-model-id/SKILL.md](../skills/bedrock-model-id/SKILL.md) directly.

## The explorer

[![Bedrock model explorer](explorer.png)](https://kimnamu.github.io/aws-bedrock-model-support/)

Search and filter every model, see where each inference profile routes from your region, compare what each model accepts, and follow region changes since January 2026. A model and region can go in the URL, for example [Claude Opus 5.5 from eu-central-1](https://kimnamu.github.io/aws-bedrock-model-support/#model=anthropic.claude-opus-5-5&region=eu-central-1).

## Where the data comes from

| File | What it holds | Refreshed |
|---|---|---|
| [catalog.json](https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json) | every model and inference profile, with the ID to call from each region | hourly, committed on change |
| [probes.json](https://kimnamu.github.io/aws-bedrock-model-support/data/probes.json) | one Converse request per parameter for each active text model, from us-east-1 | daily |
| [history.json](https://kimnamu.github.io/aws-bedrock-model-support/data/history.json) | region additions and removals since 2026-01-26 | hourly, committed on change |
| [lifecycle.json](https://kimnamu.github.io/aws-bedrock-model-support/data/lifecycle.json) | the Legacy and end-of-life table from the AWS docs, to compare with what the API reports | daily |
| [latency.json](https://kimnamu.github.io/aws-bedrock-model-support/data/latency.json) | ConverseStream timings from a Lambda in each region, every three hours per model | every run |

The catalog comes from `ListFoundationModels` and `ListInferenceProfiles` in 17 regions. Opt-in regions that are not enabled on the collecting account are skipped and listed in `skipped_regions`. Latency numbers are single requests from one account, not an SLA.

Independent community project, not affiliated with AWS. If a value is wrong, [open an issue](https://github.com/kimnamu/aws-bedrock-model-support/issues). If this saved you a trip through the console, a star helps other people find it.
