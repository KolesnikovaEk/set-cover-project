# Задача покрытия множества

Файл pdf: project.pdf

Ссылка на overleaf: https://www.overleaf.com/read/bzhkkcxqcfps#cba4a7

## Реализованные алгоритмы

1. `greedy_baseline`  
    Базовый жадный алгоритм для невзвешенной задачи.  
    На каждом шаге выбирает множество, покрывающее максимальное число ещё не покрытых элементов.

2. `greedy_tiebreak`  
    Модификация жадного алгоритма.  
    При равенстве можно использовать разные правила выбора:
    - `smallest`;
    - `largest`;
    - `first`.

3. `weighted_greedy`  
    Жадный алгоритм для взвешенной задачи.  
    На каждом шаге выбирает множество с минимальным отношением веса к числу новых покрываемых элементов.

4. `lp_bounded_frequency`  
    Алгоритм для случая ограниченной частоты элементов.  
    Сначала решается линейная релаксация задачи Set Cover, затем дробное решение округляется по правилу `x_i >= 1 / f`, где `f` — максимальная частота элемента.

5. `exact_solver`  (`exact_weighted`)
    Точный алгоритм полного перебора.  
    Используется только для маленьких входов.


## Структура проекта
```text
.
├── algorithms
│   ├── exact_solver.py
│   ├── exact_weighted.py
│   ├── greedy_baseline.py
│   ├── greedy_tiebreak.py
│   ├── lp_bounded_frequency.py
│   └── weighted_greedy.py
├── experiments
│   ├── graph_bounded_avg_ratio.py
│   ├── graph_bounded_boxplot.py
│   ├── graph_bounded_percent_exact.py
│   ├── graph_bounded_percent_exact_vary_f.py
│   ├── graph_bounded_percent_exact_vary_M.py
│   ├── graph_compare_time_long.py
│   ├── graph_compare_time.py
│   ├── graph_large_size.py
│   ├── graph_large_time.py
│   ├── graphs
│   ├── graph_small_avg_ratio.py
│   ├── graph_small_percent_exact.py
│   ├── graph_weighted_bounded_avg.py
│   ├── graph_weighted_bounded_percent_exact.py
│   ├── graph_weighted.py
│   ├── table_bounded_frequency_tests.py
│   ├── table_large_tests.py
│   ├── tables
│   └── table_small_tests.py
├── README.md
├── requirements.txt
└── tests
    ├── run_bounded_frequency_tests.py
    ├── run_bounded_frequency_vary_f.py
    ├── run_bounded_frequency_vary_M.py
    ├── run_compare_time_long.py
    ├── run_compare_time.py
    ├── run_edge_case_tests.py
    ├── run_large_tests.py
    ├── run_small_tests.py
    ├── run_weighted_tests.py
    ├── test_edge_cases.py
    └── tests.py
```

## Запуск

Все команды запускаются из корня проекта.

Запуск эксперимента:

```bash
python3 -m tests.run_large_tests
```

Построение графика/таблицы:

```bash
python3 experiments/graph_compare_time.py
```

Запуск тестов:

```bash
pytest
```
