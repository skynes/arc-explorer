# ARC-explorer

[五项外部基准（俄文）](results/five_benchmarks_2026-12-29.ru.md) · [CSV](results/external_routes_2026-12-29.csv)

[六项基准：隐藏规则、工具和记忆（俄文）](results/p0_benchmarks_2026-12-29.ru.md)

[七项基准：代码、界面、搜索和用户会话（俄文）](results/p1_benchmarks_2026-12-29.ru.md) · [研究资料索引（俄文）](references/README.md)

[四个智能体环境（俄文）](results/agent_environments_2026-12-29.ru.md) · [设备端 AI：建议与对比（俄文）](references/local-ai/README.md)

## 路由与 ARC 结果 · 2026-12-29

默认使用 DeepSeek V4.1 Flash 1214 High。 [Sol / Astra / Opus](results/model_comparison_2026-12-29.md) · [JSON](config/recommended_models.json)

DeepSeek 研究（俄文）: [ARC 成本](results/deepseek_flash_2026-12-29.ru.md) · [Public Eval](results/deepseek_public_2026-12-29.ru.md) · [供应商与用户反馈](results/deepseek_providers_2026-12-29.ru.md)

### 1. [静态推理 · ARC-AGI-2](results/arc_reasoning_2026-12-29.csv)

| 路由 | 模型 | 推理档位 | ARC-AGI-2 | USD/任务 |
|---|---|---|---:|---:|
| `economy` | DeepSeek V4 Flash 0731 | Max | 61.39% | $0.042 |
| `default-efficient` | DeepSeek V4.1 Flash 1214 | Low | 73.19% | $0.061 |
| `default` | DeepSeek V4.1 Flash 1214 | High | 78.89% | $0.075 |
| `thinking-efficient` | GPT-6.1 Sol | High | 91.67% | $0.135 |
| `thinking` | GPT-6.1 Sol | Max | 94.17% | $0.254 |
| `frontier` | GPT-6.2 Astra | XHigh | 95.83% | $0.500 |

### 2. [交互式智能体 · ARC-AGI-3](results/arc_agents_2026-12-29.csv)

| 路由 | 模型 | 推理档位 | Standard | USD/run | Adapter | USD/run |
|---|---|---|---:|---:|---:|---:|
| `agent-efficient` | GPT-6.1 Sol | High | 26.72% | $9758 | 94.99% | $5404 |
| `agent` | GPT-6.1 Sol | Max | 52.73% | $7632 | 96.18% | $3817 |
| `agent-advanced` | Claude Opus 5.6 | Low | 76.64% | $15109 | 99.13% | $8684 |
| `agent-frontier` | Claude Opus 5.6 | XHigh | 86.56% | $12008 | 100.00% | $7613 |

智能体路由为暂定建议。以 Standard 为基准，Adapter 需要兼容的状态管理。较低推理档位并未降低本次运行成本。`last.json` 仅保留静态 default 和 thinking 的 ID。

[ConceptARC-100 · BALROG · Terminal-Bench 4.1](results/related_benchmarks_2026-12-29.ru.md) · [ARC Prize 2026](results/arc_year_2026-12-29.ru.md)

`thinking` 暂时保留 Sol Max。Opus 5.6 Low 在 ARC-AGI-2 上更便宜且得分更高，切换前需验证实际工作负载。

## 历史比较

![ARC-AGI-2 排行榜图表](results/chart_06_10_26.png)

| 推荐 | 验证状态 | 模型 | ARC official / Verified | ARC community 平均值 | ARC 单任务成本 | OpenRouter 目录价格 | 研究日期 | Σ ARC median (%) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| ARC 质量最高但价格高 — thinking 升级 | ✅ | GPT-6.1 Sol | 94.2% | 66.9% (n=1) | ~$0.254 | ~$2/M input；$10/M output | 2026-10-16 | 80.6% |
| Default — 最便宜的有效模型 | ✅ | DeepSeek V4.1 Flash | 72.9% | 69.0% (n=1) | — | ~$0.0357/M input；$0.1428/M output† | 2026-10-16 | 71.0% |
| ARC community candidate | 🟨* | MiMo-V2.6-Flash | — | 66.6% (n=1) | ~$0.003–$0.011 估算* | ~$0.10/M input；$0.28/M output | 2026-10-16 | 66.6% |
| ARC 性价比 / 长 input 替代方案 | ✅ | DeepSeek V4 Flash 0731 | 61.4% | 68.5% (n=1) | ~$0.042 | ~$0.0044/M input；$1.152/M output | 2026-10-16 | 65.0% |
| 通用 agent 兼容性 fallback | ✅ | GPT-6 Luna | 59.3% | 61.3% (n=1) | ~$0.062 | ~$0.10/M input；$0.50/M output | 2026-10-16 | 60.3% |

