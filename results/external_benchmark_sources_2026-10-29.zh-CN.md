# 外部 benchmark 来源核查：Slopalytics 与 Artificial Analysis

研究日期：**2026-10-29**（Asia/Shanghai）。日期很重要，因为两个网站都展示滚动更新的模型和 provider 数据。

## 结论

两个 URL 都可以作为 intelligence、速度、成本、token 使用量和文本风格的二级来源。但它们**不能替代**本仓库中的 ARC Prize Verified、ARC community、OpenRouter 目录或实测字段：任务、模型变体、价格定义和评测协议并不相同。

## 已核查内容

### Slopalytics

[Slopalytics benchmark 页面](https://slopalytics.com/) 当前标明 benchmark 数据来自 Artificial Analysis，并提供：

- cost per task 与 intelligence；
- time per task 与 intelligence；
- output tokens per task 与 total output tokens；
- cost per task 与 total cost。

当前页面覆盖九个模型变体。可见范围包括：

| 变体 | Output tokens/task | Cost/task | 完整 index-run 成本 |
|---|---:|---:|---:|
| GPT-6.1 Sol | 6k–68k | $0.161–$1.27 | $238–$1.1k |
| GPT-6 Luna | 3k–75k | $0.005–$0.152 | $9–$136 |
| GPT-6 Astra | 9k–52k | $1.42–$6.24 | $1.7k–$5.7k |

这些是所展示 effort/provider 变体的范围，不是单一模型价格，也不是每个 ARC solved task 的成本。

单独的 [Slopalytics Usage 页面](https://slopalytics.com/usage) 将图表标记为来自 [T3 Code](https://t3.codes/) 的 usage data，因此不能作为 benchmark quality 证据。

### Artificial Analysis

[Artificial Analysis LLM leaderboard](https://artificialanalysis.ai/leaderboards/models) 当前显示以下行。精确模型变体是数据的一部分，应当保留：

| Artificial Analysis 变体 | Intelligence Index | Cost/task | Median output tok/s | 首 chunk latency |
|---|---:|---:|---:|---:|
| GPT-6.1 Sol (max) | 55 | $1.27 | 79 | 278.01 s |
| DeepSeek V4.1 Flash 1017 (max) | 32 | $0.60 | 177 | 1.17 s |
| MiMo-V2.6-Flash | 27 | $0.13 | 56 | 3.15 s |
| GPT-6 Luna (max) | 28 | $0.15 | 122 | 81.59 s |
| GLM-5.3 (max) | 32 | $5.01 | 76 | 2.68 s |

`GLM-5.3 (max)` 不等于仓库中的 `GLM-5.3-Flash`；`DeepSeek V4.1 Flash 1017 (max)` 也比仓库的一般 `DeepSeek V4.1 Flash` key 更具体。因此这些行可用于复核，但不会自动复制进 `config/recommended_models.json`。

[Artificial Analysis 方法页](https://artificialanalysis.ai/methodology) 将 cost per task 定义为 Artificial Analysis Intelligence Index 任务的加权平均，并计入 input、cached-input、output token price 和 workload 的 token 消耗。该页面还说明 performance 面向 provider 上客户实际体验的端到端表现。这与 ARC cost/task 或 OpenRouter 目录价格不是同一指标。

[AA-PersonalityBench Slop Index](https://artificialanalysis.ai/evaluations/aa-personalitybench/indexes/slop) 是独立的文本风格信号：测量 filler 和 generic language，将结果 percentile 化，目前报告 41 个已评测模型。该页面称 GPT-6 Sol (Max) 在此集合中 slop 最低，Llama 4 Maverick 最高。这是风格信号，不是正确率或 reasoning score。

## 在本仓库中的使用方式

1. ARC-AGI-2 official/community 分数继续保留在原字段，并保留验证状态。
2. Artificial Analysis 的 Intelligence Index、speed、latency 和 cost/task 作为外部二级信号，记录精确变体和获取日期。
3. Slop Index 作为独立的文本质量/风格字段，不纳入 `Σ ARC median`。
4. 在 production routing 前重新检查滚动页面。模型变体、provider route 或 benchmark 版本变化都可能改变显示值，而不改变仓库中的历史 snapshot。

## 来源

- [Slopalytics benchmark 页面](https://slopalytics.com/)
- [Slopalytics Usage](https://slopalytics.com/usage)
- [Artificial Analysis LLM leaderboard](https://artificialanalysis.ai/leaderboards/models)
- [Artificial Analysis 方法页](https://artificialanalysis.ai/methodology)
- [Artificial Analysis Slop Index](https://artificialanalysis.ai/evaluations/aa-personalitybench/indexes/slop)
