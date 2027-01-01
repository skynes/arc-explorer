# ARC-explorer

[Карта источников и очередь проверки](results/benchmark_catalog_2026-12-29.ru.md) · [Каталог CSV](data/snapshots/benchmark_catalog_2026-12-29.csv)

[Пять внешних проверок: LiveBench, Vending-Bench, HLE-Diamond, Vals и Artificial Analysis](results/five_benchmarks_2026-12-29.ru.md) · [CSV](results/external_routes_2026-12-29.csv)

[Шесть проверок: скрытые правила, инструменты и память](results/p0_benchmarks_2026-12-29.ru.md)

[Семь проверок: код, интерфейсы, поиск и сессии пользователей](results/p1_benchmarks_2026-12-29.ru.md) · [Справочник проектов и источников](references/README.md)

[Четыре агентные среды](results/agent_environments_2026-12-29.ru.md) · [Локальный ИИ на устройствах: рекомендации и сравнение](references/local-ai/README.md)

[Пять рейтингов Android: 4, 6, 8, 12 и 16+ ГБ RAM](results/local_ai_ram_2026-12-29.ru.md)

[OCR и голос: модели и сценарии](results/local_ocr_voice_2026-12-29.ru.md) · [Neron Bench: предложение](references/local-ai/neron-bench.ru.md)

[Итоги ARC Prize 2026: призёры, модели и все заявки сообщества по ARC-AGI-2 и ARC-AGI-3](results/arc_year_2026-12-29.ru.md)

## Маршруты и результаты ARC · 2026-12-29

Основной маршрут — DeepSeek V4.1 Flash 1214 High. [Sol / Astra / Opus](results/model_comparison_2026-12-29.ru.md) · [JSON](config/recommended_models.json)

Исследования DeepSeek: [экономика ARC](results/deepseek_flash_2026-12-29.ru.md) · [Public Eval](results/deepseek_public_2026-12-29.ru.md) · [провайдеры и пользовательские замеры](results/deepseek_providers_2026-12-29.ru.md)

### 1. [Статические задачи · ARC-AGI-2](results/arc_reasoning_2026-12-29.csv)

| Маршрут | Модель | Режим | ARC-AGI-2 | USD/задачу |
|---|---|---|---:|---:|
| `economy` | DeepSeek V4 Flash 0731 | Max | 61.39% | $0.042 |
| `default-efficient` | DeepSeek V4.1 Flash 1214 | Low | 73.19% | $0.061 |
| `default` | DeepSeek V4.1 Flash 1214 | High | 78.89% | $0.075 |
| `thinking-efficient` | GPT-6.1 Sol | High | 91.67% | $0.135 |
| `thinking` | GPT-6.1 Sol | Max | 94.17% | $0.254 |
| `frontier` | GPT-6.2 Astra | XHigh | 95.83% | $0.500 |

### 2. [Интерактивные агенты · ARC-AGI-3](results/arc_agents_2026-12-29.csv)

| Маршрут | Модель | Режим | Standard | USD/run | Adapter | USD/run |
|---|---|---|---:|---:|---:|---:|
| `agent-efficient` | GPT-6.1 Sol | High | 26.72% | $9758 | 94.99% | $5404 |
| `agent` | GPT-6.1 Sol | Max | 52.73% | $7632 | 96.18% | $3817 |
| `agent-advanced` | Claude Opus 5.6 | Low | 76.64% | $15109 | 99.13% | $8684 |
| `agent-frontier` | Claude Opus 5.6 | XHigh | 86.56% | $12008 | 100.00% | $7613 |

Маршруты агентов предварительные. Основной режим — Standard. Для Adapter нужна поддержка сохранения состояния. Меньший уровень рассуждения здесь не снизил стоимость прогона. В `last.json` остаются только ID статических `default` и `thinking`.

[ConceptARC-100 · BALROG · Terminal-Bench 4.1](results/related_benchmarks_2026-12-29.ru.md) · [ARC Prize 2026](results/arc_year_2026-12-29.ru.md)

Sol Max остаётся в `thinking` до проверки Opus 5.6 Low на рабочих задачах. На ARC-AGI-2 Opus Low оказался дешевле и точнее.

Парная проверка: [Sol Max и Opus Low на 120 задачах Public Eval](results/opus_sol_public_2026-12-29.ru.md). Это анализ данных ARC Prize, не новый API-прогон.

## Архив сравнений

### Внешние тесты - 2026-12-14

See the [Russian comparison report](results/model_comparison_2026-12-14.ru.md) for GPT-6.3 Astra and DeepSeek V4.1 Flash 1214.

![График ARC-AGI-2](results/chart_06_10_26.png)

