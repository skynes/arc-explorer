# Sol, Astra и Claude Opus: выбор моделей · 2026-12-29

Основной маршрут — DeepSeek V4.1 Flash 1214 High. [DeepSeek · ARC-AGI-2](deepseek_flash_2026-12-29.ru.md). Для `thinking-efficient` выбираем GPT-6.1 Sol High, для `thinking` — Max. Оба режима точнее и дешевле GPT-6.3 Astra Medium на ARC-AGI-2. Прежний кандидат Astra 6.3 Max (теперь `frontier` — [6.2 XHigh](arc_reasoning_2026-12-29.csv)): относительно Sol Max прирост 1,67 п.п. при цене задачи в 2,60 раза выше.

**Главный кандидат на замену Sol Max — Claude Opus 5.6 Low.** На ARC-AGI-2 он набрал 95,00% против 94,17% и стоил на 15,8% меньше за задачу. Он также обошёл Opus 5.5 High (93,33%, $0,408). В этом прогоне Low опередил Medium, High и XHigh, но такой порядок не гарантирован на других задачах. До смены провайдера сравним Low и Sol Max на одинаковых рабочих задачах с учётом надёжности инструментов, задержки и полных затрат.

Для интерактивных задач первым стоит проверить **Opus 5.6 XHigh**: 86,56% против 82,96% у Astra Max при затратах около 54% от её прогона. Это лучшие результаты Standard для каждой из двух моделей, а не общий рейтинг двух бенчмарков.