`✅` ARC Prize Verified 官方结果 · `🟨*` 本表没有 ARC Prize Verified 结果。`ARC official / Verified` 与 `ARC community 平均值` 有意分开。平均值只使用 independent/community 观察结果；`(n=1)` 表示当前只有一个可比观察值，不代表可重复性（[来源](https://www.trustthebench.com/benchmarks/arc-agi-2)）。

`*` 非官方结果没有提供 MiMo 的 ARC 单任务成本。上面的区间是基于 OpenRouter `$0.10/M` input 和 `$0.28/M` output、按每个任务一次请求估算的：20k/4k token 约 `$0.0031`，20k/10k 约 `$0.0048`，100k/4k 约 `$0.0111`（[OpenRouter 价格](https://openrouter.ai/xiaomi/mimo-v2.6-flash-20260921)）。这不是 ARC Prize 官方成本，未计入 retries、tools、ensemble 和 provider overhead。

`Σ ARC median` 是 official 和 community 分数同时存在时的中位数；只有两个值时，中位数与二者的算术平均值相同。只有一项时使用现有分数。它是 ARC 质量指标，不是性价比指标；价格单独列出，以区分质量与运行成本。ARC 单任务成本缺失或不可比时不纳入。V4.1 的 `†` 价格是 OpenRouter 当前折扣/目录价格，可能变化。

外部复核：[Slopalytics](https://slopalytics.com/) 和 [Artificial Analysis](https://artificialanalysis.ai/) 提供 intelligence、速度、token、cost/task 和文本风格的二级信号。它们的任务、模型变体和价格定义不同，因此不会覆盖 ARC official/community 字段。详见[按日期记录的来源核查](results/external_benchmark_sources_2026-10-29.zh-CN.md)。

机器可读的路由配置：[GitHub last.json](https://github.com/skynes/arc-explorer/blob/main/last.json) · [raw last.json](https://raw.githubusercontent.com/skynes/arc-explorer/main/last.json)

---

用于比较 ARC-AGI-2、社区提交、OpenRouter 经济性、Provider Routing、开放权重模型以及其他推理平台的可复现实验工具集。

项目主要文档使用**英文**：[README.md](README.md)。俄语版本：[README.ru.md](README.ru.md)。

### 外部测试 - 2026-12-14

See [the dated comparison report](results/model_comparison_2026-12-14.md) for the December 14 GPT-6.3 Astra and DeepSeek V4.1 Flash 1214 snapshot.

## 项目跟踪内容

1. **ARC Prize Verified**：官方 ARC-AGI-2 semi-private 结果。
2. **Community**：自报结果，与 Verified 分开保存。
3. **Kaggle**：竞赛 submission，不自动等同于单个 API 模型测试。
4. **OpenRouter**：模型目录、provider routing、价格、延迟、吞吐和可用性。
5. **直接 Provider**：DeepInfra、Together、Baseten、Novita、Fireworks、Chutes、SiliconFlow、Groq、Cerebras 等。
6. **开放权重部署**：Hugging Face、GPU 租用、self-host 和 Cocoon。

## 快速开始

需要 Python 3.11+：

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

`run_openrouter_arc.py` 会记录 score、token usage、cost、provider、retries、错误、延迟和 output tokens/sec。下一步计划加入 streaming TTFT。

## 当前结论

- GPT-6.1 Sol：本表 ARC 质量最高，作为 thinking 升级，但价格较高。
- 默认使用 DeepSeek V4.1 Flash 1214 High。 `default-efficient` → 1214 Low.
- GPT-6 Luna：保留为通用 agent 兼容性 fallback，适用于更看重可预测 tool workflow 或高 output 经济性的场景。
- `economy` → 0731 Max 在这些路由中的 ARC 单次成功成本最低，但 API 账单不一定最低。
- MiMo-V2.6-Flash：没有 official 结果的 community 候选；估算价格低，但只有一个 independent 观察值。
- Space Bunny Alpha：匿名 provider 的实验性 free-preview，不推荐用于 production。
- GLM-5.3-Flash：更重视质量时的候选模型。
- 独立 ARC 筛选：GLM 5.3 Flash 是严格不贵于 Luna 的最强付费候选；QwQ 32B 和 Nemotron free 是实验性 backup 候选。
- GPT-6.1 Sol：复杂任务升级模型。
- GPT-OSS-120B：主要的 hosted open-weight 测试候选。
- Qwen3.8-27B：最实际的 self-host pilot 候选。

DeepSeek 研究（俄文）: [ARC 成本](results/deepseek_flash_2026-12-29.ru.md) · [Public Eval](results/deepseek_public_2026-12-29.ru.md) · [供应商与用户反馈](results/deepseek_providers_2026-12-29.ru.md)

## 模型选择方法

`default` 和 `thinking` 是路由角色，不是宣称某个模型在所有 workload 中都最好。

- **Default = 最便宜的有效模型。** 本快照的有效性门槛是 `Σ ARC median ≥ 65%`，并且至少有 official 或 independent evidence；community-only/free-preview 结果不进入 production default。在达到门槛的候选中，按标准 `20k input / 4k output` 画像选择估算成本最低者。生产使用前还要重新检查 tool calling、structured output、latency、provider 稳定性和当前价格。
- 各协议按得分降序、同分按成本升序排列，不对 ARC-2、Standard 和 Adapter 求平均。
- 使用经济路由前先比较实际供应商价格。

## 研究报告

- [完整 research snapshot](results/research_snapshot_all_2026-10-06.md)
- [ARC official 和 community](results/arc_agi2_results_2026-10-06.md)
- [独立 ARC 候选与 GPT-6 Luna 对比](results/community_arc_candidates_vs_gpt6_luna_2026-10-08.zh-CN.md)
- [ARC official 与 community 平均值 — 2026-10-16](results/arc_agi2_dual_status_2026-10-16.zh-CN.md)
- [外部 benchmark 来源核查 — 2026-10-29](results/external_benchmark_sources_2026-10-29.zh-CN.md)
- [搜索与比较方法](results/search_methodology_2026-10-08.zh-CN.md)
- [OpenRouter snapshot](results/openrouter_snapshot_2026-10-06.md)
- [OpenRouter cost test](results/openrouter_cost_test_2026-10-06.md)
- [Decision snapshot](results/decision_snapshot_2026-10-06.md)
- [开放权重模型、HF、GPU 和 Cocoon](results/hosting_alternatives_open_weights_2026-10-06.md)
- [直接 open-weight API providers](results/direct_open_weight_api_providers_2026-10-06.md)
- [DeepInfra 与 OpenRouter 经济性](results/deepseek_deepinfra_vs_openrouter_economics_2026-10-06.md)
- [GPT-6 Luna 与 DeepSeek providers](results/openrouter_provider_comparison_gpt6_luna_deepseek_2026-10-06.md)
- [Default model decision rationale — English](results/default_model_decision_2026-10-06.en.md)
- [历史路由决策 — 2026-10-16](results/default_model_decision_2026-10-16.zh-CN.md)

## 目录结构

```text
config/      模型 aliases 和比较配置
data/        snapshots 以及被 Git 忽略的 live/raw 数据
results/     按日期保存的研究报告
scripts/     数据抓取、比较、成本测试和 ARC runner
tests/       单元测试
```

新的公开文档以英文为主，并提供俄语和简体中文摘要。价格与 provider metrics 必须记录日期和来源 URL。

## 许可证

本项目采用 [MIT License](LICENSE) 发布。

## 贡献

欢迎提交修正、来源更新、Provider 测量、新模型比较和改进建议。请尽量注明数据获取日期、来源 URL、模型/Provider ID，以及可复现结果所需的上下文。
