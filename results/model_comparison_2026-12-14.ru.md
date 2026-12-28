# Свежий срез: GPT-6.3 Astra против DeepSeek V4.1 Flash 1214

Дата исследования: **14 декабря 2026 года**; получение данных: **15 декабря 2026 года**, Asia/Shanghai.

Этот срез обновляет октябрьское сравнение двумя запрошенными релизами. Это внешнее benchmark/API-сравнение; оно **не заменяет** исторические поля ARC-AGI-2 Verified/community в репозитории. В проверенных источниках не опубликован новый ARC-AGI-2 результат именно для этих декабрьских вариантов.

## Сравнение

| Модель | Релиз | Текущая цена API/OpenRouter | Контекст | Свежие benchmark-сигналы |
|---|---|---:|---:|---|
| **GPT-6.3 Astra** | 11.12.2026 | OpenRouter standard: **$8/M input, $40/M output, $0.40/M cache read** | 1,05M | Artificial Analysis Intelligence Index **64 (max)**; Terminal-Bench 4.1 **67,3%**; Terminal-Bench-Science 0.1 **78,9%**; FrontierCode-AA 2.0 **48,4%**; Vals Code Migration **89,6%** |
| **DeepSeek V4.1 Flash 1214** | 14.12.2026 | OpenRouter: **$0,10/M input, $0,40/M output, $0,002/M cache read** | 1,048M | Terminal-Bench 4.1 **61,1**; Terminal-Bench-Science 0.1 **46,5**; SWE-sweep **13,1**; OSWorld V2.1 offline **83,3**; THU-ResearchMath **65,7** |

### Стоимость стандартного профиля

Для иллюстративного профиля репозитория **20k input / 4k output**, по опубликованным ставкам OpenRouter и без учёта cache, токеновая оценка такая:

| Модель | Оценка одного запроса | Относительная цена |
|---|---:|---:|
| GPT-6.3 Astra | **$0,32** | 1× |
| DeepSeek V4.1 Flash 1214 | **$0,0036** | примерно в 89 раз дешевле |

Это расчёт по цене токенов, а не измеренная стоимость ARC-задачи. Длинные agent-запуски могут сильно отличаться из-за cache, tools, retries, provider и количества output-токенов.

## Интерпретация

1. **Astra — frontier-вариант по качеству.** На общем названии Terminal-Bench 4.1 опубликованы 67,3% для Astra и 61,1 для Flash 1214, но источники, effort-настройки и harness различаются; разницу около шести пунктов нужно считать направлением, а не контролируемым head-to-head тестом.
2. **Flash 1214 — кандидат для default/value-маршрута.** Сохраняются API alias `deepseek-flash` и прежний способ вызова, добавлены parallel tool calls и заявлены улучшения на длинных agent-задачах относительно среза 1017. Alias теперь обслуживает сборку 1214, поэтому существующим клиентам не обязательно менять имя модели.
3. **Benchmark-семейства нельзя смешивать напрямую.** Artificial Analysis для Astra — составной индекс с опубликованной cost/task; таблица DeepSeek для 1214 — vendor model-card с private-набором из 65 математических задач и Claude Code harness для coding-agent тестов.
4. **Рекомендация для репозитория:** оставить DeepSeek Flash cost-efficient default-маршрутом, но фиксировать текущий вариант как **1214**; GPT-6.3 Astra использовать как качественную эскалацию, когда цена и latency вторичны.

## Исторический ARC-контекст

Последний ARC-срез репозитория датирован **16 октября 2026 года**: DeepSeek V4.1 Flash имел **72,9% official**, **69,0% independent (n=1)** и `Σ ARC median` **71,0%**; старая строка GPT-6 Astra имела **95,0% official**. Это исторические записи версий моделей, их нельзя переименовывать в результаты Flash 1214 или GPT-6.3 Astra.

## Источники

- [OpenAI: Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
- [OpenAI API model page](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- [Artificial Analysis: GPT-6.3 Astra](https://artificialanalysis.ai/models/gpt-6-3-astra)
- [OpenRouter: GPT-6.3 Astra](https://openrouter.ai/openai/gpt-6.3-astra)
- [DeepSeek API change log](https://api-docs.deepseek.com/updates/)
- [DeepSeek model card: DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [OpenRouter: DeepSeek V4.1 Flash 1214](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214)
- [Историческое ARC-сравнение](arc_agi2_dual_status_2026-10-16.ru.md)
