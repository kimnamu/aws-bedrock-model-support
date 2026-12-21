# Amazon Bedrock 모델, 리전별로 어떤 ID를 불러야 하나

Bedrock 모델을 리전마다 맨 모델 ID로 불러야 하는지, `apac.`나 `global.` 같은 inference profile로 불러야 하는지 매시간 API로 확인해 정리합니다. 모델마다 Converse에서 거부되는 파라미터와 종료 일정도 함께 기록합니다.

[![refreshed hourly](https://img.shields.io/badge/refreshed-hourly-2a78d6)](../DATA.md) [![regions](https://img.shields.io/badge/regions-17-2a78d6)](../REGIONS.md) [![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code에서-쓰기) [![MIT](https://img.shields.io/badge/license-MIT-6b6b6b)](../LICENSE)

**[사이트](https://kimnamu.github.io/aws-bedrock-model-support/)** · [리전별](https://kimnamu.github.io/aws-bedrock-model-support/region/) · [모델별](https://kimnamu.github.io/aws-bedrock-model-support/model/) · [지연 시간](https://kimnamu.github.io/aws-bedrock-model-support/latency/) · [JSON](../DATA.md) · [English](README.md)

아래 표는 데이터가 바뀔 때마다 다시 만들어집니다. 서울에서 모델을 고를 때는 두 번째 표의 ap-northeast-2 줄부터 보세요. global profile로만 부를 수 있는 모델은 요청이 한국 밖 리전에서 처리될 수 있어서, 데이터 위치 요건이 있다면 먼저 확인해야 합니다.

<!-- generated:start -->

### 어떤 ID를 불러야 하나

`bare`는 모델 ID를 그대로 부르면 된다는 뜻입니다. `us.`, `eu.`, `jp.`, `apac.`, `global.` 같은 접두어는 그 접두어를 모델 ID 앞에 붙인 inference profile을 부르라는 뜻입니다. `global.`은 모든 상용 리전에서 처리될 수 있습니다. 모델 계열마다 최신 모델만 보여 줍니다. 전체는 [REGIONS.md](../REGIONS.md)나 [리전 페이지](https://kimnamu.github.io/aws-bedrock-model-support/region/)에 있습니다.

| 모델 | [us‑east‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/us-east-1/) | [us‑west‑2](https://kimnamu.github.io/aws-bedrock-model-support/region/us-west-2/) | [eu‑central‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/eu-central-1/) | [eu‑west‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/eu-west-1/) | [ap‑northeast‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-northeast-1/) | [ap‑northeast‑2](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-northeast-2/) | [ap‑southeast‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-southeast-1/) | [ap‑south‑1](https://kimnamu.github.io/aws-bedrock-model-support/region/ap-south-1/) |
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

### 리전별로 모델에 닿는 경로

각 리전에서 부를 수 있는 활성 모델을 위 표와 같은 규칙으로 나눴습니다.

| 리전 | 모델 | 맨 ID | 지역 profile | global profile만 |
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

### Converse에서 거부되는 파라미터

us-east-1에서 파라미터마다 Converse 요청을 하나씩 보낸 결과입니다(2026-12-21). 거부되지 않았다는 것은 오류가 없었다는 뜻일 뿐입니다. 모델별 결과는 [probes.json](https://kimnamu.github.io/aws-bedrock-model-support/data/probes.json)이나 모델 페이지에 있습니다.

| 파라미터 | 거부한 모델 | 수 |
|---|---|---|
| `temperature`, `topP` | Claude Haiku 5.5, Claude Opus 4.7, Claude Opus 4.8, Claude Opus 5, Claude Opus 5.5, Claude Sonnet 5, Claude Sonnet 5.5, Claude Sonnet 5.6, GPT 5.4, GPT 5.5, GPT-5.6 Luna, GPT-5.6 Sol, GPT-5.6 Terra, GPT-6 Astra, GPT-6 Luna, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra, GPT-6.2 Sol, Grok 4.6, Grok 4.7 | 66개 중 22개 |
| forced `toolChoice` | Claude Opus 5.5, Claude Sonnet 5.5, Claude Sonnet 5.6, Writer Palmyra Vision 7B | 66개 중 4개 |
| assistant prefill | Claude Haiku 5.5, Claude Opus 4.6, Claude Opus 4.7, Claude Opus 4.8, Claude Opus 5, Claude Opus 5.5, Claude Sonnet 4.6, Claude Sonnet 5, Claude Sonnet 5.5, Claude Sonnet 5.6, Devstral 2 123B, Magistral Small 2509, Ministral 14B 3.0, Ministral 3 8B, Ministral 3B, Mistral Large (24.02), Mistral Large 3, Mistral Small (24.02), Pixtral Large (25.02), Voxtral Mini 3B 2507, Voxtral Small 24B 2507 | 66개 중 21개 |
| `cachePoint` | — | 66개 중 41개 |
| `stopSequences` | — | 66개 중 48개 |

### 종료 예정

종료일이 가까운 12개입니다. API 날짜를 쓰고, API는 아직 활성이라는데 AWS 문서 수명주기 표에 올라 있으면 문서 날짜를 씁니다. 전체 목록은 사이트의 [Retiring 탭](https://kimnamu.github.io/aws-bedrock-model-support/#tab=lifecycle)에 있습니다.

| 모델 | ID | Legacy 시작 | 종료일 | 출처 |
|---|---|---|---|---|
| Claude Opus 4.1 | `anthropic.claude-opus-4-1-20250805-v1:0` | 2026-07-08 | 2027-01-08 | API |
| Palmyra X4 | `writer.palmyra-x4-v1:0` | 2026-09-09 | 2027-03-09 | API |
| Palmyra X5 | `writer.palmyra-x5-v1:0` | 2026-09-21 | 2027-03-21 | API |
| Marengo Embed 3.0 | `twelvelabs.marengo-embed-3-0-v1:0` | 2026-09-22 | 2027-03-22 | AWS 문서 |
| Pegasus v1.2 | `twelvelabs.pegasus-1-2-v1:0` | 2026-09-22 | 2027-03-22 | API |
| DeepSeek-R1 | `deepseek.r1-v1:0` | 2026-09-30 | 2027-03-30 | API |
| DeepSeek-V3.1 | `deepseek.v3-v1:0` | 2026-09-30 | 2027-03-30 | AWS 문서 |
| Devstral 2 123B | `mistral.devstral-2-123b` | 2026-09-30 | 2027-03-30 | AWS 문서 |
| GLM 4.7 | `zai.glm-4.7` | 2026-09-30 | 2027-03-30 | AWS 문서 |
| GLM 4.7 Flash | `zai.glm-4.7-flash` | 2026-09-30 | 2027-03-30 | AWS 문서 |
| Gemma 3 12B IT | `google.gemma-3-12b-it` | 2026-09-30 | 2027-03-30 | AWS 문서 |
| Gemma 3 27B PT | `google.gemma-3-27b-it` | 2026-09-30 | 2027-03-30 | AWS 문서 |

### 최근 45일 사이 새 모델

| 모델 | ID | 출시일 | 리전 수 |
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

## 코드에서 쓰기

JSON은 공개되어 있고 AWS 자격 증명이 필요 없습니다. Python 표준 라이브러리만으로 이렇게 씁니다.

```python
import json, urllib.request

cat = json.load(urllib.request.urlopen("https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json"))

def model_id(model, region):
    m = cat["models"][model]
    if "ON_DEMAND" in m["regions"].get(region, []):
        return model  # 그 리전에서 맨 ID로 처리
    ps = [p for p in m.get("profiles", []) if region in cat["profiles"][p]["from"]]
    return min(ps, key=lambda p: cat["profiles"][p]["scope"] == "global", default=None)  # 지역 profile 먼저, 없으면 global

model_id("anthropic.claude-opus-5-5", "eu-central-1")  # 'eu.anthropic.claude-opus-5-5'
```

필드 의미와 앞으로도 바뀌지 않을 부분은 [DATA.md](../DATA.md)에 적어 두었습니다.

## Claude Code에서 쓰기

이 저장소는 Claude Code 플러그인이기도 합니다. 플러그인의 스킬이 같은 JSON을 읽어서, 에이전트가 기억에 기대지 않고 리전에 맞는 ID를 고릅니다.

```
/plugin install bedrock-model-id --marketplace kimnamu/aws-bedrock-model-support
```

예전 버전이라면 `/plugin marketplace add kimnamu/aws-bedrock-model-support`를 먼저 실행하고 `/plugin install bedrock-model-id@aws-bedrock-model-support`로 설치합니다. 다른 에이전트는 [skills/bedrock-model-id/SKILL.md](../skills/bedrock-model-id/SKILL.md)를 바로 읽으면 됩니다.

## 데이터는 어디서 오나

17개 리전에서 `ListFoundationModels`와 `ListInferenceProfiles`를 매시간 부릅니다. us-east-1에서는 활성 텍스트 모델마다 Converse 요청을 파라미터별로 하루 한 번 보내고, AWS 문서의 수명주기 표도 하루 한 번 읽어 API 값과 비교합니다. 리전별 지연 시간은 리전마다 둔 Lambda가 ConverseStream을 부른 단건 측정이라 SLA로 읽으면 안 됩니다.

AWS가 만든 페이지가 아니라 개인이 운영하는 커뮤니티 프로젝트입니다. 틀린 값을 발견하면 [이슈](https://github.com/kimnamu/aws-bedrock-model-support/issues)로 알려 주세요. 찾던 ID를 여기서 찾았다면 스타를 눌러 주세요. 같은 문제를 겪는 사람이 이 저장소를 찾기 쉬워집니다.
