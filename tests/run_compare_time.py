from tests.tests import bounded_frequency_tests
from time import perf_counter
import csv
import statistics

from algorithms.exact_solver import solver as exact_solver
from algorithms.lp_bounded_frequency import solver as lp_bounded_frequency
from algorithms.greedy_baseline import solver as greedy


def real_max_frequency(M: set, sets: list[set]) -> int:
    ans = 0
    for el in M:
        count = 0
        for subset in sets:
            if el in subset:
                count += 1
        ans = max(ans, count)
    return ans


def average(values):
    return sum(values) / len(values)


test_params = [
    (8, 8, 3),
    (10, 10, 3),
    (12, 12, 3),
    (14, 14, 3),
    (16, 16, 3),
    (18, 18, 3),
    (20, 20, 3),
    (22, 22, 3),
]

count_tests_for_each = 20

raw_results = []
summary_results = []

for m_size, n_sets, f in test_params:
    tests = bounded_frequency_tests(
        count_tests=count_tests_for_each,
        m_size=m_size,
        n_sets=n_sets,
        f=f,
    )

    greedy_times = []
    lp_times = []
    exact_times = []
    real_f_values = []

    for test_id, test in enumerate(tests):
        M = set(test["M"])
        sets = test["sets"]

        current_f = real_max_frequency(M, sets)
        real_f_values.append(current_f)

        start = perf_counter()
        greedy(M, sets)
        greedy_time = perf_counter() - start
        greedy_times.append(greedy_time)

        start = perf_counter()
        lp_bounded_frequency(M, sets, current_f)
        lp_time = perf_counter() - start
        lp_times.append(lp_time)

        start = perf_counter()
        exact_solver(M, sets)
        exact_time = perf_counter() - start
        exact_times.append(exact_time)

        raw_results.append({
            "m_size": m_size,
            "n_sets": n_sets,
            "input_f": f,
            "test_id": test_id,
            "real_f": current_f,
            "greedy_time": greedy_time,
            "lp_time": lp_time,
            "exact_time": exact_time,
        })

    summary_results.append({
        "m_size": m_size,
        "n_sets": n_sets,
        "input_f": f,
        "count_tests": len(tests),
        "avg_real_f": average(real_f_values),

        "greedy_avg_time": average(greedy_times),
        "greedy_median_time": statistics.median(greedy_times),
        "greedy_max_time": max(greedy_times),

        "lp_avg_time": average(lp_times),
        "lp_median_time": statistics.median(lp_times),
        "lp_max_time": max(lp_times),

        "exact_avg_time": average(exact_times),
        "exact_median_time": statistics.median(exact_times),
        "exact_max_time": max(exact_times),
    })

    print(f"|M|={m_size}, n={n_sets}, f={f}")
    print(f"  greedy avg time: {average(greedy_times):.6f}")
    print(f"  LP avg time    : {average(lp_times):.6f}")
    print(f"  exact avg time : {average(exact_times):.6f}")
    print()

with open("data/compare_time_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=raw_results[0].keys())
    writer.writeheader()
    writer.writerows(raw_results)

with open("data/compare_time_summary.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=summary_results[0].keys())
    writer.writeheader()
    writer.writerows(summary_results)
