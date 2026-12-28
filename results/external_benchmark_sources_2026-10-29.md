# External benchmark cross-check: Slopalytics and Artificial Analysis

Research date: **2026-10-29** (Asia/Shanghai). Retrieval date matters because both sites expose rolling model and provider data.

## Result

The two URLs are valid secondary sources for model intelligence, speed, cost, token usage and writing-style signals. They should **not** replace the repository's ARC Prize Verified, ARC community, OpenRouter catalog, or measured-run fields: the benchmark tasks, model variants, price definitions and evaluation protocols are different.

## What was verified

### Slopalytics

The [Slopalytics benchmark view](https://slopalytics.com/) currently identifies its benchmark data as coming from Artificial Analysis and exposes views for:

- cost per task versus intelligence;
- time per task versus intelligence;
- output tokens per task and total output tokens;
- cost per task and total cost.

The page currently covers nine model variants. The visible ranges include:

| Variant | Output tokens/task | Cost/task | Full index-run cost |
|---|---:|---:|---:|
| GPT-6.1 Sol | 6k–68k | $0.161–$1.27 | $238–$1.1k |
| GPT-6 Luna | 3k–75k | $0.005–$0.152 | $9–$136 |
| GPT-6 Astra | 9k–52k | $1.42–$6.24 | $1.7k–$5.7k |

These are ranges across the displayed effort/provider variants, not a single model price or an ARC cost per solved task.

The separate [Slopalytics Usage view](https://slopalytics.com/usage) labels its charts as usage data from [T3 Code](https://t3.codes/) and therefore is not evidence for benchmark quality.

### Artificial Analysis

The [Artificial Analysis LLM leaderboard](https://artificialanalysis.ai/leaderboards/models) currently reports the following rows. The exact variant labels are part of the data and must be retained:

| Artificial Analysis variant | Intelligence Index | Cost/task | Median output tok/s | First-chunk latency |
|---|---:|---:|---:|---:|
| GPT-6.1 Sol (max) | 55 | $1.27 | 79 | 278.01 s |
| DeepSeek V4.1 Flash 1017 (max) | 32 | $0.60 | 177 | 1.17 s |
| MiMo-V2.6-Flash | 27 | $0.13 | 56 | 3.15 s |
| GPT-6 Luna (max) | 28 | $0.15 | 122 | 81.59 s |
| GLM-5.3 (max) | 32 | $5.01 | 76 | 2.68 s |

`GLM-5.3 (max)` is not the same label as the repository's `GLM-5.3-Flash`; `DeepSeek V4.1 Flash 1017 (max)` is also more specific than the repository's general `DeepSeek V4.1 Flash` key. These rows are therefore useful for review, but are not silently copied into `config/recommended_models.json`.

The [Artificial Analysis methodology](https://artificialanalysis.ai/methodology) defines cost per task as a weighted average over Artificial Analysis Intelligence Index tasks, using input, cached-input and output token prices and the workload's token consumption. It also states that performance is intended to represent end-to-end customer experience across providers. This is not the same quantity as ARC cost/task or a direct OpenRouter catalog quote.

The [AA-PersonalityBench Slop Index](https://artificialanalysis.ai/evaluations/aa-personalitybench/indexes/slop) is a separate writing-style signal: it measures filler and generic language, percentile-ranks the result, and currently reports 41 evaluated models. The page says GPT-6 Sol (Max) ranks lowest on slop and Llama 4 Maverick highest in that evaluated set. This is a style signal, not a correctness or reasoning score.

## How to use these sources in this repository

1. Keep ARC-AGI-2 official/community scores in their existing fields and preserve their verification labels.
2. Treat Artificial Analysis Intelligence Index, speed, latency and cost/task as external secondary signals with the exact variant and retrieval date recorded.
3. Treat Slop Index as a separate writing-quality/style field; do not fold it into `Σ ARC median`.
4. Re-check rolling pages before making a production routing decision. A changed model variant, provider route or benchmark version can change the displayed value without changing the repository's historical snapshot.

## Sources

- [Slopalytics benchmark view](https://slopalytics.com/)
- [Slopalytics usage view](https://slopalytics.com/usage)
- [Artificial Analysis LLM leaderboard](https://artificialanalysis.ai/leaderboards/models)
- [Artificial Analysis methodology](https://artificialanalysis.ai/methodology)
- [Artificial Analysis Slop Index](https://artificialanalysis.ai/evaluations/aa-personalitybench/indexes/slop)
