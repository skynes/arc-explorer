# Референсы для сравнения моделей и агентов

[Каталог из 227 карточек](../data/snapshots/benchmark_catalog_2026-12-29.csv) · [Как читать каталог](../results/benchmark_catalog_2026-12-29.ru.md) · [Снимки](../data/snapshots/)

Каталог сохраняет все исходные идеи, включая пока не проверенные ссылки. Ниже — изученные источники со снимками на 29 декабря 2026 года. Несколько строк одного проекта не означают несколько независимых подтверждений. Для повторного сравнения начните с отчёта: там указаны условия и ссылки на исходные данные.


## [ARC и сообщество](../results/arc_year_2026-12-29.ru.md)

| Первоисточник | Данные | Что учитывать |
|---|---|---|
| [ARC Prize · ARC-2 и ARC-3](https://arcprize.org/leaderboard) | [CSV](../data/snapshots/arc_2026_leaderboard_2026-12-29.csv) | Официальные оценки: разделять Standard и Adapter |
| [ARC Community](https://arcprize.org/leaderboard/community) | [CSV](../data/snapshots/arc_2026_community_2026-12-29.csv) | Заявки сообщества: модель, оболочка и бюджет |
| [ARC Prize 2026](https://arcprize.org/competitions/2026) | [CSV](../data/snapshots/arc_2026_awards_2026-12-29.csv) | Итоги конкурса, не текущий рейтинг моделей |

## [Преобразования, игры и терминал](../results/related_benchmarks_2026-12-29.ru.md)

| Первоисточник | Данные | Что учитывать |
|---|---|---|
| [ConceptARC-100](https://mainlp.github.io/conceptarc-100-project-page/) | [CSV](../data/snapshots/conceptarc_100_2026-12-29.csv) | Визуальные контроли и преобразования |
| [BALROG](https://balrogai.com/) | [CSV](../data/snapshots/balrog_2026-12-29.csv) | Прогресс по игровым средам |
| [Terminal-Bench 4.1](https://www.tbench.ai/?efforts=all&version=4.1) | [CSV](../data/snapshots/terminal_bench_4_1_2026-12-29.csv) | Агент, версия, число попыток и стоимость |

## [Общие и профессиональные задачи](../results/five_benchmarks_2026-12-29.ru.md)

| Первоисточник | Данные | Что учитывать |
|---|---|---|
| [LiveBench 2.0](https://livebench.ai/) | [CSV](../data/snapshots/livebench_2_2026-12-29.csv) | Фиксировать дату набора и веса |
| [Vending-Bench 3](https://andonlabs.com/evals/vending-bench-3) | [CSV](../data/snapshots/vending_bench_3_2026-12-29.csv) | Баланс бизнеса, не цена API |
| [HLE-Diamond](https://lastexam.ai/blog/hle-diamond) | [CSV](../data/snapshots/hle_diamond_2026-12-29.csv) | Отдельно с инструментами и без |
| [Vals Index 2.3](https://www.vals.ai/benchmarks/vals_index) | [CSV](../data/snapshots/vals_index_2_3_2026-12-29.csv) | Сводный индекс, не отдельная задача |
| [Vals · effort](https://www.vals.ai/benchmarks/vals_index) | [CSV](../data/snapshots/vals_effort_2026-12-29.csv) | Проверять полноту покрытия режимов |
| [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models) | [CSV](../data/snapshots/artificial_analysis_2026-12-29.csv) | Версия индекса, тариф и fallback |

## [Правила, инструменты и память](../results/p0_benchmarks_2026-12-29.ru.md)

| Первоисточник | Данные | Что учитывать |
|---|---|---|
| [MysteryMechanism](https://www.vals.ai/benchmarks/mysterymechanism) | [CSV](../data/snapshots/mysterymechanism_2026-12-29.csv) | Поиск правил с бюджетом экспериментов |
| [SimpleBench MCQ](https://simple-bench.com/) | [CSV](../data/snapshots/simplebench_mcq_2026-12-29.csv) | AVG@5; цена одного прохода |
| [BFCL v4](https://gorilla.cs.berkeley.edu/leaderboard.html) | [CSV](../data/snapshots/bfcl_v4_2026-12-29.csv) | FC и Prompt отдельно |
| [τ²-bench](https://taubench.com/) | [CSV](../data/snapshots/tau2_core_2026-12-29.csv) | Три домена; pass^1 и pass^4 |
| [METR TH 1.1](https://metr.org/time-horizons/) | [CSV](../data/snapshots/metr_1_1_2026-12-29.csv) | Архив: минуты эксперта и интервалы |
| [LongMemEval V2](https://xiaowu0162.github.io/longmemeval-v2/) | [CSV](../data/snapshots/longmemeval_v2_2026-12-29.csv) | Память: система, размер истории и задержка |

## [Код, интерфейсы, поиск и пользовательские сессии](../results/p1_benchmarks_2026-12-29.ru.md)

| Первоисточник | Данные | Что учитывать |
|---|---|---|
| [SWE-rebench](https://swe-rebench.com/) | [CSV](../data/snapshots/swe_rebench_2026-12-29.csv) | Финальное окно, resolved и pass@3 |
| [OSWorld-Verified](https://osworld-v1.xlang.ai/) | [CSV](../data/snapshots/osworld_verified_2026-12-29.csv) | Таблица Verified, шаги и доступные действия |
| [OSWorld · заявки](https://osworld-v1.xlang.ai/) | [CSV](../data/snapshots/osworld_self_2026-12-29.csv) | Самоотчёты, не Verified |
| [OSWorld 2.x](https://osworld-v2.xlang.ai/) | [CSV](../data/snapshots/osworld_v2_2026-12-29.csv) | Версия, full/offline, binary/partial и official |
| [WebArena](https://webarena.dev/og/) | [CSV](../data/snapshots/webarena_2026-12-29.csv) | Браузерные системы и источник результата |
| [GAIA](https://huggingface.co/spaces/gaia-benchmark/leaderboard) | [CSV](../data/snapshots/gaia_visible_2026-12-29.csv) | Видимые заявки агентов, часто ансамбли |
| [BrowseComp-Plus](https://github.com/razor-ai/browsecomp-plus) | [CSV](../data/snapshots/browsecomp_plus_2026-12-29.csv) | Фиксированный корпус, поиск и судья |
| [Epoch AI · ECI](https://epoch.ai/eci) | [CSV](../data/snapshots/epoch_eci_2026-12-29.csv) | Составной индекс, интервалы, не проценты |
| [Arena · Agent](https://arena.ai/leaderboard/agent) | [CSV](../data/snapshots/arena_agent_2026-12-29.csv) | Пользовательские сессии: исход, общий индекс и медиана цены |
| [Arena · Coding](https://arena.ai/leaderboard/agent/code) | [CSV](../data/snapshots/arena_coding_2026-12-29.csv) | Подмножество сессий, не независимый повтор |

## [Браузер, виртуальная компания и код](../results/agent_environments_2026-12-29.ru.md)

| Первоисточник | Данные | Что учитывать |
|---|---|---|
| [WebArena-Infinity](https://webarena.dev/webarena-infinity/) | [CSV](../data/snapshots/webarena_infinity_2026-12-29.csv) | Текстовое и визуальное управление |
| [VisualWebArena](https://jykoh.com/vwa) | [CSV](../data/snapshots/visualwebarena_2026-12-29.csv) | Вид входа, разметка и автор заявки |
| [TheAgentCompany](https://the-agent-company.com/) | [CSV](../data/snapshots/the_agent_company_2026-12-29.csv) | Модель среды и частичный зачёт |
| [LongTail-SWE](https://longtail-swe.com/) | [CSV](../data/snapshots/longtail_swe_2026-12-29.csv) · [Языки](../data/snapshots/longtail_languages_2026-12-29.csv) | Pass@1, Pass@3 и All-3 |

## [Локальный ИИ на устройствах](local-ai/README.md)

[Рекомендации](../results/local_ai_2026-12-29.ru.md) · [Замеры Android](../data/snapshots/local_android_2026-12-29.csv) · [Модели GGUF](../data/snapshots/local_gguf_2026-12-29.csv). Отдельный протокол, без смешивания скорости с ARC.

[Движки и профили RAM](../results/mobile_runtime_2026-12-29.ru.md) · [AndroidWorld](https://github.com/google-research/android_world) · [CSV](../data/snapshots/androidworld_2026-12-29.csv)

[Пять рейтингов Android: 4, 6, 8, 12 и 16+ ГБ RAM](../results/local_ai_ram_2026-12-29.ru.md)

[OCR и голос: модели и сценарии](../results/local_ocr_voice_2026-12-29.ru.md) · [Neron Bench: предложение](../references/local-ai/neron-bench.ru.md)

## Дополнительные источники

- [Epoch AI](https://epoch.ai/benchmarks): каталог для поиска новых первичных тестов, не второй голос за ECI.
- [OSWorld-V2](https://github.com/xlang-ai/OSWorld-V2), [StartupBros](https://github.com/StartupBros-com/osworld-agent) и [openJiuwen](https://huggingface.co/datasets/pvougiou/osworld-v2.1-openjiuwen-cua-memory-deepseek-v4.1-flash-trajectories): протокол и две реализации, не три независимых прогона.

## Как пополнять

1. Сохранять полезные проекты даже без чисел: ссылка, задача, что ещё нужно проверить. Не подменять первоисточник зеркалом рейтинга.
2. Новый срез хранить отдельно как `data/snapshots/<project>_YYYY-MM-DD.csv`. В датированном отчёте записывать версию, дату источника, выборку, режим, оболочку, цену и знаменатель. Отделять самоотчёты от независимых измерений. Не публиковать закрытые задания и траектории.
3. Добавлять ссылки на снимок и отчёт сюда. Сохранять старые срезы. В рейтинги ARC переносить только данные ARC; внешние измерения использовать для проверки рекомендации, не суммировать индексы.
