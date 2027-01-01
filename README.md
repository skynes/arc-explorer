# ARC-explorer

[Five external benchmarks (RU)](results/five_benchmarks_2026-12-29.ru.md) · [CSV](results/external_routes_2026-12-29.csv)

[Six benchmarks: hidden rules, tools and memory (RU)](results/p0_benchmarks_2026-12-29.ru.md)

[Seven benchmarks: coding, UI, search and user sessions (RU)](results/p1_benchmarks_2026-12-29.ru.md) · [Research references (RU)](references/README.md)

[Four agent environments (RU)](results/agent_environments_2026-12-29.ru.md) · [On-device AI: recommendations and comparison (RU)](references/local-ai/README.md)

## Routing and ARC results · 2026-12-29

Use DeepSeek V4.1 Flash 1214 High by default. [Sol / Astra / Opus](results/model_comparison_2026-12-29.md) · [JSON](config/recommended_models.json)

DeepSeek research (RU): [ARC costs](results/deepseek_flash_2026-12-29.ru.md) · [Public Eval](results/deepseek_public_2026-12-29.ru.md) · [providers and user reports](results/deepseek_providers_2026-12-29.ru.md)

### 1. [Static reasoning · ARC-AGI-2](results/arc_reasoning_2026-12-29.csv)

| Route | Model | Effort | ARC-AGI-2 | USD/task |
|---|---|---|---:|---:|
| `economy` | DeepSeek V4 Flash 0731 | Max | 61.39% | $0.042 |
| `default-efficient` | DeepSeek V4.1 Flash 1214 | Low | 73.19% | $0.061 |
| `default` | DeepSeek V4.1 Flash 1214 | High | 78.89% | $0.075 |
| `thinking-efficient` | GPT-6.1 Sol | High | 91.67% | $0.135 |
| `thinking` | GPT-6.1 Sol | Max | 94.17% | $0.254 |
| `frontier` | GPT-6.2 Astra | XHigh | 95.83% | $0.500 |

### 2. [Interactive agents · ARC-AGI-3](results/arc_agents_2026-12-29.csv)

| Route | Model | Effort | Standard | USD/run | Adapter | USD/run |
|---|---|---|---:|---:|---:|---:|
| `agent-efficient` | GPT-6.1 Sol | High | 26.72% | $9758 | 94.99% | $5404 |
| `agent` | GPT-6.1 Sol | Max | 52.73% | $7632 | 96.18% | $3817 |
| `agent-advanced` | Claude Opus 5.6 | Low | 76.64% | $15109 | 99.13% | $8684 |
| `agent-frontier` | Claude Opus 5.6 | XHigh | 86.56% | $12008 | 100.00% | $7613 |

Agent routes are provisional. Standard is the baseline; Adapter needs compatible state management. Lower effort did not reduce run costs here. `last.json` only holds static default and thinking IDs.

[ConceptARC-100 · BALROG · Terminal-Bench 4.1](results/related_benchmarks_2026-12-29.ru.md) · [ARC Prize 2026](results/arc_year_2026-12-29.ru.md)

Sol Max stays `thinking` pending a workload check of Opus 5.6 Low, which was cheaper and more accurate on ARC-AGI-2.

## Historical comparisons

![ARC-AGI-2 leaderboard chart](results/chart_06_10_26.png)

### External benchmarks - 2026-12-14

The previous external comparison was [GPT-6.3 Astra vs DeepSeek V4.1 Flash 1214](results/model_comparison_2026-12-14.md). The December snapshot is not an ARC replacement: it combines OpenAI/Artificial Analysis signals for Astra with DeepSeek's 1214 model-card results and keeps the historical ARC rows below versioned.

| Model | Release | Current standard price | Fresh headline signals |
|---|---|---:|---|
| GPT-6.3 Astra | 2026-12-11 | $8/M input; $40/M output | AA Intelligence Index 64 (max); Terminal-Bench 4.1 67.3%; Vals Code Migration 89.6% |
| DeepSeek V4.1 Flash 1214 | 2026-12-14 | $0.10/M input; $0.40/M output | Terminal-Bench 4.1 61.1; OSWorld V2.1 offline 83.3; SWE-sweep 13.1 |

For 20k input / 4k output at listed OpenRouter rates and without cache, the token-only estimate is approximately **$0.32 for Astra** versus **$0.0036 for Flash 1214**. The benchmark protocols and task costs are not directly interchangeable.

