# Which Bedrock model ID to call, by region

Generated from [catalog.json](docs/data/catalog.json) at 2026-12-21T19:35:01Z. "in-region" means the bare model ID has on-demand throughput there; otherwise call the inference profile shown. Legacy models are left out. Search and per-model detail: [the site](https://kimnamu.github.io/aws-bedrock-model-support/).

[us-east-1](#us-east-1), [us-east-2](#us-east-2), [us-west-1](#us-west-1), [us-west-2](#us-west-2), [ca-central-1](#ca-central-1), [sa-east-1](#sa-east-1), [eu-central-1](#eu-central-1), [eu-west-1](#eu-west-1), [eu-west-2](#eu-west-2), [eu-west-3](#eu-west-3), [eu-north-1](#eu-north-1), [ap-northeast-1](#ap-northeast-1), [ap-northeast-2](#ap-northeast-2), [ap-northeast-3](#ap-northeast-3), [ap-south-1](#ap-south-1), [ap-southeast-1](#ap-southeast-1), [ap-southeast-2](#ap-southeast-2)

## us-east-1

103 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `us.amazon.ergo-1.0` | US profile |
| Nova 2.5 Sonic | Amazon | `amazon.nova-2-5-sonic` | in-region |
| Nova 2 Sonic | Amazon | `amazon.nova-2-sonic-v1:0` | in-region |
| Nova 2 Lite | Amazon | `us.amazon.nova-2-lite-v1:0` | US profile |
| Amazon Nova Multimodal Embeddings | Amazon | `amazon.nova-2-multimodal-embeddings-v1:0` | in-region |
| Titan Embeddings G1 - Text | Amazon | `amazon.titan-embed-text-v1` | in-region |
| Nova Lite | Amazon | `amazon.nova-lite-v1:0` | in-region |
| Nova Micro | Amazon | `amazon.nova-micro-v1:0` | in-region |
| Nova Pro | Amazon | `amazon.nova-pro-v1:0` | in-region |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Titan Text Embeddings v2 | Amazon | `amazon.titan-embed-g1-text-02` | in-region |
| Claude Opus 5.6 | Anthropic | `us.anthropic.claude-opus-5-6` | US profile |
| Claude Sonnet 5.6 | Anthropic | `us.anthropic.claude-sonnet-5-6` | US profile |
| Claude Fable 5.2 | Anthropic | `us.anthropic.claude-fable-5-2` | US profile |
| Claude Haiku 5.5 | Anthropic | `us.anthropic.claude-haiku-5-5` | US profile |
| Claude Sonnet 5.5 | Anthropic | `us.anthropic.claude-sonnet-5-5` | US profile |
| Claude Opus 5.5 | Anthropic | `us.anthropic.claude-opus-5-5` | US profile |
| Claude Fable 5.1 | Anthropic | `us.anthropic.claude-fable-5-1` | US profile |
| Claude Opus 5 | Anthropic | `us.anthropic.claude-opus-5` | US profile |
| Claude Sonnet 5 | Anthropic | `us.anthropic.claude-sonnet-5` | US profile |
| Claude Fable 5 | Anthropic | `us.anthropic.claude-fable-5` | US profile |
| Claude Opus 4.8 | Anthropic | `us.anthropic.claude-opus-4-8` | US profile |
| Claude Opus 4.7 | Anthropic | `us.anthropic.claude-opus-4-7` | US profile |
| Claude Sonnet 4.6 | Anthropic | `us.anthropic.claude-sonnet-4-6` | US profile |
| Claude Opus 4.6 | Anthropic | `us.anthropic.claude-opus-4-6-v1` | US profile |
| Claude Haiku 4.5 | Anthropic | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | US profile |
| Embed v4 | Cohere | `cohere.embed-v4:0` | in-region |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| Rerank 3.5 | Cohere | `cohere.rerank-v3-5:0` | in-region |
| DeepSeek V3.2 | DeepSeek | `deepseek.v3.2` | in-region |
| Gemma 3 12B IT | Google | `google.gemma-3-12b-it` | in-region |
| Gemma 3 27B PT | Google | `google.gemma-3-27b-it` | in-region |
| Gemma 3 4B IT | Google | `google.gemma-3-4b-it` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| MiniMax M2 | MiniMax | `minimax.minimax-m2` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Magistral Small 2509 | Mistral AI | `mistral.magistral-small-2509` | in-region |
| Ministral 14B 3.0 | Mistral AI | `mistral.ministral-3-14b-instruct` | in-region |
| Ministral 3 8B | Mistral AI | `mistral.ministral-3-8b-instruct` | in-region |
| Ministral 3B | Mistral AI | `mistral.ministral-3-3b-instruct` | in-region |
| Mistral Large 3 | Mistral AI | `mistral.mistral-large-3-675b-instruct` | in-region |
| Voxtral Mini 3B 2507 | Mistral AI | `mistral.voxtral-mini-3b-2507` | in-region |
| Voxtral Small 24B 2507 | Mistral AI | `mistral.voxtral-small-24b-2507` | in-region |
| Pixtral Large (25.02) | Mistral AI | `us.mistral.pixtral-large-2502-v1:0` | US profile |
| Mistral Small (24.02) | Mistral AI | `mistral.mistral-small-2402-v1:0` | in-region |
| Mistral Large (24.02) | Mistral AI | `mistral.mistral-large-2402-v1:0` | in-region |
| Kimi K3.1 | Moonshot AI | `us.moonshotai.kimi-k3.1` | US profile |
| Kimi K3 | Moonshot AI | `us.moonshotai.kimi-k3` | US profile |
| Kimi K2.5 | Moonshot AI | `moonshotai.kimi-k2.5` | in-region |
| Kimi K2 Thinking | Moonshot AI | `moonshot.kimi-k2-thinking` | in-region |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| Nemotron Nano 3 30B | NVIDIA | `nvidia.nemotron-nano-3-30b` | in-region |
| NVIDIA Nemotron Nano 12B v2 VL BF16 | NVIDIA | `nvidia.nemotron-nano-12b-v2` | in-region |
| NVIDIA Nemotron Nano 9B v2 | NVIDIA | `nvidia.nemotron-nano-9b-v2` | in-region |
| GPT-6.3 Astra | OpenAI | `us.openai.gpt-6.3-astra` | US profile |
| GPT-6.2 Astra | OpenAI | `us.openai.gpt-6.2-astra` | US profile |
| GPT-6.2 Sol | OpenAI | `us.openai.gpt-6.2-sol` | US profile |
| GPT-6.1 Terra | OpenAI | `us.openai.gpt-6.1-terra` | US profile |
| GPT-6.1 Sol | OpenAI | `us.openai.gpt-6.1-sol` | US profile |
| GPT-6 Luna | OpenAI | `us.openai.gpt-6-luna` | US profile |
| GPT-6 Sol | OpenAI | `us.openai.gpt-6-sol` | US profile |
| GPT-6 Astra | OpenAI | `us.openai.gpt-6-astra` | US profile |
| GPT-5.6 Luna | OpenAI | `us.openai.gpt-5.6-luna` | US profile |
| GPT-5.6 Sol | OpenAI | `us.openai.gpt-5.6-sol` | US profile |
| GPT-5.6 Terra | OpenAI | `us.openai.gpt-5.6-terra` | US profile |
| GPT 5.5 | OpenAI | `us.openai.gpt-5.5` | US profile |
| GPT 5.4 | OpenAI | `us.openai.gpt-5.4` | US profile |
| GPT OSS Safeguard 120B | OpenAI | `openai.gpt-oss-safeguard-120b` | in-region |
| GPT OSS Safeguard 20B | OpenAI | `openai.gpt-oss-safeguard-20b` | in-region |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 Coder Next | Qwen | `qwen.qwen3-coder-next` | in-region |
| Qwen3 Next 80B A3B | Qwen | `qwen.qwen3-next-80b-a3b` | in-region |
| Qwen3 VL 235B A22B | Qwen | `qwen.qwen3-vl-235b-a22b` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Stable Image Conservative Upscale | Stability AI | `us.stability.stable-conservative-upscale-v1:0` | US profile |
| Stable Image Control Sketch | Stability AI | `us.stability.stable-image-control-sketch-v1:0` | US profile |
| Stable Image Control Structure | Stability AI | `us.stability.stable-image-control-structure-v1:0` | US profile |
| Stable Image Creative Upscale | Stability AI | `us.stability.stable-creative-upscale-v1:0` | US profile |
| Stable Image Erase Object | Stability AI | `us.stability.stable-image-erase-object-v1:0` | US profile |
| Stable Image Fast Upscale | Stability AI | `us.stability.stable-fast-upscale-v1:0` | US profile |
| Stable Image Inpaint | Stability AI | `us.stability.stable-image-inpaint-v1:0` | US profile |
| Stable Image Outpaint | Stability AI | `us.stability.stable-outpaint-v1:0` | US profile |
| Stable Image Remove Background | Stability AI | `us.stability.stable-image-remove-background-v1:0` | US profile |
| Stable Image Search and Recolor | Stability AI | `us.stability.stable-image-search-recolor-v1:0` | US profile |
| Stable Image Search and Replace | Stability AI | `us.stability.stable-image-search-replace-v1:0` | US profile |
| Stable Image Style Guide | Stability AI | `us.stability.stable-image-style-guide-v1:0` | US profile |
| Stable Image Style Transfer | Stability AI | `us.stability.stable-style-transfer-v1:0` | US profile |
| Pegasus v1.5 | TwelveLabs | `us.twelvelabs.pegasus-1-5-v1:0` | US profile |
| Marengo Embed 3.0 | TwelveLabs | `twelvelabs.marengo-embed-3-0-v1:0` | in-region |
| Marengo Embed v2.7 | TwelveLabs | `twelvelabs.marengo-embed-2-7-v1:0` | in-region |
| Writer Palmyra Vision 7B | Writer | `writer.palmyra-vision-7b` | in-region |
| GLM 5.3 | Z.AI | `us.zai.glm-5.3` | US profile |
| GLM 5 | Z.AI | `zai.glm-5` | in-region |
| GLM 4.7 | Z.AI | `zai.glm-4.7` | in-region |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `us.zai.glm-5.4` | US profile |
| Grok 4.7 | xAI | `us.xai.grok-4.7` | US profile |
| Grok 4.6 | xAI | `us.xai.grok-4.6` | US profile |

## us-east-2

92 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `us.amazon.ergo-1.0` | US profile |
| Nova 2 Lite | Amazon | `us.amazon.nova-2-lite-v1:0` | US profile |
| Nova Lite | Amazon | `amazon.nova-lite-v1:0` | in-region |
| Nova Micro | Amazon | `us.amazon.nova-micro-v1:0` | US profile |
| Nova Pro | Amazon | `us.amazon.nova-pro-v1:0` | US profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Claude Opus 5.6 | Anthropic | `us.anthropic.claude-opus-5-6` | US profile |
| Claude Sonnet 5.6 | Anthropic | `us.anthropic.claude-sonnet-5-6` | US profile |
| Claude Fable 5.2 | Anthropic | `us.anthropic.claude-fable-5-2` | US profile |
| Claude Haiku 5.5 | Anthropic | `us.anthropic.claude-haiku-5-5` | US profile |
| Claude Sonnet 5.5 | Anthropic | `us.anthropic.claude-sonnet-5-5` | US profile |
| Claude Opus 5.5 | Anthropic | `us.anthropic.claude-opus-5-5` | US profile |
| Claude Fable 5.1 | Anthropic | `us.anthropic.claude-fable-5-1` | US profile |
| Claude Opus 5 | Anthropic | `us.anthropic.claude-opus-5` | US profile |
| Claude Sonnet 5 | Anthropic | `us.anthropic.claude-sonnet-5` | US profile |
| Claude Fable 5 | Anthropic | `us.anthropic.claude-fable-5` | US profile |
| Claude Opus 4.8 | Anthropic | `us.anthropic.claude-opus-4-8` | US profile |
| Claude Opus 4.7 | Anthropic | `us.anthropic.claude-opus-4-7` | US profile |
| Claude Sonnet 4.6 | Anthropic | `us.anthropic.claude-sonnet-4-6` | US profile |
| Claude Opus 4.6 | Anthropic | `us.anthropic.claude-opus-4-6-v1` | US profile |
| Claude Haiku 4.5 | Anthropic | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | US profile |
| Embed v4 | Cohere | `us.cohere.embed-v4:0` | US profile |
| DeepSeek V3.2 | DeepSeek | `deepseek.v3.2` | in-region |
| DeepSeek-V3.1 | DeepSeek | `deepseek.v3-v1:0` | in-region |
| Gemma 3 12B IT | Google | `google.gemma-3-12b-it` | in-region |
| Gemma 3 27B PT | Google | `google.gemma-3-27b-it` | in-region |
| Gemma 3 4B IT | Google | `google.gemma-3-4b-it` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| MiniMax M2 | MiniMax | `minimax.minimax-m2` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Magistral Small 2509 | Mistral AI | `mistral.magistral-small-2509` | in-region |
| Ministral 14B 3.0 | Mistral AI | `mistral.ministral-3-14b-instruct` | in-region |
| Ministral 3 8B | Mistral AI | `mistral.ministral-3-8b-instruct` | in-region |
| Ministral 3B | Mistral AI | `mistral.ministral-3-3b-instruct` | in-region |
| Mistral Large 3 | Mistral AI | `mistral.mistral-large-3-675b-instruct` | in-region |
| Voxtral Mini 3B 2507 | Mistral AI | `mistral.voxtral-mini-3b-2507` | in-region |
| Voxtral Small 24B 2507 | Mistral AI | `mistral.voxtral-small-24b-2507` | in-region |
| Pixtral Large (25.02) | Mistral AI | `us.mistral.pixtral-large-2502-v1:0` | US profile |
| Kimi K3.1 | Moonshot AI | `us.moonshotai.kimi-k3.1` | US profile |
| Kimi K3 | Moonshot AI | `us.moonshotai.kimi-k3` | US profile |
| Kimi K2.5 | Moonshot AI | `moonshotai.kimi-k2.5` | in-region |
| Kimi K2 Thinking | Moonshot AI | `moonshot.kimi-k2-thinking` | in-region |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| Nemotron Nano 3 30B | NVIDIA | `nvidia.nemotron-nano-3-30b` | in-region |
| NVIDIA Nemotron Nano 12B v2 VL BF16 | NVIDIA | `nvidia.nemotron-nano-12b-v2` | in-region |
| NVIDIA Nemotron Nano 9B v2 | NVIDIA | `nvidia.nemotron-nano-9b-v2` | in-region |
| GPT-6.3 Astra | OpenAI | `us.openai.gpt-6.3-astra` | US profile |
| GPT-6.2 Astra | OpenAI | `us.openai.gpt-6.2-astra` | US profile |
| GPT-6.2 Sol | OpenAI | `us.openai.gpt-6.2-sol` | US profile |
| GPT-6.1 Terra | OpenAI | `us.openai.gpt-6.1-terra` | US profile |
| GPT-6.1 Sol | OpenAI | `us.openai.gpt-6.1-sol` | US profile |
| GPT-6 Luna | OpenAI | `us.openai.gpt-6-luna` | US profile |
| GPT-6 Sol | OpenAI | `us.openai.gpt-6-sol` | US profile |
| GPT-6 Astra | OpenAI | `us.openai.gpt-6-astra` | US profile |
| GPT-5.6 Luna | OpenAI | `us.openai.gpt-5.6-luna` | US profile |
| GPT-5.6 Sol | OpenAI | `us.openai.gpt-5.6-sol` | US profile |
| GPT-5.6 Terra | OpenAI | `us.openai.gpt-5.6-terra` | US profile |
| GPT 5.5 | OpenAI | `us.openai.gpt-5.5` | US profile |
| GPT 5.4 | OpenAI | `us.openai.gpt-5.4` | US profile |
| GPT OSS Safeguard 120B | OpenAI | `openai.gpt-oss-safeguard-120b` | in-region |
| GPT OSS Safeguard 20B | OpenAI | `openai.gpt-oss-safeguard-20b` | in-region |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 Next 80B A3B | Qwen | `qwen.qwen3-next-80b-a3b` | in-region |
| Qwen3 VL 235B A22B | Qwen | `qwen.qwen3-vl-235b-a22b` | in-region |
| Qwen3 235B A22B 2507 | Qwen | `qwen.qwen3-235b-a22b-2507-v1:0` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3 Coder 480B A35B Instruct | Qwen | `qwen.qwen3-coder-480b-a35b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Stable Image Conservative Upscale | Stability AI | `us.stability.stable-conservative-upscale-v1:0` | US profile |
| Stable Image Control Sketch | Stability AI | `us.stability.stable-image-control-sketch-v1:0` | US profile |
| Stable Image Control Structure | Stability AI | `us.stability.stable-image-control-structure-v1:0` | US profile |
| Stable Image Creative Upscale | Stability AI | `us.stability.stable-creative-upscale-v1:0` | US profile |
| Stable Image Erase Object | Stability AI | `us.stability.stable-image-erase-object-v1:0` | US profile |
| Stable Image Fast Upscale | Stability AI | `us.stability.stable-fast-upscale-v1:0` | US profile |
| Stable Image Inpaint | Stability AI | `us.stability.stable-image-inpaint-v1:0` | US profile |
| Stable Image Outpaint | Stability AI | `us.stability.stable-outpaint-v1:0` | US profile |
| Stable Image Remove Background | Stability AI | `us.stability.stable-image-remove-background-v1:0` | US profile |
| Stable Image Search and Recolor | Stability AI | `us.stability.stable-image-search-recolor-v1:0` | US profile |
| Stable Image Search and Replace | Stability AI | `us.stability.stable-image-search-replace-v1:0` | US profile |
| Stable Image Style Guide | Stability AI | `us.stability.stable-image-style-guide-v1:0` | US profile |
| Stable Image Style Transfer | Stability AI | `us.stability.stable-style-transfer-v1:0` | US profile |
| Pegasus v1.5 | TwelveLabs | `us.twelvelabs.pegasus-1-5-v1:0` | US profile |
| Writer Palmyra Vision 7B | Writer | `writer.palmyra-vision-7b` | in-region |
| GLM 5.3 | Z.AI | `us.zai.glm-5.3` | US profile |
| GLM 5 | Z.AI | `zai.glm-5` | in-region |
| GLM 4.7 | Z.AI | `zai.glm-4.7` | in-region |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `us.zai.glm-5.4` | US profile |
| Grok 4.7 | xAI | `us.xai.grok-4.7` | US profile |
| Grok 4.6 | xAI | `us.xai.grok-4.6` | US profile |

## us-west-1

40 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `us.amazon.ergo-1.0` | US profile |
| Nova 2 Lite | Amazon | `us.amazon.nova-2-lite-v1:0` | US profile |
| Nova Lite | Amazon | `us.amazon.nova-lite-v1:0` | US profile |
| Nova Pro | Amazon | `us.amazon.nova-pro-v1:0` | US profile |
| Claude Opus 5.6 | Anthropic | `us.anthropic.claude-opus-5-6` | US profile |
| Claude Sonnet 5.6 | Anthropic | `us.anthropic.claude-sonnet-5-6` | US profile |
| Claude Fable 5.2 | Anthropic | `us.anthropic.claude-fable-5-2` | US profile |
| Claude Haiku 5.5 | Anthropic | `us.anthropic.claude-haiku-5-5` | US profile |
| Claude Sonnet 5.5 | Anthropic | `us.anthropic.claude-sonnet-5-5` | US profile |
| Claude Opus 5.5 | Anthropic | `us.anthropic.claude-opus-5-5` | US profile |
| Claude Fable 5.1 | Anthropic | `us.anthropic.claude-fable-5-1` | US profile |
| Claude Opus 5 | Anthropic | `us.anthropic.claude-opus-5` | US profile |
| Claude Sonnet 5 | Anthropic | `us.anthropic.claude-sonnet-5` | US profile |
| Claude Fable 5 | Anthropic | `us.anthropic.claude-fable-5` | US profile |
| Claude Opus 4.8 | Anthropic | `us.anthropic.claude-opus-4-8` | US profile |
| Claude Opus 4.7 | Anthropic | `us.anthropic.claude-opus-4-7` | US profile |
| Claude Sonnet 4.6 | Anthropic | `us.anthropic.claude-sonnet-4-6` | US profile |
| Claude Opus 4.6 | Anthropic | `us.anthropic.claude-opus-4-6-v1` | US profile |
| Claude Haiku 4.5 | Anthropic | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | US profile |
| Embed v4 | Cohere | `us.cohere.embed-v4:0` | US profile |
| Kimi K3.1 | Moonshot AI | `us.moonshotai.kimi-k3.1` | US profile |
| Kimi K3 | Moonshot AI | `us.moonshotai.kimi-k3` | US profile |
| GPT-6.3 Astra | OpenAI | `us.openai.gpt-6.3-astra` | US profile |
| GPT-6.2 Astra | OpenAI | `us.openai.gpt-6.2-astra` | US profile |
| GPT-6.2 Sol | OpenAI | `us.openai.gpt-6.2-sol` | US profile |
| GPT-6.1 Terra | OpenAI | `us.openai.gpt-6.1-terra` | US profile |
| GPT-6.1 Sol | OpenAI | `us.openai.gpt-6.1-sol` | US profile |
| GPT-6 Luna | OpenAI | `us.openai.gpt-6-luna` | US profile |
| GPT-6 Sol | OpenAI | `us.openai.gpt-6-sol` | US profile |
| GPT-6 Astra | OpenAI | `us.openai.gpt-6-astra` | US profile |
| GPT-5.6 Luna | OpenAI | `us.openai.gpt-5.6-luna` | US profile |
| GPT-5.6 Sol | OpenAI | `us.openai.gpt-5.6-sol` | US profile |
| GPT-5.6 Terra | OpenAI | `us.openai.gpt-5.6-terra` | US profile |
| GPT 5.5 | OpenAI | `us.openai.gpt-5.5` | US profile |
| GPT 5.4 | OpenAI | `us.openai.gpt-5.4` | US profile |
| Pegasus v1.5 | TwelveLabs | `us.twelvelabs.pegasus-1-5-v1:0` | US profile |
| GLM 5.3 | Z.AI | `us.zai.glm-5.3` | US profile |
| GLM 5.4 | Z.AI | `us.zai.glm-5.4` | US profile |
| Grok 4.7 | xAI | `us.xai.grok-4.7` | US profile |
| Grok 4.6 | xAI | `us.xai.grok-4.6` | US profile |

## us-west-2

104 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `us.amazon.ergo-1.0` | US profile |
| Nova 2.5 Sonic | Amazon | `amazon.nova-2-5-sonic` | in-region |
| Nova 2 Sonic | Amazon | `amazon.nova-2-sonic-v1:0` | in-region |
| Nova 2 Lite | Amazon | `us.amazon.nova-2-lite-v1:0` | US profile |
| Rerank 1.0 | Amazon | `amazon.rerank-v1:0` | in-region |
| Titan Embeddings G1 - Text | Amazon | `amazon.titan-embed-text-v1` | in-region |
| Nova Lite | Amazon | `amazon.nova-lite-v1:0` | in-region |
| Nova Micro | Amazon | `us.amazon.nova-micro-v1:0` | US profile |
| Nova Pro | Amazon | `us.amazon.nova-pro-v1:0` | US profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Titan Text Embeddings v2 | Amazon | `amazon.titan-embed-g1-text-02` | in-region |
| Claude Opus 5.6 | Anthropic | `us.anthropic.claude-opus-5-6` | US profile |
| Claude Sonnet 5.6 | Anthropic | `us.anthropic.claude-sonnet-5-6` | US profile |
| Claude Fable 5.2 | Anthropic | `us.anthropic.claude-fable-5-2` | US profile |
| Claude Haiku 5.5 | Anthropic | `us.anthropic.claude-haiku-5-5` | US profile |
| Claude Sonnet 5.5 | Anthropic | `us.anthropic.claude-sonnet-5-5` | US profile |
| Claude Opus 5.5 | Anthropic | `us.anthropic.claude-opus-5-5` | US profile |
| Claude Fable 5.1 | Anthropic | `us.anthropic.claude-fable-5-1` | US profile |
| Claude Opus 5 | Anthropic | `us.anthropic.claude-opus-5` | US profile |
| Claude Sonnet 5 | Anthropic | `us.anthropic.claude-sonnet-5` | US profile |
| Claude Fable 5 | Anthropic | `us.anthropic.claude-fable-5` | US profile |
| Claude Opus 4.8 | Anthropic | `us.anthropic.claude-opus-4-8` | US profile |
| Claude Opus 4.7 | Anthropic | `us.anthropic.claude-opus-4-7` | US profile |
| Claude Sonnet 4.6 | Anthropic | `us.anthropic.claude-sonnet-4-6` | US profile |
| Claude Opus 4.6 | Anthropic | `us.anthropic.claude-opus-4-6-v1` | US profile |
| Claude Haiku 4.5 | Anthropic | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | US profile |
| Embed v4 | Cohere | `us.cohere.embed-v4:0` | US profile |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| Rerank 3.5 | Cohere | `cohere.rerank-v3-5:0` | in-region |
| DeepSeek V3.2 | DeepSeek | `deepseek.v3.2` | in-region |
| DeepSeek-V3.1 | DeepSeek | `deepseek.v3-v1:0` | in-region |
| Gemma 3 12B IT | Google | `google.gemma-3-12b-it` | in-region |
| Gemma 3 27B PT | Google | `google.gemma-3-27b-it` | in-region |
| Gemma 3 4B IT | Google | `google.gemma-3-4b-it` | in-region |
| Ray v2 | Luma AI | `luma.ray-v2:0` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| MiniMax M2 | MiniMax | `minimax.minimax-m2` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Magistral Small 2509 | Mistral AI | `mistral.magistral-small-2509` | in-region |
| Ministral 14B 3.0 | Mistral AI | `mistral.ministral-3-14b-instruct` | in-region |
| Ministral 3 8B | Mistral AI | `mistral.ministral-3-8b-instruct` | in-region |
| Ministral 3B | Mistral AI | `mistral.ministral-3-3b-instruct` | in-region |
| Mistral Large 3 | Mistral AI | `mistral.mistral-large-3-675b-instruct` | in-region |
| Voxtral Mini 3B 2507 | Mistral AI | `mistral.voxtral-mini-3b-2507` | in-region |
| Voxtral Small 24B 2507 | Mistral AI | `mistral.voxtral-small-24b-2507` | in-region |
| Pixtral Large (25.02) | Mistral AI | `us.mistral.pixtral-large-2502-v1:0` | US profile |
| Mistral Large (24.07) | Mistral AI | `mistral.mistral-large-2407-v1:0` | in-region |
| Mistral Large (24.02) | Mistral AI | `mistral.mistral-large-2402-v1:0` | in-region |
| Kimi K3.1 | Moonshot AI | `us.moonshotai.kimi-k3.1` | US profile |
| Kimi K3 | Moonshot AI | `us.moonshotai.kimi-k3` | US profile |
| Kimi K2.5 | Moonshot AI | `moonshotai.kimi-k2.5` | in-region |
| Kimi K2 Thinking | Moonshot AI | `moonshot.kimi-k2-thinking` | in-region |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| Nemotron Nano 3 30B | NVIDIA | `nvidia.nemotron-nano-3-30b` | in-region |
| NVIDIA Nemotron Nano 12B v2 VL BF16 | NVIDIA | `nvidia.nemotron-nano-12b-v2` | in-region |
| NVIDIA Nemotron Nano 9B v2 | NVIDIA | `nvidia.nemotron-nano-9b-v2` | in-region |
| GPT-6.3 Astra | OpenAI | `us.openai.gpt-6.3-astra` | US profile |
| GPT-6.2 Astra | OpenAI | `us.openai.gpt-6.2-astra` | US profile |
| GPT-6.2 Sol | OpenAI | `us.openai.gpt-6.2-sol` | US profile |
| GPT-6.1 Terra | OpenAI | `us.openai.gpt-6.1-terra` | US profile |
| GPT-6.1 Sol | OpenAI | `us.openai.gpt-6.1-sol` | US profile |
| GPT-6 Luna | OpenAI | `us.openai.gpt-6-luna` | US profile |
| GPT-6 Sol | OpenAI | `us.openai.gpt-6-sol` | US profile |
| GPT-6 Astra | OpenAI | `us.openai.gpt-6-astra` | US profile |
| GPT-5.6 Luna | OpenAI | `us.openai.gpt-5.6-luna` | US profile |
| GPT-5.6 Sol | OpenAI | `us.openai.gpt-5.6-sol` | US profile |
| GPT-5.6 Terra | OpenAI | `us.openai.gpt-5.6-terra` | US profile |
| GPT 5.5 | OpenAI | `us.openai.gpt-5.5` | US profile |
| GPT 5.4 | OpenAI | `us.openai.gpt-5.4` | US profile |
| GPT OSS Safeguard 120B | OpenAI | `openai.gpt-oss-safeguard-120b` | in-region |
| GPT OSS Safeguard 20B | OpenAI | `openai.gpt-oss-safeguard-20b` | in-region |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 Next 80B A3B | Qwen | `qwen.qwen3-next-80b-a3b` | in-region |
| Qwen3 VL 235B A22B | Qwen | `qwen.qwen3-vl-235b-a22b` | in-region |
| Qwen3 235B A22B 2507 | Qwen | `qwen.qwen3-235b-a22b-2507-v1:0` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3 Coder 480B A35B Instruct | Qwen | `qwen.qwen3-coder-480b-a35b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Stable Image Conservative Upscale | Stability AI | `us.stability.stable-conservative-upscale-v1:0` | US profile |
| Stable Image Control Sketch | Stability AI | `us.stability.stable-image-control-sketch-v1:0` | US profile |
| Stable Image Control Structure | Stability AI | `us.stability.stable-image-control-structure-v1:0` | US profile |
| Stable Image Creative Upscale | Stability AI | `us.stability.stable-creative-upscale-v1:0` | US profile |
| Stable Image Erase Object | Stability AI | `us.stability.stable-image-erase-object-v1:0` | US profile |
| Stable Image Fast Upscale | Stability AI | `us.stability.stable-fast-upscale-v1:0` | US profile |
| Stable Image Inpaint | Stability AI | `us.stability.stable-image-inpaint-v1:0` | US profile |
| Stable Image Outpaint | Stability AI | `us.stability.stable-outpaint-v1:0` | US profile |
| Stable Image Remove Background | Stability AI | `us.stability.stable-image-remove-background-v1:0` | US profile |
| Stable Image Search and Recolor | Stability AI | `us.stability.stable-image-search-recolor-v1:0` | US profile |
| Stable Image Search and Replace | Stability AI | `us.stability.stable-image-search-replace-v1:0` | US profile |
| Stable Image Style Guide | Stability AI | `us.stability.stable-image-style-guide-v1:0` | US profile |
| Stable Image Style Transfer | Stability AI | `us.stability.stable-style-transfer-v1:0` | US profile |
| Pegasus v1.5 | TwelveLabs | `us.twelvelabs.pegasus-1-5-v1:0` | US profile |
| Writer Palmyra Vision 7B | Writer | `writer.palmyra-vision-7b` | in-region |
| GLM 5.3 | Z.AI | `us.zai.glm-5.3` | US profile |
| GLM 5 | Z.AI | `zai.glm-5` | in-region |
| GLM 4.7 | Z.AI | `zai.glm-4.7` | in-region |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `us.zai.glm-5.4` | US profile |
| Grok 4.7 | xAI | `us.xai.grok-4.7` | US profile |
| Grok 4.6 | xAI | `us.xai.grok-4.6` | US profile |

## ca-central-1

46 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2 Lite | Amazon | `us.amazon.nova-2-lite-v1:0` | US profile |
| Rerank 1.0 | Amazon | `amazon.rerank-v1:0` | in-region |
| Nova Lite | Amazon | `ca.amazon.nova-lite-v1:0` | CA profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Claude Opus 5.6 | Anthropic | `us.anthropic.claude-opus-5-6` | US profile |
| Claude Sonnet 5.6 | Anthropic | `us.anthropic.claude-sonnet-5-6` | US profile |
| Claude Fable 5.2 | Anthropic | `us.anthropic.claude-fable-5-2` | US profile |
| Claude Haiku 5.5 | Anthropic | `us.anthropic.claude-haiku-5-5` | US profile |
| Claude Sonnet 5.5 | Anthropic | `us.anthropic.claude-sonnet-5-5` | US profile |
| Claude Opus 5.5 | Anthropic | `us.anthropic.claude-opus-5-5` | US profile |
| Claude Fable 5.1 | Anthropic | `us.anthropic.claude-fable-5-1` | US profile |
| Claude Opus 5 | Anthropic | `us.anthropic.claude-opus-5` | US profile |
| Claude Sonnet 5 | Anthropic | `us.anthropic.claude-sonnet-5` | US profile |
| Claude Fable 5 | Anthropic | `us.anthropic.claude-fable-5` | US profile |
| Claude Opus 4.8 | Anthropic | `us.anthropic.claude-opus-4-8` | US profile |
| Claude Opus 4.7 | Anthropic | `us.anthropic.claude-opus-4-7` | US profile |
| Claude Sonnet 4.6 | Anthropic | `us.anthropic.claude-sonnet-4-6` | US profile |
| Claude Opus 4.6 | Anthropic | `us.anthropic.claude-opus-4-6-v1` | US profile |
| Claude Haiku 4.5 | Anthropic | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | US profile |
| Embed v4 | Cohere | `global.cohere.embed-v4:0` | global profile |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| Rerank 3.5 | Cohere | `cohere.rerank-v3-5:0` | in-region |
| Mistral Large (24.02) | Mistral AI | `mistral.mistral-large-2402-v1:0` | in-region |
| Kimi K3.1 | Moonshot AI | `us.moonshotai.kimi-k3.1` | US profile |
| Kimi K3 | Moonshot AI | `us.moonshotai.kimi-k3` | US profile |
| GPT-6.3 Astra | OpenAI | `us.openai.gpt-6.3-astra` | US profile |
| GPT-6.2 Astra | OpenAI | `us.openai.gpt-6.2-astra` | US profile |
| GPT-6.2 Sol | OpenAI | `us.openai.gpt-6.2-sol` | US profile |
| GPT-6.1 Terra | OpenAI | `us.openai.gpt-6.1-terra` | US profile |
| GPT-6.1 Sol | OpenAI | `us.openai.gpt-6.1-sol` | US profile |
| GPT-6 Luna | OpenAI | `us.openai.gpt-6-luna` | US profile |
| GPT-6 Sol | OpenAI | `us.openai.gpt-6-sol` | US profile |
| GPT-6 Astra | OpenAI | `us.openai.gpt-6-astra` | US profile |
| GPT-5.6 Luna | OpenAI | `us.openai.gpt-5.6-luna` | US profile |
| GPT-5.6 Sol | OpenAI | `us.openai.gpt-5.6-sol` | US profile |
| GPT-5.6 Terra | OpenAI | `us.openai.gpt-5.6-terra` | US profile |
| GPT 5.5 | OpenAI | `us.openai.gpt-5.5` | US profile |
| GPT 5.4 | OpenAI | `us.openai.gpt-5.4` | US profile |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `us.xai.grok-4.7` | US profile |
| Grok 4.6 | xAI | `us.xai.grok-4.6` | US profile |

## sa-east-1

74 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `global.anthropic.claude-haiku-5-5` | global profile |
| Claude Sonnet 5.5 | Anthropic | `global.anthropic.claude-sonnet-5-5` | global profile |
| Claude Opus 5.5 | Anthropic | `global.anthropic.claude-opus-5-5` | global profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `global.anthropic.claude-opus-5` | global profile |
| Claude Sonnet 5 | Anthropic | `global.anthropic.claude-sonnet-5` | global profile |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `global.anthropic.claude-opus-4-8` | global profile |
| Claude Opus 4.7 | Anthropic | `global.anthropic.claude-opus-4-7` | global profile |
| Claude Sonnet 4.6 | Anthropic | `global.anthropic.claude-sonnet-4-6` | global profile |
| Claude Opus 4.6 | Anthropic | `global.anthropic.claude-opus-4-6-v1` | global profile |
| Claude Haiku 4.5 | Anthropic | `global.anthropic.claude-haiku-4-5-20251001-v1:0` | global profile |
| Embed v4 | Cohere | `global.cohere.embed-v4:0` | global profile |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| DeepSeek V3.2 | DeepSeek | `deepseek.v3.2` | in-region |
| Gemma 3 12B IT | Google | `google.gemma-3-12b-it` | in-region |
| Gemma 3 27B PT | Google | `google.gemma-3-27b-it` | in-region |
| Gemma 3 4B IT | Google | `google.gemma-3-4b-it` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| MiniMax M2 | MiniMax | `minimax.minimax-m2` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Magistral Small 2509 | Mistral AI | `mistral.magistral-small-2509` | in-region |
| Ministral 14B 3.0 | Mistral AI | `mistral.ministral-3-14b-instruct` | in-region |
| Ministral 3 8B | Mistral AI | `mistral.ministral-3-8b-instruct` | in-region |
| Ministral 3B | Mistral AI | `mistral.ministral-3-3b-instruct` | in-region |
| Mistral Large 3 | Mistral AI | `mistral.mistral-large-3-675b-instruct` | in-region |
| Voxtral Mini 3B 2507 | Mistral AI | `mistral.voxtral-mini-3b-2507` | in-region |
| Voxtral Small 24B 2507 | Mistral AI | `mistral.voxtral-small-24b-2507` | in-region |
| Mistral Large (24.02) | Mistral AI | `mistral.mistral-large-2402-v1:0` | in-region |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| Kimi K2.5 | Moonshot AI | `moonshotai.kimi-k2.5` | in-region |
| Kimi K2 Thinking | Moonshot AI | `moonshot.kimi-k2-thinking` | in-region |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| Nemotron Nano 3 30B | NVIDIA | `nvidia.nemotron-nano-3-30b` | in-region |
| NVIDIA Nemotron Nano 12B v2 VL BF16 | NVIDIA | `nvidia.nemotron-nano-12b-v2` | in-region |
| NVIDIA Nemotron Nano 9B v2 | NVIDIA | `nvidia.nemotron-nano-9b-v2` | in-region |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| GPT OSS Safeguard 120B | OpenAI | `openai.gpt-oss-safeguard-120b` | in-region |
| GPT OSS Safeguard 20B | OpenAI | `openai.gpt-oss-safeguard-20b` | in-region |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 Next 80B A3B | Qwen | `qwen.qwen3-next-80b-a3b` | in-region |
| Qwen3 VL 235B A22B | Qwen | `qwen.qwen3-vl-235b-a22b` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5 | Z.AI | `zai.glm-5` | in-region |
| GLM 4.7 | Z.AI | `zai.glm-4.7` | in-region |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## eu-central-1

59 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2 Lite | Amazon | `eu.amazon.nova-2-lite-v1:0` | EU profile |
| Rerank 1.0 | Amazon | `amazon.rerank-v1:0` | in-region |
| Titan Embeddings G1 - Text | Amazon | `amazon.titan-embed-text-v1` | in-region |
| Nova Lite | Amazon | `eu.amazon.nova-lite-v1:0` | EU profile |
| Nova Micro | Amazon | `eu.amazon.nova-micro-v1:0` | EU profile |
| Nova Pro | Amazon | `eu.amazon.nova-pro-v1:0` | EU profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `eu.anthropic.claude-haiku-5-5` | EU profile |
| Claude Sonnet 5.5 | Anthropic | `eu.anthropic.claude-sonnet-5-5` | EU profile |
| Claude Opus 5.5 | Anthropic | `eu.anthropic.claude-opus-5-5` | EU profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `eu.anthropic.claude-opus-5` | EU profile |
| Claude Sonnet 5 | Anthropic | `eu.anthropic.claude-sonnet-5` | EU profile |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `eu.anthropic.claude-opus-4-8` | EU profile |
| Claude Opus 4.7 | Anthropic | `eu.anthropic.claude-opus-4-7` | EU profile |
| Claude Sonnet 4.6 | Anthropic | `eu.anthropic.claude-sonnet-4-6` | EU profile |
| Claude Opus 4.6 | Anthropic | `eu.anthropic.claude-opus-4-6-v1` | EU profile |
| Claude Haiku 4.5 | Anthropic | `eu.anthropic.claude-haiku-4-5-20251001-v1:0` | EU profile |
| Embed v4 | Cohere | `eu.cohere.embed-v4:0` | EU profile |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| Rerank 3.5 | Cohere | `cohere.rerank-v3-5:0` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Pixtral Large (25.02) | Mistral AI | `eu.mistral.pixtral-large-2502-v1:0` | EU profile |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 235B A22B 2507 | Qwen | `qwen.qwen3-235b-a22b-2507-v1:0` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## eu-west-1

75 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2 Lite | Amazon | `eu.amazon.nova-2-lite-v1:0` | EU profile |
| Nova Lite | Amazon | `eu.amazon.nova-lite-v1:0` | EU profile |
| Nova Micro | Amazon | `eu.amazon.nova-micro-v1:0` | EU profile |
| Nova Pro | Amazon | `eu.amazon.nova-pro-v1:0` | EU profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `eu.anthropic.claude-haiku-5-5` | EU profile |
| Claude Sonnet 5.5 | Anthropic | `eu.anthropic.claude-sonnet-5-5` | EU profile |
| Claude Opus 5.5 | Anthropic | `eu.anthropic.claude-opus-5-5` | EU profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `eu.anthropic.claude-opus-5` | EU profile |
| Claude Sonnet 5 | Anthropic | `eu.anthropic.claude-sonnet-5` | EU profile |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `eu.anthropic.claude-opus-4-8` | EU profile |
| Claude Opus 4.7 | Anthropic | `eu.anthropic.claude-opus-4-7` | EU profile |
| Claude Sonnet 4.6 | Anthropic | `eu.anthropic.claude-sonnet-4-6` | EU profile |
| Claude Opus 4.6 | Anthropic | `eu.anthropic.claude-opus-4-6-v1` | EU profile |
| Claude Haiku 4.5 | Anthropic | `eu.anthropic.claude-haiku-4-5-20251001-v1:0` | EU profile |
| Embed v4 | Cohere | `cohere.embed-v4:0` | in-region |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| Gemma 3 12B IT | Google | `google.gemma-3-12b-it` | in-region |
| Gemma 3 27B PT | Google | `google.gemma-3-27b-it` | in-region |
| Gemma 3 4B IT | Google | `google.gemma-3-4b-it` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| MiniMax M2 | MiniMax | `minimax.minimax-m2` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Magistral Small 2509 | Mistral AI | `mistral.magistral-small-2509` | in-region |
| Ministral 14B 3.0 | Mistral AI | `mistral.ministral-3-14b-instruct` | in-region |
| Ministral 3 8B | Mistral AI | `mistral.ministral-3-8b-instruct` | in-region |
| Ministral 3B | Mistral AI | `mistral.ministral-3-3b-instruct` | in-region |
| Voxtral Mini 3B 2507 | Mistral AI | `mistral.voxtral-mini-3b-2507` | in-region |
| Voxtral Small 24B 2507 | Mistral AI | `mistral.voxtral-small-24b-2507` | in-region |
| Pixtral Large (25.02) | Mistral AI | `eu.mistral.pixtral-large-2502-v1:0` | EU profile |
| Mistral Large (24.02) | Mistral AI | `mistral.mistral-large-2402-v1:0` | in-region |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| Nemotron Nano 3 30B | NVIDIA | `nvidia.nemotron-nano-3-30b` | in-region |
| NVIDIA Nemotron Nano 12B v2 VL BF16 | NVIDIA | `nvidia.nemotron-nano-12b-v2` | in-region |
| NVIDIA Nemotron Nano 9B v2 | NVIDIA | `nvidia.nemotron-nano-9b-v2` | in-region |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| GPT OSS Safeguard 120B | OpenAI | `openai.gpt-oss-safeguard-120b` | in-region |
| GPT OSS Safeguard 20B | OpenAI | `openai.gpt-oss-safeguard-20b` | in-region |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 Next 80B A3B | Qwen | `qwen.qwen3-next-80b-a3b` | in-region |
| Qwen3 VL 235B A22B | Qwen | `qwen.qwen3-vl-235b-a22b` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| Marengo Embed 3.0 | TwelveLabs | `eu.twelvelabs.marengo-embed-3-0-v1:0` | EU profile |
| Marengo Embed v2.7 | TwelveLabs | `twelvelabs.marengo-embed-2-7-v1:0` | in-region |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## eu-west-2

80 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2 Lite | Amazon | `global.amazon.nova-2-lite-v1:0` | global profile |
| Nova Lite | Amazon | `amazon.nova-lite-v1:0` | in-region |
| Nova Micro | Amazon | `amazon.nova-micro-v1:0` | in-region |
| Nova Pro | Amazon | `amazon.nova-pro-v1:0` | in-region |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `anthropic.claude-haiku-5-5` | in-region |
| Claude Sonnet 5.5 | Anthropic | `anthropic.claude-sonnet-5-5` | in-region |
| Claude Opus 5.5 | Anthropic | `anthropic.claude-opus-5-5` | in-region |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `eu.anthropic.claude-opus-5` | EU profile |
| Claude Sonnet 5 | Anthropic | `anthropic.claude-sonnet-5` | in-region |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `eu.anthropic.claude-opus-4-8` | EU profile |
| Claude Opus 4.7 | Anthropic | `eu.anthropic.claude-opus-4-7` | EU profile |
| Claude Sonnet 4.6 | Anthropic | `anthropic.claude-sonnet-4-6` | in-region |
| Claude Opus 4.6 | Anthropic | `anthropic.claude-opus-4-6-v1` | in-region |
| Claude Haiku 4.5 | Anthropic | `eu.anthropic.claude-haiku-4-5-20251001-v1:0` | EU profile |
| Embed v4 | Cohere | `eu.cohere.embed-v4:0` | EU profile |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| DeepSeek V3.2 | DeepSeek | `deepseek.v3.2` | in-region |
| DeepSeek-V3.1 | DeepSeek | `deepseek.v3-v1:0` | in-region |
| Gemma 3 12B IT | Google | `google.gemma-3-12b-it` | in-region |
| Gemma 3 27B PT | Google | `google.gemma-3-27b-it` | in-region |
| Gemma 3 4B IT | Google | `google.gemma-3-4b-it` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| MiniMax M2 | MiniMax | `minimax.minimax-m2` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Magistral Small 2509 | Mistral AI | `mistral.magistral-small-2509` | in-region |
| Ministral 14B 3.0 | Mistral AI | `mistral.ministral-3-14b-instruct` | in-region |
| Ministral 3 8B | Mistral AI | `mistral.ministral-3-8b-instruct` | in-region |
| Ministral 3B | Mistral AI | `mistral.ministral-3-3b-instruct` | in-region |
| Voxtral Mini 3B 2507 | Mistral AI | `mistral.voxtral-mini-3b-2507` | in-region |
| Voxtral Small 24B 2507 | Mistral AI | `mistral.voxtral-small-24b-2507` | in-region |
| Mistral Large (24.02) | Mistral AI | `mistral.mistral-large-2402-v1:0` | in-region |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| Kimi K2.5 | Moonshot AI | `moonshotai.kimi-k2.5` | in-region |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| Nemotron Nano 3 30B | NVIDIA | `nvidia.nemotron-nano-3-30b` | in-region |
| NVIDIA Nemotron Nano 12B v2 VL BF16 | NVIDIA | `nvidia.nemotron-nano-12b-v2` | in-region |
| NVIDIA Nemotron Nano 9B v2 | NVIDIA | `nvidia.nemotron-nano-9b-v2` | in-region |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| GPT OSS Safeguard 120B | OpenAI | `openai.gpt-oss-safeguard-120b` | in-region |
| GPT OSS Safeguard 20B | OpenAI | `openai.gpt-oss-safeguard-20b` | in-region |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 Coder Next | Qwen | `qwen.qwen3-coder-next` | in-region |
| Qwen3 Next 80B A3B | Qwen | `qwen.qwen3-next-80b-a3b` | in-region |
| Qwen3 VL 235B A22B | Qwen | `qwen.qwen3-vl-235b-a22b` | in-region |
| Qwen3 235B A22B 2507 | Qwen | `qwen.qwen3-235b-a22b-2507-v1:0` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3 Coder 480B A35B Instruct | Qwen | `qwen.qwen3-coder-480b-a35b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5 | Z.AI | `zai.glm-5` | in-region |
| GLM 4.7 | Z.AI | `zai.glm-4.7` | in-region |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## eu-west-3

47 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2 Lite | Amazon | `eu.amazon.nova-2-lite-v1:0` | EU profile |
| Nova Lite | Amazon | `eu.amazon.nova-lite-v1:0` | EU profile |
| Nova Micro | Amazon | `eu.amazon.nova-micro-v1:0` | EU profile |
| Nova Pro | Amazon | `eu.amazon.nova-pro-v1:0` | EU profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `eu.anthropic.claude-haiku-5-5` | EU profile |
| Claude Sonnet 5.5 | Anthropic | `eu.anthropic.claude-sonnet-5-5` | EU profile |
| Claude Opus 5.5 | Anthropic | `eu.anthropic.claude-opus-5-5` | EU profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `eu.anthropic.claude-opus-5` | EU profile |
| Claude Sonnet 5 | Anthropic | `eu.anthropic.claude-sonnet-5` | EU profile |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `eu.anthropic.claude-opus-4-8` | EU profile |
| Claude Opus 4.7 | Anthropic | `eu.anthropic.claude-opus-4-7` | EU profile |
| Claude Sonnet 4.6 | Anthropic | `eu.anthropic.claude-sonnet-4-6` | EU profile |
| Claude Opus 4.6 | Anthropic | `eu.anthropic.claude-opus-4-6-v1` | EU profile |
| Claude Haiku 4.5 | Anthropic | `eu.anthropic.claude-haiku-4-5-20251001-v1:0` | EU profile |
| Embed v4 | Cohere | `eu.cohere.embed-v4:0` | EU profile |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| Pixtral Large (25.02) | Mistral AI | `eu.mistral.pixtral-large-2502-v1:0` | EU profile |
| Mistral Large (24.02) | Mistral AI | `mistral.mistral-large-2402-v1:0` | in-region |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## eu-north-1

61 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2.5 Sonic | Amazon | `amazon.nova-2-5-sonic` | in-region |
| Nova 2 Sonic | Amazon | `amazon.nova-2-sonic-v1:0` | in-region |
| Nova 2 Lite | Amazon | `eu.amazon.nova-2-lite-v1:0` | EU profile |
| Nova Lite | Amazon | `amazon.nova-lite-v1:0` | in-region |
| Nova Micro | Amazon | `eu.amazon.nova-micro-v1:0` | EU profile |
| Nova Pro | Amazon | `eu.amazon.nova-pro-v1:0` | EU profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `eu.anthropic.claude-haiku-5-5` | EU profile |
| Claude Sonnet 5.5 | Anthropic | `eu.anthropic.claude-sonnet-5-5` | EU profile |
| Claude Opus 5.5 | Anthropic | `eu.anthropic.claude-opus-5-5` | EU profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `eu.anthropic.claude-opus-5` | EU profile |
| Claude Sonnet 5 | Anthropic | `eu.anthropic.claude-sonnet-5` | EU profile |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `eu.anthropic.claude-opus-4-8` | EU profile |
| Claude Opus 4.7 | Anthropic | `eu.anthropic.claude-opus-4-7` | EU profile |
| Claude Sonnet 4.6 | Anthropic | `eu.anthropic.claude-sonnet-4-6` | EU profile |
| Claude Opus 4.6 | Anthropic | `eu.anthropic.claude-opus-4-6-v1` | EU profile |
| Claude Haiku 4.5 | Anthropic | `eu.anthropic.claude-haiku-4-5-20251001-v1:0` | EU profile |
| Embed v4 | Cohere | `eu.cohere.embed-v4:0` | EU profile |
| DeepSeek V3.2 | DeepSeek | `deepseek.v3.2` | in-region |
| DeepSeek-V3.1 | DeepSeek | `deepseek.v3-v1:0` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Pixtral Large (25.02) | Mistral AI | `eu.mistral.pixtral-large-2502-v1:0` | EU profile |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| Kimi K2.5 | Moonshot AI | `moonshotai.kimi-k2.5` | in-region |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 235B A22B 2507 | Qwen | `qwen.qwen3-235b-a22b-2507-v1:0` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3 Coder 480B A35B Instruct | Qwen | `qwen.qwen3-coder-480b-a35b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5 | Z.AI | `zai.glm-5` | in-region |
| GLM 4.7 | Z.AI | `zai.glm-4.7` | in-region |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## ap-northeast-1

84 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2.5 Sonic | Amazon | `amazon.nova-2-5-sonic` | in-region |
| Nova 2 Sonic | Amazon | `amazon.nova-2-sonic-v1:0` | in-region |
| Nova 2 Lite | Amazon | `jp.amazon.nova-2-lite-v1:0` | JP profile |
| Rerank 1.0 | Amazon | `amazon.rerank-v1:0` | in-region |
| Titan Embeddings G1 - Text | Amazon | `amazon.titan-embed-text-v1` | in-region |
| Nova Lite | Amazon | `amazon.nova-lite-v1:0` | in-region |
| Nova Micro | Amazon | `apac.amazon.nova-micro-v1:0` | APAC profile |
| Nova Pro | Amazon | `apac.amazon.nova-pro-v1:0` | APAC profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `jp.anthropic.claude-haiku-5-5` | JP profile |
| Claude Sonnet 5.5 | Anthropic | `jp.anthropic.claude-sonnet-5-5` | JP profile |
| Claude Opus 5.5 | Anthropic | `jp.anthropic.claude-opus-5-5` | JP profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `global.anthropic.claude-opus-5` | global profile |
| Claude Sonnet 5 | Anthropic | `global.anthropic.claude-sonnet-5` | global profile |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `jp.anthropic.claude-opus-4-8` | JP profile |
| Claude Opus 4.7 | Anthropic | `jp.anthropic.claude-opus-4-7` | JP profile |
| Claude Sonnet 4.6 | Anthropic | `jp.anthropic.claude-sonnet-4-6` | JP profile |
| Claude Opus 4.6 | Anthropic | `global.anthropic.claude-opus-4-6-v1` | global profile |
| Claude Haiku 4.5 | Anthropic | `jp.anthropic.claude-haiku-4-5-20251001-v1:0` | JP profile |
| Embed v4 | Cohere | `cohere.embed-v4:0` | in-region |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| Rerank 3.5 | Cohere | `cohere.rerank-v3-5:0` | in-region |
| DeepSeek V3.2 | DeepSeek | `deepseek.v3.2` | in-region |
| DeepSeek-V3.1 | DeepSeek | `deepseek.v3-v1:0` | in-region |
| Gemma 3 12B IT | Google | `google.gemma-3-12b-it` | in-region |
| Gemma 3 27B PT | Google | `google.gemma-3-27b-it` | in-region |
| Gemma 3 4B IT | Google | `google.gemma-3-4b-it` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| MiniMax M2 | MiniMax | `minimax.minimax-m2` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Magistral Small 2509 | Mistral AI | `mistral.magistral-small-2509` | in-region |
| Ministral 14B 3.0 | Mistral AI | `mistral.ministral-3-14b-instruct` | in-region |
| Ministral 3 8B | Mistral AI | `mistral.ministral-3-8b-instruct` | in-region |
| Ministral 3B | Mistral AI | `mistral.ministral-3-3b-instruct` | in-region |
| Mistral Large 3 | Mistral AI | `mistral.mistral-large-3-675b-instruct` | in-region |
| Voxtral Mini 3B 2507 | Mistral AI | `mistral.voxtral-mini-3b-2507` | in-region |
| Voxtral Small 24B 2507 | Mistral AI | `mistral.voxtral-small-24b-2507` | in-region |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| Kimi K2.5 | Moonshot AI | `moonshotai.kimi-k2.5` | in-region |
| Kimi K2 Thinking | Moonshot AI | `moonshot.kimi-k2-thinking` | in-region |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| Nemotron Nano 3 30B | NVIDIA | `nvidia.nemotron-nano-3-30b` | in-region |
| NVIDIA Nemotron Nano 12B v2 VL BF16 | NVIDIA | `nvidia.nemotron-nano-12b-v2` | in-region |
| NVIDIA Nemotron Nano 9B v2 | NVIDIA | `nvidia.nemotron-nano-9b-v2` | in-region |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| GPT OSS Safeguard 120B | OpenAI | `openai.gpt-oss-safeguard-120b` | in-region |
| GPT OSS Safeguard 20B | OpenAI | `openai.gpt-oss-safeguard-20b` | in-region |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 Next 80B A3B | Qwen | `qwen.qwen3-next-80b-a3b` | in-region |
| Qwen3 VL 235B A22B | Qwen | `qwen.qwen3-vl-235b-a22b` | in-region |
| Qwen3 235B A22B 2507 | Qwen | `qwen.qwen3-235b-a22b-2507-v1:0` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3 Coder 480B A35B Instruct | Qwen | `qwen.qwen3-coder-480b-a35b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5 | Z.AI | `zai.glm-5` | in-region |
| GLM 4.7 | Z.AI | `zai.glm-4.7` | in-region |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## ap-northeast-2

44 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2 Lite | Amazon | `global.amazon.nova-2-lite-v1:0` | global profile |
| Nova Lite | Amazon | `apac.amazon.nova-lite-v1:0` | APAC profile |
| Nova Micro | Amazon | `apac.amazon.nova-micro-v1:0` | APAC profile |
| Nova Pro | Amazon | `apac.amazon.nova-pro-v1:0` | APAC profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `global.anthropic.claude-haiku-5-5` | global profile |
| Claude Sonnet 5.5 | Anthropic | `global.anthropic.claude-sonnet-5-5` | global profile |
| Claude Opus 5.5 | Anthropic | `anthropic.claude-opus-5-5` | in-region |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `anthropic.claude-opus-5` | in-region |
| Claude Sonnet 5 | Anthropic | `anthropic.claude-sonnet-5` | in-region |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `global.anthropic.claude-opus-4-8` | global profile |
| Claude Opus 4.7 | Anthropic | `global.anthropic.claude-opus-4-7` | global profile |
| Claude Sonnet 4.6 | Anthropic | `global.anthropic.claude-sonnet-4-6` | global profile |
| Claude Opus 4.6 | Anthropic | `global.anthropic.claude-opus-4-6-v1` | global profile |
| Claude Haiku 4.5 | Anthropic | `global.anthropic.claude-haiku-4-5-20251001-v1:0` | global profile |
| Embed v4 | Cohere | `global.cohere.embed-v4:0` | global profile |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| Marengo Embed 3.0 | TwelveLabs | `twelvelabs.marengo-embed-3-0-v1:0` | in-region |
| Marengo Embed v2.7 | TwelveLabs | `twelvelabs.marengo-embed-2-7-v1:0` | in-region |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## ap-northeast-3

38 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `jp.anthropic.claude-haiku-5-5` | JP profile |
| Claude Sonnet 5.5 | Anthropic | `jp.anthropic.claude-sonnet-5-5` | JP profile |
| Claude Opus 5.5 | Anthropic | `jp.anthropic.claude-opus-5-5` | JP profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `global.anthropic.claude-opus-5` | global profile |
| Claude Sonnet 5 | Anthropic | `global.anthropic.claude-sonnet-5` | global profile |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `jp.anthropic.claude-opus-4-8` | JP profile |
| Claude Opus 4.7 | Anthropic | `jp.anthropic.claude-opus-4-7` | JP profile |
| Claude Sonnet 4.6 | Anthropic | `jp.anthropic.claude-sonnet-4-6` | JP profile |
| Claude Opus 4.6 | Anthropic | `global.anthropic.claude-opus-4-6-v1` | global profile |
| Claude Haiku 4.5 | Anthropic | `jp.anthropic.claude-haiku-4-5-20251001-v1:0` | JP profile |
| Embed v4 | Cohere | `global.cohere.embed-v4:0` | global profile |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## ap-south-1

81 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2 Lite | Amazon | `global.amazon.nova-2-lite-v1:0` | global profile |
| Nova Lite | Amazon | `apac.amazon.nova-lite-v1:0` | APAC profile |
| Nova Micro | Amazon | `apac.amazon.nova-micro-v1:0` | APAC profile |
| Nova Pro | Amazon | `apac.amazon.nova-pro-v1:0` | APAC profile |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `in.anthropic.claude-sonnet-5-6` | IN profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `in.anthropic.claude-haiku-5-5` | IN profile |
| Claude Sonnet 5.5 | Anthropic | `global.anthropic.claude-sonnet-5-5` | global profile |
| Claude Opus 5.5 | Anthropic | `global.anthropic.claude-opus-5-5` | global profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `in.anthropic.claude-opus-5` | IN profile |
| Claude Sonnet 5 | Anthropic | `in.anthropic.claude-sonnet-5` | IN profile |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `global.anthropic.claude-opus-4-8` | global profile |
| Claude Opus 4.7 | Anthropic | `global.anthropic.claude-opus-4-7` | global profile |
| Claude Sonnet 4.6 | Anthropic | `global.anthropic.claude-sonnet-4-6` | global profile |
| Claude Opus 4.6 | Anthropic | `global.anthropic.claude-opus-4-6-v1` | global profile |
| Claude Haiku 4.5 | Anthropic | `in.anthropic.claude-haiku-4-5-20251001-v1:0` | IN profile |
| Embed v4 | Cohere | `global.cohere.embed-v4:0` | global profile |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| DeepSeek V3.2 | DeepSeek | `deepseek.v3.2` | in-region |
| DeepSeek-V3.1 | DeepSeek | `deepseek.v3-v1:0` | in-region |
| Gemma 3 12B IT | Google | `google.gemma-3-12b-it` | in-region |
| Gemma 3 27B PT | Google | `google.gemma-3-27b-it` | in-region |
| Gemma 3 4B IT | Google | `google.gemma-3-4b-it` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| MiniMax M2 | MiniMax | `minimax.minimax-m2` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Magistral Small 2509 | Mistral AI | `mistral.magistral-small-2509` | in-region |
| Ministral 14B 3.0 | Mistral AI | `mistral.ministral-3-14b-instruct` | in-region |
| Ministral 3 8B | Mistral AI | `mistral.ministral-3-8b-instruct` | in-region |
| Ministral 3B | Mistral AI | `mistral.ministral-3-3b-instruct` | in-region |
| Mistral Large 3 | Mistral AI | `mistral.mistral-large-3-675b-instruct` | in-region |
| Voxtral Mini 3B 2507 | Mistral AI | `mistral.voxtral-mini-3b-2507` | in-region |
| Voxtral Small 24B 2507 | Mistral AI | `mistral.voxtral-small-24b-2507` | in-region |
| Mistral Large (24.02) | Mistral AI | `mistral.mistral-large-2402-v1:0` | in-region |
| Kimi K3.1 | Moonshot AI | `in.moonshotai.kimi-k3.1` | IN profile |
| Kimi K3 | Moonshot AI | `in.moonshotai.kimi-k3` | IN profile |
| Kimi K2.5 | Moonshot AI | `moonshotai.kimi-k2.5` | in-region |
| Kimi K2 Thinking | Moonshot AI | `moonshot.kimi-k2-thinking` | in-region |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| Nemotron Nano 3 30B | NVIDIA | `nvidia.nemotron-nano-3-30b` | in-region |
| NVIDIA Nemotron Nano 12B v2 VL BF16 | NVIDIA | `nvidia.nemotron-nano-12b-v2` | in-region |
| NVIDIA Nemotron Nano 9B v2 | NVIDIA | `nvidia.nemotron-nano-9b-v2` | in-region |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `in.openai.gpt-5.6-luna` | IN profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `in.openai.gpt-5.6-terra` | IN profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| GPT OSS Safeguard 120B | OpenAI | `openai.gpt-oss-safeguard-120b` | in-region |
| GPT OSS Safeguard 20B | OpenAI | `openai.gpt-oss-safeguard-20b` | in-region |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 Next 80B A3B | Qwen | `qwen.qwen3-next-80b-a3b` | in-region |
| Qwen3 VL 235B A22B | Qwen | `qwen.qwen3-vl-235b-a22b` | in-region |
| Qwen3 235B A22B 2507 | Qwen | `qwen.qwen3-235b-a22b-2507-v1:0` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3 Coder 480B A35B Instruct | Qwen | `qwen.qwen3-coder-480b-a35b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5 | Z.AI | `zai.glm-5` | in-region |
| GLM 4.7 | Z.AI | `zai.glm-4.7` | in-region |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## ap-southeast-1

43 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2 Lite | Amazon | `global.amazon.nova-2-lite-v1:0` | global profile |
| Nova Lite | Amazon | `apac.amazon.nova-lite-v1:0` | APAC profile |
| Nova Micro | Amazon | `apac.amazon.nova-micro-v1:0` | APAC profile |
| Nova Pro | Amazon | `apac.amazon.nova-pro-v1:0` | APAC profile |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `global.anthropic.claude-haiku-5-5` | global profile |
| Claude Sonnet 5.5 | Anthropic | `global.anthropic.claude-sonnet-5-5` | global profile |
| Claude Opus 5.5 | Anthropic | `global.anthropic.claude-opus-5-5` | global profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `global.anthropic.claude-opus-5` | global profile |
| Claude Sonnet 5 | Anthropic | `anthropic.claude-sonnet-5` | in-region |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `global.anthropic.claude-opus-4-8` | global profile |
| Claude Opus 4.7 | Anthropic | `global.anthropic.claude-opus-4-7` | global profile |
| Claude Sonnet 4.6 | Anthropic | `global.anthropic.claude-sonnet-4-6` | global profile |
| Claude Opus 4.6 | Anthropic | `global.anthropic.claude-opus-4-6-v1` | global profile |
| Claude Haiku 4.5 | Anthropic | `global.anthropic.claude-haiku-4-5-20251001-v1:0` | global profile |
| Embed v4 | Cohere | `global.cohere.embed-v4:0` | global profile |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |

## ap-southeast-2

82 models.

| Model | Provider | ID to call | Route |
|---|---|---|---|
| Ergo 1.0 | Amazon | `global.amazon.ergo-1.0` | global profile |
| Nova 2 Lite | Amazon | `global.amazon.nova-2-lite-v1:0` | global profile |
| Nova Lite | Amazon | `amazon.nova-lite-v1:0` | in-region |
| Nova Micro | Amazon | `amazon.nova-micro-v1:0` | in-region |
| Nova Pro | Amazon | `amazon.nova-pro-v1:0` | in-region |
| Titan Text Embeddings V2 | Amazon | `amazon.titan-embed-text-v2:0` | in-region |
| Titan Multimodal Embeddings G1 | Amazon | `amazon.titan-embed-image-v1` | in-region |
| Claude Opus 5.6 | Anthropic | `global.anthropic.claude-opus-5-6` | global profile |
| Claude Sonnet 5.6 | Anthropic | `global.anthropic.claude-sonnet-5-6` | global profile |
| Claude Fable 5.2 | Anthropic | `global.anthropic.claude-fable-5-2` | global profile |
| Claude Haiku 5.5 | Anthropic | `au.anthropic.claude-haiku-5-5` | AU profile |
| Claude Sonnet 5.5 | Anthropic | `au.anthropic.claude-sonnet-5-5` | AU profile |
| Claude Opus 5.5 | Anthropic | `au.anthropic.claude-opus-5-5` | AU profile |
| Claude Fable 5.1 | Anthropic | `global.anthropic.claude-fable-5-1` | global profile |
| Claude Opus 5 | Anthropic | `au.anthropic.claude-opus-5` | AU profile |
| Claude Sonnet 5 | Anthropic | `au.anthropic.claude-sonnet-5` | AU profile |
| Claude Fable 5 | Anthropic | `global.anthropic.claude-fable-5` | global profile |
| Claude Opus 4.8 | Anthropic | `au.anthropic.claude-opus-4-8` | AU profile |
| Claude Opus 4.7 | Anthropic | `au.anthropic.claude-opus-4-7` | AU profile |
| Claude Sonnet 4.6 | Anthropic | `au.anthropic.claude-sonnet-4-6` | AU profile |
| Claude Opus 4.6 | Anthropic | `au.anthropic.claude-opus-4-6-v1` | AU profile |
| Claude Haiku 4.5 | Anthropic | `au.anthropic.claude-haiku-4-5-20251001-v1:0` | AU profile |
| Embed v4 | Cohere | `global.cohere.embed-v4:0` | global profile |
| Embed English | Cohere | `cohere.embed-english-v3` | in-region |
| Embed Multilingual | Cohere | `cohere.embed-multilingual-v3` | in-region |
| DeepSeek V3.2 | DeepSeek | `deepseek.v3.2` | in-region |
| DeepSeek-V3.1 | DeepSeek | `deepseek.v3-v1:0` | in-region |
| Gemma 3 12B IT | Google | `google.gemma-3-12b-it` | in-region |
| Gemma 3 27B PT | Google | `google.gemma-3-27b-it` | in-region |
| Gemma 3 4B IT | Google | `google.gemma-3-4b-it` | in-region |
| MiniMax M2.5 | MiniMax | `minimax.minimax-m2.5` | in-region |
| MiniMax M2.1 | MiniMax | `minimax.minimax-m2.1` | in-region |
| MiniMax M2 | MiniMax | `minimax.minimax-m2` | in-region |
| Devstral 2 123B | Mistral AI | `mistral.devstral-2-123b` | in-region |
| Magistral Small 2509 | Mistral AI | `mistral.magistral-small-2509` | in-region |
| Ministral 14B 3.0 | Mistral AI | `mistral.ministral-3-14b-instruct` | in-region |
| Ministral 3 8B | Mistral AI | `mistral.ministral-3-8b-instruct` | in-region |
| Ministral 3B | Mistral AI | `mistral.ministral-3-3b-instruct` | in-region |
| Mistral Large 3 | Mistral AI | `mistral.mistral-large-3-675b-instruct` | in-region |
| Voxtral Mini 3B 2507 | Mistral AI | `mistral.voxtral-mini-3b-2507` | in-region |
| Voxtral Small 24B 2507 | Mistral AI | `mistral.voxtral-small-24b-2507` | in-region |
| Mistral Large (24.02) | Mistral AI | `mistral.mistral-large-2402-v1:0` | in-region |
| Kimi K3.1 | Moonshot AI | `global.moonshotai.kimi-k3.1` | global profile |
| Kimi K3 | Moonshot AI | `global.moonshotai.kimi-k3` | global profile |
| Kimi K2.5 | Moonshot AI | `moonshotai.kimi-k2.5` | in-region |
| Kimi K2 Thinking | Moonshot AI | `moonshot.kimi-k2-thinking` | in-region |
| NVIDIA Nemotron 3 Super 120B A12B | NVIDIA | `nvidia.nemotron-super-3-120b` | in-region |
| Nemotron Nano 3 30B | NVIDIA | `nvidia.nemotron-nano-3-30b` | in-region |
| NVIDIA Nemotron Nano 12B v2 VL BF16 | NVIDIA | `nvidia.nemotron-nano-12b-v2` | in-region |
| NVIDIA Nemotron Nano 9B v2 | NVIDIA | `nvidia.nemotron-nano-9b-v2` | in-region |
| GPT-6.3 Astra | OpenAI | `global.openai.gpt-6.3-astra` | global profile |
| GPT-6.2 Astra | OpenAI | `global.openai.gpt-6.2-astra` | global profile |
| GPT-6.2 Sol | OpenAI | `global.openai.gpt-6.2-sol` | global profile |
| GPT-6.1 Terra | OpenAI | `global.openai.gpt-6.1-terra` | global profile |
| GPT-6.1 Sol | OpenAI | `global.openai.gpt-6.1-sol` | global profile |
| GPT-6 Luna | OpenAI | `global.openai.gpt-6-luna` | global profile |
| GPT-6 Sol | OpenAI | `global.openai.gpt-6-sol` | global profile |
| GPT-6 Astra | OpenAI | `global.openai.gpt-6-astra` | global profile |
| GPT-5.6 Luna | OpenAI | `global.openai.gpt-5.6-luna` | global profile |
| GPT-5.6 Sol | OpenAI | `global.openai.gpt-5.6-sol` | global profile |
| GPT-5.6 Terra | OpenAI | `global.openai.gpt-5.6-terra` | global profile |
| GPT 5.5 | OpenAI | `global.openai.gpt-5.5` | global profile |
| GPT 5.4 | OpenAI | `global.openai.gpt-5.4` | global profile |
| GPT OSS Safeguard 120B | OpenAI | `openai.gpt-oss-safeguard-120b` | in-region |
| GPT OSS Safeguard 20B | OpenAI | `openai.gpt-oss-safeguard-20b` | in-region |
| gpt-oss-120b | OpenAI | `openai.gpt-oss-120b-1:0` | in-region |
| gpt-oss-20b | OpenAI | `openai.gpt-oss-20b-1:0` | in-region |
| Qwen3 Coder Next | Qwen | `qwen.qwen3-coder-next` | in-region |
| Qwen3 Next 80B A3B | Qwen | `qwen.qwen3-next-80b-a3b` | in-region |
| Qwen3 VL 235B A22B | Qwen | `qwen.qwen3-vl-235b-a22b` | in-region |
| Qwen3 235B A22B 2507 | Qwen | `qwen.qwen3-235b-a22b-2507-v1:0` | in-region |
| Qwen3 32B (dense) | Qwen | `qwen.qwen3-32b-v1:0` | in-region |
| Qwen3 Coder 480B A35B Instruct | Qwen | `qwen.qwen3-coder-480b-a35b-v1:0` | in-region |
| Qwen3-Coder-30B-A3B-Instruct | Qwen | `qwen.qwen3-coder-30b-a3b-v1:0` | in-region |
| Pegasus v1.5 | TwelveLabs | `global.twelvelabs.pegasus-1-5-v1:0` | global profile |
| GLM 5.3 | Z.AI | `global.zai.glm-5.3` | global profile |
| GLM 5 | Z.AI | `zai.glm-5` | in-region |
| GLM 4.7 | Z.AI | `zai.glm-4.7` | in-region |
| GLM 4.7 Flash | Z.AI | `zai.glm-4.7-flash` | in-region |
| GLM 5.4 | Z.AI | `global.zai.glm-5.4` | global profile |
| Grok 4.7 | xAI | `global.xai.grok-4.7` | global profile |
| Grok 4.6 | xAI | `global.xai.grok-4.6` | global profile |