[JSON](../data/snapshots/model_comparison_2026-12-29.json) · [Config](../config/recommended_models.json) · [OpenRouter](https://openrouter.ai/api/v1/models) · [ARC Prize](https://arcprize.org/leaderboard) · [Opus 5.6](https://arcprize.org/results/anthropic-claude-opus-5-6) · [Sol 6.1](https://arcprize.org/results/openai-gpt-6-1-sol) · [Sol 6.2](https://arcprize.org/results/openai-gpt-6-2-sol) · [Astra](https://arcprize.org/results/openai-gpt-6-3-astra)

## Тарифы API, USD за миллион токенов

Цены OpenRouter без кэша и пакетных скидок. Это не затраты ARC. Пропуск не означает ноль: для Opus 4 нет текущего тарифа, для Opus 4.1 нет соответствующего результата Verified.

| Модель | Вход | Выход | 20k вход + 4k выход |
|---|---:|---:|---:|
| GPT-6.1 Sol | $2 | $10 | $0.08 |
| GPT-6.3 Astra | $8 | $40 | $0.32 |
| GPT-6.2 Sol | $2 | $10 | $0.08 |
| Claude Opus 5.6 | $4 | $20 | $0.16 |
| Claude Opus 5.5 | $4 | $20 | $0.16 |
| Claude Opus 5 | $5 | $25 | $0.20 |
| Claude Opus 4.8 | $5 | $25 | $0.20 |
| Claude Opus 4.7 | $5 | $25 | $0.20 |
| Claude Opus 4.6 | $5 | $25 | $0.20 |
| Claude Opus 4.5 | $5 | $25 | $0.20 |
| Claude Opus 4.1 | $15 | $75 | $0.60 |
| Claude Opus 4 | — | — | — |

## ARC-AGI-2 · Semi-Private

Только видимые строки ARC Prize Semi-Private. Цена решения = цена задачи / неокруглённая доля успехов; при нуле не определена. На ARC-AGI-3 указана стоимость всего прогона Standard, без Provider Adapter. Баллы двух тестов не усредняем. У Sol 6.2 неполное покрытие: в знаменателе все задания, затраты только по записанным данным.

| Модель | Режим | Балл | USD/задачу | USD/решение |
|---|---|---:|---:|---:|
| Claude Opus 4 | Base | 1.25% | $0.628 | $50.253 |
| Claude Opus 4 | 1K | 0.00% | $0.732 | — |
| Claude Opus 4 | 8K | 4.44% | $1.138 | $25.597 |
| Claude Opus 4 | 16K | 8.61% | $1.928 | $22.395 |
| Claude Opus 4.5 | None | 7.78% | $0.215 | $2.766 |
| Claude Opus 4.5 | 8K | 13.89% | $0.478 | $3.445 |
| Claude Opus 4.5 | 16K | 22.78% | $0.787 | $3.454 |
| Claude Opus 4.5 | 64K | 37.64% | $2.402 | $6.383 |
| Claude Opus 4.6 | 120K Low | 64.58% | $2.251 | $3.485 |
| Claude Opus 4.6 | 120K Medium | 66.25% | $2.676 | $4.039 |
| Claude Opus 4.6 | 120K High | 69.17% | $3.472 | $5.020 |
| Claude Opus 4.6 | 120K Max | 68.75% | $3.641 | $5.296 |
| Claude Opus 4.7 | Low | 62.08% | $2.380 | $3.834 |
| Claude Opus 4.7 | Medium | 67.50% | $2.960 | $4.385 |
| Claude Opus 4.7 | High | 68.33% | $3.170 | $4.639 |
| Claude Opus 4.7 | Max | 75.83% | $7.430 | $9.798 |
| Claude Opus 4.8 | Low | 62.22% | $1.682 | $2.703 |
| Claude Opus 4.8 | Medium | 71.67% | $2.390 | $3.334 |
| Claude Opus 4.8 | High | 72.08% | $2.742 | $3.805 |
| Claude Opus 5 | High | 88.33% | $1.450 | $1.642 |
| Claude Opus 5 | Max | 90.42% | $2.060 | $2.278 |
| Claude Opus 5.5 | Low | 70.14% | $0.241 | $0.344 |
| Claude Opus 5.5 | Medium | 87.50% | $0.337 | $0.385 |
| Claude Opus 5.5 | High | 93.33% | $0.408 | $0.437 |
| Claude Opus 5.5 | XHigh | 92.50% | $0.671 | $0.725 |
| Claude Opus 5.5 | Max | 91.67% | $1.852 | $2.020 |
| Claude Opus 5.6 | Low | 95.00% | $0.214 | $0.225 |
| Claude Opus 5.6 | Medium | 92.50% | $0.218 | $0.236 |
| Claude Opus 5.6 | High | 93.33% | $0.233 | $0.250 |
| Claude Opus 5.6 | XHigh | 93.75% | $0.275 | $0.294 |
| Claude Opus 5.6 | Max | 95.42% | $0.744 | $0.780 |
| GPT-6.1 Sol | Low | 76.67% | $0.086 | $0.112 |
| GPT-6.1 Sol | Medium | 86.67% | $0.100 | $0.116 |
| GPT-6.1 Sol | High | 91.67% | $0.135 | $0.147 |
| GPT-6.1 Sol | XHigh | 91.67% | $0.178 | $0.194 |
| GPT-6.1 Sol | Max | 94.17% | $0.254 | $0.269 |
| GPT-6.2 Sol | Low | 57.92% | $0.076 | $0.131 |
| GPT-6.2 Sol | Medium | 82.92% | $0.103 | $0.124 |
| GPT-6.2 Sol | High | 85.83% | $0.133 | $0.154 |
| GPT-6.2 Sol | XHigh | 85.83% | $0.174 | $0.203 |
| GPT-6.2 Sol | Max | 85.83% | $0.261 | $0.304 |
| GPT-6.3 Astra | Low | 86.25% | $0.299 | $0.347 |
| GPT-6.3 Astra | Medium | 89.58% | $0.309 | $0.345 |
| GPT-6.3 Astra | High | 93.33% | $0.347 | $0.372 |
| GPT-6.3 Astra | XHigh | 94.17% | $0.416 | $0.441 |
| GPT-6.3 Astra | Max | 95.83% | $0.660 | $0.689 |

## ARC-AGI-3 · Semi-Private · Standard

| Модель | Режим | Балл | USD/прогон |
|---|---|---:|---:|
| Claude Opus 4.6 | Max | 0.51% | $8866 |
| Claude Opus 4.7 | High | 0.18% | $10000 |
| Claude Opus 4.8 | High | 1.52% | $10000 |
| Claude Opus 5 | High | 30.16% | $20657 |
| Claude Opus 5.6 | Max | 81.42% | $9105 |
| Claude Opus 5.6 | XHigh | 86.56% | $12008 |
| Claude Opus 5.6 | Medium | 79.31% | $12182 |
| Claude Opus 5.6 | High | 80.81% | $12190 |
| Claude Opus 5.6 | Low | 76.64% | $15109 |
| GPT-6.1 Sol | Low | 3.92% | $7111 |
| GPT-6.1 Sol | Medium | 10.57% | $7370 |
| GPT-6.1 Sol | Max | 52.73% | $7632 |
| GPT-6.1 Sol | XHigh | 39.93% | $9104 |
| GPT-6.1 Sol | High | 26.72% | $9758 |
| GPT-6.2 Sol | Max | 54.93% | $6598 |
| GPT-6.2 Sol | Low | 8.17% | $7824 |
| GPT-6.2 Sol | XHigh | 40.12% | $8885 |
| GPT-6.2 Sol | Medium | 22.05% | $9574 |
| GPT-6.2 Sol | High | 31.11% | $10491 |
| GPT-6.3 Astra | Max | 82.96% | $22138 |
| GPT-6.3 Astra | High | 70.68% | $29788 |
| GPT-6.3 Astra | XHigh | 73.40% | $32542 |
| GPT-6.3 Astra | Medium | 61.38% | $33314 |
| GPT-6.3 Astra | Low | 46.42% | $41243 |