| Recommendation | Verification | Model | ARC official / Verified | ARC community average | ARC cost/task | OpenRouter catalog price | Research date | Σ ARC median (%) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Highest ARC quality, not cheap — thinking escalation | ✅ | GPT-6.1 Sol | 94.2% | 66.9% (n=1) | ~$0.254 | ~$2/M input; $10/M output | 2026-10-16 | 80.6% |
| Default — cheapest effective model | ✅ | DeepSeek V4.1 Flash | 72.9% | 69.0% (n=1) | — | ~$0.0357/M input; $0.1428/M output† | 2026-10-16 | 71.0% |
| ARC community candidate | 🟨* | MiMo-V2.6-Flash | — | 66.6% (n=1) | ~$0.003–$0.011 est.* | ~$0.10/M input; $0.28/M output | 2026-10-16 | 66.6% |
| ARC value / long-input alternative | ✅ | DeepSeek V4 Flash 0731 | 61.4% | 68.5% (n=1) | ~$0.042 | ~$0.0044/M input; $1.152/M output | 2026-10-16 | 65.0% |
| General-agent compatibility fallback | ✅ | GPT-6 Luna | 59.3% | 61.3% (n=1) | ~$0.062 | ~$0.10/M input; $0.50/M output | 2026-10-16 | 60.3% |

