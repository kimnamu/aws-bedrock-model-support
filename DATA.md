# Data files and what you can rely on

The JSON under [`docs/data/`](docs/data/) is meant to be read by other tools: scripts, agents, model routers, catalogs. This page says what each field means and what will stay stable.

Base URL: `https://kimnamu.github.io/aws-bedrock-model-support/data/`. The same files are in this repo at `docs/data/`, so you can pin a commit with `https://raw.githubusercontent.com/kimnamu/aws-bedrock-model-support/<sha>/docs/data/catalog.json`.

## Stability

- File URLs and the fields listed here keep their names and meanings.
- New fields can show up at any time. Ignore fields you don't know.
- A field is removed or changes meaning only after an issue labelled `data-contract` has been open for at least 30 days. Watch the repo (Custom → Issues) to hear about it.
- Values come from AWS and change when AWS changes them. A model or region can disappear in any hourly run; that's data, not a contract change.

## catalog.json

Rebuilt every hour from `ListFoundationModels` and `ListInferenceProfiles` (system-defined profiles) in each tracked region; committed only when something changed.

| Field | Meaning |
|---|---|
| `generated_at` | UTC time of the run, `YYYY-MM-DDTHH:MM:SSZ` |
| `regions` | regions that answered (or are carried forward, see `stale`); the order is stable |
| `skipped_regions` | region → HTTP status for regions that did not answer, mostly opt-in regions returning 403 |
| `stale` | region → time it stopped answering; its last good data is kept for up to 6 hours, then it moves to `skipped_regions` |
| `models` | base model ID → model object |
| `profiles` | inference profile ID → profile object |

### Model object

Keys of `models` are base model IDs such as `anthropic.claude-opus-5-5`.

| Field | Meaning |
|---|---|
| `name`, `provider`, `family` | from the API (`family` is often null) |
| `status` | `ACTIVE` or `LEGACY` from `modelLifecycle`; null for models seen only inside profiles |
| `released`, `legacy`, `extended`, `eol` | lifecycle times from the API: start of life, legacy, public extended access, end of life |
| `regions` | region → inference types there, e.g. `["ON_DEMAND"]` or `["INFERENCE_PROFILE"]`. `ON_DEMAND` means the bare model ID can be called in that region |
| `profiles` | inference profile IDs that include this model (absent when there are none) |
| `profile_only` | true when the model appears only inside inference profiles and `ListFoundationModels` lists it nowhere (absent otherwise) |
| `input`, `output` | modalities, e.g. `TEXT`, `IMAGE`, `SPEECH` |
| `converse` | the Converse API is supported |
| `streaming` | response streaming is supported |
| `openai_chat`, `openai_responses` | the OpenAI-compatible Chat Completions or Responses API is supported |
| `max_tokens`, `default_max_tokens` | Converse output token maximum and default |
| `system_role` | Converse accepts a system prompt |
| `images`, `documents`, `videos` | accepted Converse attachment formats |
| `reasoning_field`, `reasoning_levels` | where the reasoning effort goes in `additionalModelRequestFields` (e.g. `output_config.effort`) and its allowed values |
| `no_sampling` | the API marks sampling parameters (temperature, top_p) as hidden for this model |
| `prompt_caching`, `count_tokens`, `batch`, `guardrails` | feature flags from the API |
| `customization` | e.g. `FINE_TUNING` |

### Profile object

| Field | Meaning |
|---|---|
| `name` | from the API |
| `scope` | `global` or a geography: `us`, `eu`, `apac`, `jp`, `au`, `in`, `ca` |
| `models` | base model IDs in the profile |
| `from` | regions where this profile ID can be called |
| `to` | regions it can route requests to |
| `to_by_from` | calling region → destination regions, when they differ by caller (absent otherwise) |

### Which ID to call

From region `r`: use the bare model ID if `"ON_DEMAND"` is in `models[id].regions[r]`. Otherwise use a profile from `models[id].profiles` whose `from` contains `r`, preferring a geography profile over `global` if you want requests to stay in that geography. [REGIONS.md](REGIONS.md), the site and the [Claude Code skill](skills/bedrock-model-id/SKILL.md) all use this rule.

```sh
curl -s https://kimnamu.github.io/aws-bedrock-model-support/data/catalog.json | jq -r --arg m anthropic.claude-opus-5-5 --arg r ap-northeast-2 '
  .profiles as $p | .models[$m] |
  if ((.regions[$r] // []) | index("ON_DEMAND")) then $m
  else [(.profiles // [])[] | select(($p[.].from | index($r)) != null)] | sort_by($p[.].scope == "global") | .[0] end'
```

## Other files

| File | What it holds | Refreshed |
|---|---|---|
| `probes.json` | `measured_at`, `region` (us-east-1), `probes` (parameter names), and per model `via` (ID called), `baseline` (empty when a plain request worked, else the error) and `results`: parameter → `[accepted, error message]`. Accepted only means no error | daily |
| `history.json` | `events`: `t`, `model`, `provider`, `added` and `removed` regions, since `baseline` (2026-01-26). Replayed from `catalog.json` commits since 2026-12-20 (17 regions), from `availability.json` before that (14 regions) | on change |
| `lifecycle.json` | the Legacy/EOL table from the AWS docs: model → list of `legacy`, `extended`, `eol`, `regions` | daily, on change |
| `latency.json` | model → calling region → `path` (`in`, `geo`, `global`), `via` (ID called) and `s`: samples `[unix time, TTFT ms, total ms, output tokens/s]`, or `[unix time, null, null, null, error]`. Kept `keep_days` days. Single ConverseStream requests from a Lambda in each region, not an SLA | every 3 hours per model |
| `availability.json` | deprecated: raw hourly `ListFoundationModels` listing from an older collector, 14 regions. Use `catalog.json`; nothing in this repo reads it any more. Removal is announced in a `data-contract` issue | no longer updated after 2026-12-20 |

Found a wrong value or need a field? Open an issue.
