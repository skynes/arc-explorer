# Внешняя проверка benchmark-источников: Slopalytics и Artificial Analysis

Дата исследования: **2026-10-29** (Asia/Shanghai). Дата получения важна: оба сайта показывают изменяемые срезы моделей и провайдеров.

## Результат

Оба URL подходят как вторичные источники сигналов по intelligence, скорости, стоимости, токенам и стилю текста. Они **не заменяют** поля ARC Prize Verified, ARC community, каталог OpenRouter или собственные измерения репозитория: задачи, варианты моделей, определения цены и протоколы оценки различаются.

## Что проверено

### Slopalytics

[Benchmark-раздел Slopalytics](https://slopalytics.com/) сейчас указывает Artificial Analysis как источник benchmark-данных и показывает виды:

- cost per task против intelligence;
- time per task против intelligence;
- output tokens per task и total output tokens;
- cost per task и total cost.

На странице сейчас девять вариантов моделей. Видимые диапазоны включают:

| Вариант | Output tokens/task | Cost/task | Стоимость полного index-run |
|---|---:|---:|---:|
| GPT-6.1 Sol | 6k–68k | $0.161–$1.27 | $238–$1.1k |
| GPT-6 Luna | 3k–75k | $0.005–$0.152 | $9–$136 |
| GPT-6 Astra | 9k–52k | $1.42–$6.24 | $1.7k–$5.7k |

Это диапазоны по показанным вариантам effort/provider, а не одна цена модели и не ARC cost за решённую задачу.

Отдельный [раздел Slopalytics Usage](https://slopalytics.com/usage) помечает свои графики как usage data from [T3 Code](https://t3.codes/), поэтому он не является свидетельством benchmark quality.

### Artificial Analysis

[LLM leaderboard Artificial Analysis](https://artificialanalysis.ai/leaderboards/models) сейчас показывает такие строки. Точный вариант модели является частью данных и должен сохраняться:

| Вариант Artificial Analysis | Intelligence Index | Cost/task | Median output tok/s | Latency первого чанка |
|---|---:|---:|---:|---:|
| GPT-6.1 Sol (max) | 55 | $1.27 | 79 | 278.01 s |
| DeepSeek V4.1 Flash 1017 (max) | 32 | $0.60 | 177 | 1.17 s |
| MiMo-V2.6-Flash | 27 | $0.13 | 56 | 3.15 s |
| GPT-6 Luna (max) | 28 | $0.15 | 122 | 81.59 s |
| GLM-5.3 (max) | 32 | $5.01 | 76 | 2.68 s |

`GLM-5.3 (max)` — не то же самое обозначение, что `GLM-5.3-Flash` в репозитории; `DeepSeek V4.1 Flash 1017 (max)` также конкретнее общего ключа `DeepSeek V4.1 Flash`. Поэтому эти строки полезны для проверки, но не копируются автоматически в `config/recommended_models.json`.

[Методология Artificial Analysis](https://artificialanalysis.ai/methodology) определяет cost per task как взвешенную среднюю по задачам Artificial Analysis Intelligence Index с учётом input, cached-input и output token prices и фактического расхода токенов workload. Там же указано, что performance должен отражать end-to-end опыт клиента у провайдеров. Это не то же самое, что ARC cost/task или прямая каталожная цена OpenRouter.

[AA-PersonalityBench Slop Index](https://artificialanalysis.ai/evaluations/aa-personalitybench/indexes/slop) — отдельный сигнал стиля текста: он измеряет filler и generic language, переводит результат в percentile и сейчас сообщает о 41 оценённой модели. Страница указывает GPT-6 Sol (Max) как модель с самым низким slop, а Llama 4 Maverick — с самым высоким в этом наборе. Это сигнал стиля, а не score корректности или reasoning.

## Как использовать источники в этом репозитории

1. ARC-AGI-2 official/community scores остаются в существующих полях с исходными статусами верификации.
2. Intelligence Index, speed, latency и cost/task Artificial Analysis считаются внешними вторичными сигналами; сохраняются точный вариант и дата получения.
3. Slop Index хранится как отдельное поле качества/стиля текста и не входит в `Σ ARC median`.
4. Перед production routing rolling-страницы нужно проверять заново. Изменение варианта модели, provider route или версии benchmark может изменить число без изменения исторического snapshot репозитория.

## Источники

- [Benchmark-раздел Slopalytics](https://slopalytics.com/)
- [Slopalytics Usage](https://slopalytics.com/usage)
- [Artificial Analysis LLM leaderboard](https://artificialanalysis.ai/leaderboards/models)
- [Методология Artificial Analysis](https://artificialanalysis.ai/methodology)
- [Artificial Analysis Slop Index](https://artificialanalysis.ai/evaluations/aa-personalitybench/indexes/slop)