`✅` ARC Prize Verified official result · `🟨*` no ARC Prize Verified result in this table. `ARC official / Verified` and `ARC community average` are intentionally separate. Community averages use independent/community observations only; `(n=1)` means the current source set contains one comparable observation, so it is not evidence of repeatability ([source](https://www.trustthebench.com/benchmarks/arc-agi-2)).

`*` MiMo has no reported ARC cost/task in the unofficial result. The displayed range is an OpenRouter one-request estimate from `$0.10/M` input and `$0.28/M` output: 20k/4k tokens ≈ `$0.0031`, 20k/10k ≈ `$0.0048`, and 100k/4k ≈ `$0.0111` per task ([OpenRouter pricing](https://openrouter.ai/xiaomi/mimo-v2.6-flash-20260921)). It is not an official ARC Prize cost and excludes retries, tools, ensembles, and provider overhead.

`Σ ARC median` is the median of the official and community scores when both exist; with two values this is the same midpoint as their arithmetic mean. If only one exists, it uses the available score. It is an ARC quality indicator, not a cost-quality score; prices remain separate so recommendations can distinguish quality from operating cost. ARC cost/task is excluded when unavailable or not comparable. V4.1's `†` price is a current OpenRouter listing/discount and may change.

External cross-check: [Slopalytics](https://slopalytics.com/) and [Artificial Analysis](https://artificialanalysis.ai/) provide secondary intelligence, speed, token, cost/task and writing-style signals. They use different tasks, variants and price definitions, so they do not overwrite the repository's ARC official/community fields. See the [2026-12-14 model snapshot](results/model_comparison_2026-12-14.md) and the [2026-10-29 source cross-check](results/external_benchmark_sources_2026-10-29.md).

Machine-readable routing configuration: [GitHub last.json](https://github.com/skynes/arc-explorer/blob/main/last.json) · [raw last.json](https://raw.githubusercontent.com/skynes/arc-explorer/main/last.json)

---

Reproducible research toolkit for comparing ARC-AGI-2 results, community submissions, OpenRouter economics, provider routing, open-weight models, and alternative inference platforms.

Primary documentation language: **English**. Translations:

- [Русский](README.ru.md)
- [简体中文](README.zh-CN.md)

## What this project tracks

1. **ARC Prize Verified** — official ARC-AGI-2 semi-private results.
2. **Community results** — kept separate because they are self-reported and not directly comparable with Verified.
3. **Kaggle** — competition submissions, not automatically equivalent to a single API-model evaluation.
4. **OpenRouter** — model catalog, provider routing, prices, latency, throughput, and availability.
5. **Direct providers** — DeepInfra, Together, Baseten, Novita, Fireworks, Chutes, SiliconFlow, Groq, Cerebras, and others.
6. **Open-weight hosting** — Hugging Face, GPU rental, self-hosting, and Cocoon.

## Quick start

Requires Python 3.11+.

```powershell
cd arc-explorer
python -m pip install -r requirements.txt

python scripts/fetch_arc.py
python scripts/fetch_community.py
python scripts/fetch_kaggle.py
python scripts/fetch_openrouter.py --all
python scripts/compare_arc.py
python scripts/compare_openrouter_costs.py
python -m pytest -q
```

For a real ARC run through OpenRouter:

```powershell
$env:OPENROUTER_API_KEY = "..."
python scripts/run_openrouter_arc.py `
  --dataset path\to\arc-agi-2\public_eval `
  --model deepseek/deepseek-v4-flash-0731 `
  --model openai/gpt-6-luna `
  --model z-ai/glm-5.3-flash `
  --delay 1
```

Each run can record score, token usage, reported cost, provider, retries, errors, total latency, and output tokens/sec. Streaming TTFT is the next planned runner extension.

## Current research conclusion

- **GPT-6.1 Sol** is the highest-quality option in this table and remains the `thinking` escalation model, but it is expensive.
- Use DeepSeek V4.1 Flash 1214 High by default. `default-efficient` → 1214 Low.
- **GPT-6 Luna** is retained as a general-agent compatibility fallback when predictable behavior, tool workflows, or output-heavy economics matter more than the current ARC/value ranking.
- **GPT-6.3 Astra** was the frontier candidate in the 2026-12-14 external snapshot; the historical ARC table still records the older GPT-6 Astra row separately.
- `economy` → 0731 Max minimizes ARC cost per solve among these routes, not necessarily API spend.
- **MiMo-V2.6-Flash** remains an unverified community candidate; its low estimated cost is attractive but its evidence is only one independent observation.
- **Space Bunny Alpha** is an experimental free-preview candidate from an anonymous provider and is not a production recommendation.
- **GLM-5.3-Flash** is the quality-oriented open-weight candidate.
- **Independent ARC screen:** **GLM 5.3 Flash** is the strongest paid candidate that is strictly no more expensive than Luna; **QwQ 32B** and **Nemotron free** endpoints are experimental backup candidates.
- **GPT-6.1 Sol** is the hard-task escalation model.
- **GPT-OSS-120B** is the main hosted open-weight benchmark candidate.
- **Qwen3.8-27B** is the most practical self-host pilot candidate.

DeepSeek research (RU): [ARC costs](results/deepseek_flash_2026-12-29.ru.md) · [Public Eval](results/deepseek_public_2026-12-29.ru.md) · [providers and user reports](results/deepseek_providers_2026-12-29.ru.md)

## Model selection methodology

`default` and `thinking` are role-based routes, not a claim that one model wins every workload.

- **Default = cheapest effective model.** For this snapshot, the effectiveness floor is `Σ ARC median ≥ 65%` plus at least official or independent evidence; community-only/free-preview rows do not qualify for the production default. Compute `Σ ARC median` as the median of official and community scores when both exist, or the available score otherwise. Among qualifying models, choose the lowest estimated cost for the standard `20k input / 4k output` profile. Re-check tool calling, structured output, latency, provider reliability, and current price before production use.
- Sort each protocol by score, then lower cost. Never average ARC-2, Standard and Adapter.
- Compare actual provider prices before using an economy route.

## Research snapshots

- [Fresh model comparison - 2026-12-14](results/model_comparison_2026-12-14.md)

- [Full research snapshot — English primary](results/research_snapshot_all_2026-10-06.en.md)
- [Русский full snapshot](results/research_snapshot_all_2026-10-06.md)
- [中文 full summary](results/research_snapshot_all_2026-10-06.zh-CN.md)
- [ARC-AGI-2 official and community results](results/arc_agi2_results_2026-10-06.md)
- [Independent ARC candidates vs GPT-6 Luna](results/community_arc_candidates_vs_gpt6_luna_2026-10-08.md)
- [ARC official versus community averages — 2026-10-16](results/arc_agi2_dual_status_2026-10-16.md)
- [External benchmark source cross-check — 2026-10-29](results/external_benchmark_sources_2026-10-29.md)
- [Search and comparison methodology](results/search_methodology_2026-10-08.md)
- [OpenRouter catalog snapshot](results/openrouter_snapshot_2026-10-06.md)
- [OpenRouter cost test](results/openrouter_cost_test_2026-10-06.md)
- [Decision snapshot](results/decision_snapshot_2026-10-06.md)
- [Open weights, Hugging Face, GPU rental, and Cocoon](results/hosting_alternatives_open_weights_2026-10-06.md)
- [Direct open-weight API providers](results/direct_open_weight_api_providers_2026-10-06.md)
- [DeepSeek: DeepInfra vs OpenRouter economics](results/deepseek_deepinfra_vs_openrouter_economics_2026-10-06.md)
- [OpenRouter providers: GPT-6 Luna vs DeepSeek](results/openrouter_provider_comparison_gpt6_luna_deepseek_2026-10-06.md)
- [Default model decision rationale — English](results/default_model_decision_2026-10-06.en.md)
- [Historical routing decision — 2026-10-16](results/default_model_decision_2026-10-16.md)

## Repository layout

```text
config/      Model aliases and comparison configuration
data/        Snapshots and ignored live/raw data
results/     Dated research reports
scripts/     Fetchers, comparisons, cost tests, and ARC runner
tests/       Unit tests for parsers and cost calculations
```

Live downloads and generated processed data are ignored by Git; dated snapshots and Markdown reports are tracked.

## Reproducibility and language policy

- Every research update receives a date-stamped Markdown snapshot.
- English is the primary project language for new documentation.
- Russian and Simplified Chinese translations are maintained for public-facing summaries and research indexes.
- Source data must remain separated by verification status: official, community, Kaggle, provider catalog, and measured run.
- Prices and provider performance are time-sensitive; every result must include retrieval date and source URL.

## Sources

- [ARC Prize leaderboard](https://arcprize.org/leaderboard)
- [ARC Prize community leaderboard](https://arcprize.org/leaderboard/community)
- [OpenRouter Models API](https://openrouter.ai/docs/api/api-reference/models/get-models)
- [OpenRouter provider routing](https://openrouter.ai/docs/guides/routing/provider-selection)
- [Slopalytics](https://slopalytics.com/)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Hugging Face Inference Providers](https://huggingface.co/docs/inference-providers/pricing)

## License

This project is released under the [MIT License](LICENSE).

## Contributions

Corrections, source updates, provider measurements, new model comparisons, and improvement proposals are welcome. Please include the retrieval date, source URL, model/provider IDs, and enough context to reproduce the result.