| Рекомендация | Статус | Модель | ARC official / Verified | Среднее ARC community | Стоимость ARC/задачу | Цена в каталоге OpenRouter | Дата исследования | Σ ARC median (%) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Максимальное качество ARC, но дорого — thinking-эскалация | ✅ | GPT-6.1 Sol | 94,2% | 66,9% (n=1) | ~$0,254 | ~$2/M input; $10/M output | 2026-10-16 | 80,6% |
| Default — самая дешёвая эффективная модель | ✅ | DeepSeek V4.1 Flash | 72,9% | 69,0% (n=1) | — | ~$0,0357/M input; $0,1428/M output† | 2026-10-16 | 71,0% |
| ARC community candidate | 🟨* | MiMo-V2.6-Flash | — | 66,6% (n=1) | ~$0,003–$0,011 оц.* | ~$0,10/M input; $0,28/M output | 2026-10-16 | 66,6% |
| ARC value / альтернатива для длинного input | ✅ | DeepSeek V4 Flash 0731 | 61,4% | 68,5% (n=1) | ~$0,042 | ~$0,0044/M input; $1,152/M output | 2026-10-16 | 65,0% |
| Fallback для совместимости общего агента | ✅ | GPT-6 Luna | 59,3% | 61,3% (n=1) | ~$0,062 | ~$0,10/M input; $0,50/M output | 2026-10-16 | 60,3% |

