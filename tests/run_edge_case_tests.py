from tests.tests import is_cover
from algorithms.greedy_baseline import solver as greedy_baseline
from algorithms.greedy_tiebreak import solver as greedy_tiebreak
from algorithms.exact_solver import solver as exact_solver
from algorithms.lp_bounded_frequency import solver as lp_bounded_frequency
import csv


def max_frequency(M, sets):
    f = 0
    for el in M:
        count = 0
        for subset in sets:
            if el in subset:
                count += 1
        f = max(f, count)
    return f


edge_tests = [
    {
        "name": "одно множество покрывает всё",
        "M": {1, 2, 3, 4},
        "sets": [{1, 2, 3, 4}, {1}, {2}, {3}, {4}],
    },
    {
        "name": "каждый элемент покрывается отдельно",
        "M": {1, 2, 3, 4},
        "sets": [{1}, {2}, {3}, {4}],
    },
    {
        "name": "дубликаты множеств",
        "M": {1, 2, 3},
        "sets": [{1, 2}, {1, 2}, {2, 3}, {3}],
    },
    {
        "name": "greedy не оптимален",
        "M": {1, 2, 3, 4, 5},
        "sets": [{1, 2, 3}, {2, 3, 4}, {1, 3, 5}],
    },
    {
        "name": "f = 1",
        "M": {1, 2, 3},
        "sets": [{1}, {2}, {3}],
    },
    {
        "name": "tie-break может влиять",
        "M": {1, 2, 3, 4, 5, 6},
        "sets": [{1, 2, 3}, {4, 5, 6}, {1, 4}, {2, 5}, {3, 6}],
    },
]

results = []

for test in edge_tests:
    M = test["M"]
    sets = test["sets"]
    f = max_frequency(M, sets)

    greedy_ans = greedy_baseline(M, sets)
    smallest_ans = greedy_tiebreak(M, sets, tie_break="smallest")
    largest_ans = greedy_tiebreak(M, sets, tie_break="largest")
    lp_ans = lp_bounded_frequency(M, sets, f)
    exact_ans = exact_solver(M, sets)

    greedy_ok = is_cover(M, sets, greedy_ans)
    smallest_ok = is_cover(M, sets, smallest_ans)
    largest_ok = is_cover(M, sets, largest_ans)
    lp_ok = is_cover(M, sets, lp_ans)
    exact_ok = is_cover(M, sets, exact_ans)

    greedy_size = len(greedy_ans)
    smallest_size = len(smallest_ans)
    largest_size = len(largest_ans)
    lp_size = len(lp_ans)
    exact_size = len(exact_ans)

    print()
    print(f"Тест: {test['name']}")
    print(f"|M| = {len(M)}, число множеств = {len(sets)}, f = {f}")
    print()

    print("Корректность покрытий:")
    print(f"  greedy baseline      : {'да' if greedy_ok else 'нет'}")
    print(f"  greedy smallest_set  : {'да' if smallest_ok else 'нет'}")
    print(f"  greedy largest_set   : {'да' if largest_ok else 'нет'}")
    print(f"  lp bounded frequency : {'да' if lp_ok else 'нет'}")
    print(f"  exact                : {'да' if exact_ok else 'нет'}")
    print()

    print("Размер найденного покрытия:")
    print(f"  greedy baseline      : {greedy_size}")
    print(f"  greedy smallest_set  : {smallest_size}")
    print(f"  greedy largest_set   : {largest_size}")
    print(f"  lp bounded frequency : {lp_size}")
    print(f"  exact                : {exact_size}")
    print()

    print("Отношение размера решения к exact:")
    print(f"  greedy baseline      : {greedy_size / exact_size:.4f}")
    print(f"  greedy smallest_set  : {smallest_size / exact_size:.4f}")
    print(f"  greedy largest_set   : {largest_size / exact_size:.4f}")
    print(f"  lp bounded frequency : {lp_size / exact_size:.4f}")
    print()

    print("Выбранные множества (индексы):")
    print(f"  greedy baseline      : {greedy_ans}")
    print(f"  greedy smallest_set  : {smallest_ans}")
    print(f"  greedy largest_set   : {largest_ans}")
    print(f"  lp bounded frequency : {lp_ans}")
    print(f"  exact                : {exact_ans}")

    results.append({
        "name": test["name"],
        "m_size": len(M),
        "n_sets": len(sets),
        "f": f,

        "greedy_ok": greedy_ok,
        "smallest_ok": smallest_ok,
        "largest_ok": largest_ok,
        "lp_ok": lp_ok,
        "exact_ok": exact_ok,

        "greedy_size": greedy_size,
        "smallest_size": smallest_size,
        "largest_size": largest_size,
        "lp_size": lp_size,
        "exact_size": exact_size,

        "greedy_ratio": greedy_size / exact_size,
        "smallest_ratio": smallest_size / exact_size,
        "largest_ratio": largest_size / exact_size,
        "lp_ratio": lp_size / exact_size,

        "greedy_ans": str(greedy_ans),
        "smallest_ans": str(smallest_ans),
        "largest_ans": str(largest_ans),
        "lp_ans": str(lp_ans),
        "exact_ans": str(exact_ans),
    })

with open("data/edge_case_results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)
