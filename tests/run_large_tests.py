from time import perf_counter
import csv

from tests.tests import large_random_tests, is_cover
from algorithms.greedy_baseline import solver as greedy_baseline
from algorithms.greedy_tiebreak import solver as greedy_tiebreak
from algorithms.lp_bounded_frequency import solver as lp_bounded_frequency


def max_frequency(M, sets):
    f = 0
    for el in M:
        count = 0
        for subset in sets:
            if el in subset:
                count += 1
        f = max(f , count)
    return f


def avg(values):
    return sum(values) / len(values)


test_params = [
    (100, 100, 0.05),
    (100, 300, 0.05),
    (300, 300, 0.05),
    (300, 500, 0.05),
    (500, 500, 0.03),
    (500, 1000, 0.03),
]

count_tests_for_each = 200

raw_results = []
summary_results = []


for m_size, n_sets, p in test_params:
    tests = large_random_tests(
        count_tests=count_tests_for_each,
        m_size=m_size,
        n_sets=n_sets,
        p=p,
    )
    print(f"Большие тесты: |M| = {m_size}, число множеств = {n_sets}, p = {p}")

    for test_id, test in enumerate(tests):
        M = set(test["M"])
        sets = test["sets"]
        f = max_frequency(M, sets)

        start = perf_counter()
        greedy_ans = greedy_baseline(M, sets)
        greedy_time = perf_counter() - start
        greedy_ok = is_cover(M, sets, greedy_ans)

        start = perf_counter()
        smallest_ans = greedy_tiebreak(M, sets, tie_break="smallest")
        smallest_time = perf_counter() - start
        smallest_ok = is_cover(M, sets, smallest_ans)

        start = perf_counter()
        largest_ans = greedy_tiebreak(M, sets, tie_break="largest")
        largest_time = perf_counter() - start
        largest_ok = is_cover(M, sets, largest_ans)

        start = perf_counter()
        lp_ans = lp_bounded_frequency(M, sets, f)
        lp_time = perf_counter() - start
        lp_ok = is_cover(M, sets, lp_ans)

        raw_results.append({
            "m_size": m_size,
            "n_sets": n_sets,
            "p": p,
            "test_id": test_id,

            "greedy_size": len(greedy_ans),
            "greedy_time": greedy_time,
            "greedy_ok": greedy_ok,

            "smallest_size": len(smallest_ans),
            "smallest_time": smallest_time,
            "smallest_ok": smallest_ok,

            "largest_size": len(largest_ans),
            "largest_time": largest_time,
            "largest_ok": largest_ok,

            "lp_size": len(lp_ans),
            "lp_time": lp_time,
            "lp_ok": lp_ok,

            "f": f,
        })

    current = [
        r for r in raw_results
        if r["m_size"] == m_size and r["n_sets"] == n_sets and r["p"] == p
    ]

    avg_f = avg([r["f"] for r in current])

    avg_greedy_size = avg([r["greedy_size"] for r in current])
    avg_smallest_size = avg([r["smallest_size"] for r in current])
    avg_largest_size = avg([r["largest_size"] for r in current])
    avg_lp_size = avg([r["lp_size"] for r in current])

    avg_greedy_time = avg([r["greedy_time"] for r in current])
    avg_smallest_time = avg([r["smallest_time"] for r in current])
    avg_largest_time = avg([r["largest_time"] for r in current])
    avg_lp_time = avg([r["lp_time"] for r in current])

    greedy_ok_count = sum(r["greedy_ok"] for r in current)
    smallest_ok_count = sum(r["smallest_ok"] for r in current)
    largest_ok_count = sum(r["largest_ok"] for r in current)
    lp_ok_count = sum(r["lp_ok"] for r in current)

    summary_results.append({
        "m_size": m_size,
        "n_sets": n_sets,
        "p": p,
        "count_tests": len(current),
        "avg_f": avg_f,

        "greedy_ok_count": greedy_ok_count,
        "smallest_ok_count": smallest_ok_count,
        "largest_ok_count": largest_ok_count,
        "lp_ok_count": lp_ok_count,

        "greedy_avg_size": avg_greedy_size,
        "smallest_avg_size": avg_smallest_size,
        "largest_avg_size": avg_largest_size,
        "lp_avg_size": avg_lp_size,

        "greedy_avg_time": avg_greedy_time,
        "smallest_avg_time": avg_smallest_time,
        "largest_avg_time": avg_largest_time,
        "lp_avg_time": avg_lp_time,
    })

    print(f"Число тестов в наборе: {len(current)}")
    print(f"Среднее значение f (максимальной частоты элемента): {avg_f}")
    print()
    print("Корректность покрытий:")
    print(f"  greedy baseline      : {greedy_ok_count}/{len(current)}")
    print(f"  greedy smallest_set  : {smallest_ok_count}/{len(current)}")
    print(f"  greedy largest_set   : {largest_ok_count}/{len(current)}")
    print(f"  lp bounded frequency : {lp_ok_count}/{len(current)}")
    print()
    print("Средний размер найденного покрытия:")
    print(f"  greedy baseline      : {avg_greedy_size}")
    print(f"  greedy smallest_set  : {avg_smallest_size}")
    print(f"  greedy largest_set   : {avg_largest_size}")
    print(f"  lp bounded frequency : {avg_lp_size}")
    print()
    print("Среднее время работы:")
    print(f"  greedy baseline      : {avg_greedy_time} сек")
    print(f"  greedy smallest_set  : {avg_smallest_time} сек")
    print(f"  greedy largest_set   : {avg_largest_time} сек")
    print(f"  lp bounded frequency : {avg_lp_time} сек")
    print()


with open("data/large_tests_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=raw_results[0].keys())
    writer.writeheader()
    writer.writerows(raw_results)

with open("data/large_tests_summary.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=summary_results[0].keys())
    writer.writeheader()
    writer.writerows(summary_results)