`✅` официальный результат ARC Prize Verified · `🟨*` в этой таблице нет ARC Prize Verified результата. `ARC official / Verified` и `Среднее ARC community` намеренно разделены. Среднее считается только по independent/community наблюдениям; `(n=1)` означает один сопоставимый результат и не доказывает воспроизводимость ([источник](https://www.trustthebench.com/benchmarks/arc-agi-2)).

`*` В неофициальном результате для MiMo стоимость ARC-задачи не указана. Диапазон выше — оценка OpenRouter для одного запроса на задачу по `$0,10/M` input и `$0,28/M` output: 20k/4k токенов ≈ `$0,0031`, 20k/10k ≈ `$0,0048`, 100k/4k ≈ `$0,0111` за задачу ([цены OpenRouter](https://openrouter.ai/xiaomi/mimo-v2.6-flash-20260921)). Это не официальная стоимость ARC Prize; retries, tools, ensemble и overhead провайдера не включены.

`Σ ARC median` — медиана official и community score, если доступны обе оценки; при двух значениях она совпадает с их средним арифметическим. Если есть только одна, используется доступная оценка. Это показатель качества ARC, а не цена/качество; цены остаются отдельными, чтобы рекомендации различали качество и эксплуатационные расходы. Стоимость ARC-задачи исключается, если она отсутствует или несопоставима. Цена V4.1 со знаком `†` — текущая скидочная цена OpenRouter и может измениться.

Внешняя перепроверка: [Slopalytics](https://slopalytics.com/) и [Artificial Analysis](https://artificialanalysis.ai/) дают вторичные сигналы по intelligence, скорости, токенам, cost/task и стилю текста. У них другие задачи, варианты моделей и определения цены, поэтому они не переписывают поля ARC official/community. Подробности: [dated cross-check источников](results/external_benchmark_sources_2026-10-29.ru.md).

Машиночитаемая конфигурация маршрутизации: [GitHub last.json](https://github.com/skynes/arc-explorer/blob/main/last.json) · [raw last.json](https://raw.githubusercontent.com/skynes/arc-explorer/main/last.json)

---

Воспроизводимый исследовательский набор для сравнения ARC-AGI-2, community submissions, экономики OpenRouter, provider routing, open-weight моделей и альтернативных inference-платформ.

Основной язык документации — **английский**: [README.md](README.md). Китайская версия: [README.zh-CN.md](README.zh-CN.md).

## Что отслеживается

1. **ARC Prize Verified** — официальные semi-private результаты ARC-AGI-2.
2. **Community** — self-reported результаты, которые не смешиваются с Verified.
3. **Kaggle** — конкурсные submissions, не всегда эквивалентные тесту одной API-модели.
4. **OpenRouter** — каталог, provider routing, цены, latency, throughput и availability.
5. **Прямые провайдеры** — DeepInfra, Together, Baseten, Novita, Fireworks, Chutes, SiliconFlow, Groq, Cerebras и другие.
6. **Open-weight hosting** — Hugging Face, GPU rental, self-host и Cocoon.

## Быстрый запуск

Требуется Python 3.11+.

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

`run_openrouter_arc.py` сохраняет score, token usage, cost, provider, retries, errors, latency и output tokens/sec. Следующее расширение — TTFT для streaming-запросов.

## Текущий вывод

- GPT-6.1 Sol — самое высокое качество в этой таблице и thinking-эскалация, но модель дорогая.
- Основной маршрут — DeepSeek V4.1 Flash 1214 High. `default-efficient` → 1214 Low.
- GPT-6 Luna сохранён как fallback для совместимости общего агента, когда важнее предсказуемые tool workflows или экономика большого output, чем текущий ARC/value-рейтинг.
- `economy` → 0731 Max даёт самое дешёвое решение ARC среди этих маршрутов, но не обязательно самый низкий счёт API.
- MiMo-V2.6-Flash — community-кандидат без official-подтверждения; цена привлекательна, но есть только одно independent-наблюдение.
- Space Bunny Alpha — экспериментальный free-preview от анонимного provider, не production-рекомендация.
- GLM-5.3-Flash — кандидат с приоритетом качества.
- Независимый ARC-screen: GLM 5.3 Flash — лучший платный кандидат, который строго не дороже Luna; QwQ 32B и Nemotron free — экспериментальные backup-кандидаты.
- GPT-6.1 Sol — эскалация сложных задач.
- GPT-OSS-120B — главный hosted open-weight кандидат.
- Qwen3.8-27B — практичный self-host pilot.

Исследования DeepSeek: [экономика ARC](results/deepseek_flash_2026-12-29.ru.md) · [Public Eval](results/deepseek_public_2026-12-29.ru.md) · [провайдеры и пользовательские замеры](results/deepseek_providers_2026-12-29.ru.md)

## Методика выбора моделей

`default` и `thinking` — это роли маршрутизации, а не утверждение, что одна модель выигрывает любую нагрузку.

- **Default = самая дешёвая эффективная модель.** В этом срезе порог эффективности — `Σ ARC median ≥ 65%` и хотя бы official или independent evidence; community-only/free-preview строки не подходят для production default. `Σ ARC median` — медиана official и community, если доступны обе оценки, иначе доступная оценка. Среди прошедших порог кандидатов выбирается минимальная оценочная стоимость для профиля `20k input / 4k output`. Перед production нужно перепроверить tool calling, structured output, latency, стабильность provider и цену.
- Сортируем по баллу, при равенстве — по меньшей стоимости. Не усредняем ARC-2, Standard и Adapter.
- Перед выбором бюджетного маршрута сравните фактические тарифы провайдеров.

## Отчёты

- [Полный research snapshot](results/research_snapshot_all_2026-10-06.md)
- [ARC official и community](results/arc_agi2_results_2026-10-06.md)
- [Независимые ARC-кандидаты против GPT-6 Luna](results/community_arc_candidates_vs_gpt6_luna_2026-10-08.ru.md)
- [ARC official против community averages — 2026-10-16](results/arc_agi2_dual_status_2026-10-16.ru.md)
- [Внешняя проверка benchmark-источников — 2026-10-29](results/external_benchmark_sources_2026-10-29.ru.md)
- [Методика поиска и сравнения](results/search_methodology_2026-10-08.ru.md)
- [OpenRouter snapshot](results/openrouter_snapshot_2026-10-06.md)
- [OpenRouter cost test](results/openrouter_cost_test_2026-10-06.md)
- [Decision snapshot](results/decision_snapshot_2026-10-06.md)
- [Open weights, HF, GPU и Cocoon](results/hosting_alternatives_open_weights_2026-10-06.md)
- [Direct open-weight API providers](results/direct_open_weight_api_providers_2026-10-06.md)
- [DeepInfra vs OpenRouter economics](results/deepseek_deepinfra_vs_openrouter_economics_2026-10-06.md)
- [GPT-6 Luna vs DeepSeek providers](results/openrouter_provider_comparison_gpt6_luna_deepseek_2026-10-06.md)
- [Default model decision rationale — English](results/default_model_decision_2026-10-06.en.md)
- [Историческое решение по маршрутизации — 2026-10-16](results/default_model_decision_2026-10-16.ru.md)

## Структура

```text
config/      aliases моделей и настройки сравнений
data/        snapshots и игнорируемые live/raw данные
results/     датированные отчёты
scripts/     fetchers, сравнения, cost tests и ARC runner
tests/       unit-тесты
```

Новые документы пишутся на английском и сопровождаются русской и китайской публичными сводками. Цены и provider metrics всегда получают дату и URL источника.

## Лицензия

Проект распространяется по [лицензии MIT](LICENSE).

## Участие в проекте

Исправления, обновления источников, измерения провайдеров, сравнения новых моделей и предложения по улучшению приветствуются. Желательно указывать дату получения данных, URL источника, ID модели/провайдера и контекст для воспроизведения результата.
