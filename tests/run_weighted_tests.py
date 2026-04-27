from tests.tests import bounded_frequency_tests, is_cover
from time import perf_counter
import csv
import random

from algorithms.greedy_baseline import solver as greedy_baseline
from algorithms.weighted_greedy import solver as weighted_greedy
from algorithms.exact_weighted import solver as exact_weighted


def real_max_frequency(M: set, sets: list[set]) -> int:
    ans = 0
    for el in M:
        count = 0
        for subset in sets:
            if el in subset:
                count += 1
        ans = max(ans, count)
    return ans


def average(values: list[float]) -> float:
    return sum(values) / len(values)


def solution_cost(chosen: list[int], costs: list[float]) -> float:
    total = 0.0
    for i in chosen:
        total += costs[i]
    return total


def generate_costs(sets: list[set], rng: random.Random) -> list[float]:
    costs = []
    for subset in sets:
        cost = len(subset) + rng.randint(1, 5)
        costs.append(float(cost))
    return costs


test_params = [
    (12, 10, 2),
    (12, 10, 3),
    (15, 12, 3),
    (15, 15, 4),
    (18, 15, 4),
]

count_tests_for_each = 100

raw_results = []
summary_results = []

rng = random.Random(42)

for m_size, n_sets, f in test_params:
    tests = bounded_frequency_tests(
        count_tests=count_tests_for_each,
        m_size=m_size,
        n_sets=n_sets,
        f=f,
    )

    good_cover_unweighted_greedy = 0
    good_cover_weighted_greedy = 0
    good_cover_exact = 0

    same_cost_as_exact_unweighted_greedy = 0
    same_cost_as_exact_weighted_greedy = 0

    worse_than_exact_unweighted_greedy = 0
    worse_than_exact_weighted_greedy = 0

    unweighted_greedy_ratios = []
    weighted_greedy_ratios = []

    unweighted_greedy_times = []
    weighted_greedy_times = []
    exact_times = []

    real_f_values = []

    for test_id, test in enumerate(tests):
        M = set(test["M"])
        sets = test["sets"]

        current_f = real_max_frequency(M, sets)
        real_f_values.append(current_f)

        costs = generate_costs(sets, rng)

        start = perf_counter()
        unweighted_greedy_ans = greedy_baseline(M, sets)
        unweighted_greedy_time = perf_counter() - start
        unweighted_greedy_times.append(unweighted_greedy_time)

        start = perf_counter()
        weighted_greedy_ans = weighted_greedy(M, sets, costs)
        weighted_greedy_time = perf_counter() - start
        weighted_greedy_times.append(weighted_greedy_time)

        start = perf_counter()
        exact_ans = exact_weighted(M, sets, costs)
        exact_time = perf_counter() - start
        exact_times.append(exact_time)

        unweighted_greedy_ok = is_cover(M, sets, unweighted_greedy_ans)
        weighted_greedy_ok = is_cover(M, sets, weighted_greedy_ans)
        exact_ok = is_cover(M, sets, exact_ans)

        if unweighted_greedy_ok:
            good_cover_unweighted_greedy += 1
        if weighted_greedy_ok:
            good_cover_weighted_greedy += 1
        if exact_ok:
            good_cover_exact += 1

        unweighted_greedy_size = len(unweighted_greedy_ans)
        weighted_greedy_size = len(weighted_greedy_ans)
        exact_size = len(exact_ans)

        unweighted_greedy_cost = solution_cost(unweighted_greedy_ans, costs)
        weighted_greedy_cost = solution_cost(weighted_greedy_ans, costs)
        exact_cost = solution_cost(exact_ans, costs)

        unweighted_greedy_ratio = unweighted_greedy_cost / exact_cost
        weighted_greedy_ratio = weighted_greedy_cost / exact_cost

        unweighted_greedy_ratios.append(unweighted_greedy_ratio)
        weighted_greedy_ratios.append(weighted_greedy_ratio)

        if abs(unweighted_greedy_cost - exact_cost) < 1e-9:
            same_cost_as_exact_unweighted_greedy += 1
        else:
            worse_than_exact_unweighted_greedy += 1

        if abs(weighted_greedy_cost - exact_cost) < 1e-9:
            same_cost_as_exact_weighted_greedy += 1
        else:
            worse_than_exact_weighted_greedy += 1

        raw_results.append({
            "m_size": m_size,
            "n_sets": n_sets,
            "input_f": f,
            "test_id": test_id,
            "real_f": current_f,

            "unweighted_greedy_size": unweighted_greedy_size,
            "unweighted_greedy_cost": unweighted_greedy_cost,
            "unweighted_greedy_time": unweighted_greedy_time,
            "unweighted_greedy_ok": unweighted_greedy_ok,
            "unweighted_greedy_ratio": unweighted_greedy_ratio,

            "weighted_greedy_size": weighted_greedy_size,
            "weighted_greedy_cost": weighted_greedy_cost,
            "weighted_greedy_time": weighted_greedy_time,
            "weighted_greedy_ok": weighted_greedy_ok,
            "weighted_greedy_ratio": weighted_greedy_ratio,

            "exact_size": exact_size,
            "exact_cost": exact_cost,
            "exact_time": exact_time,
            "exact_ok": exact_ok,
        })

    summary_results.append({
        "m_size": m_size,
        "n_sets": n_sets,
        "input_f": f,
        "count_tests": len(tests),
        "avg_real_f": average(real_f_values),

        "unweighted_greedy_ok_count": good_cover_unweighted_greedy,
        "weighted_greedy_ok_count": good_cover_weighted_greedy,
        "exact_ok_count": good_cover_exact,

        "unweighted_greedy_equal_exact": same_cost_as_exact_unweighted_greedy,
        "weighted_greedy_equal_exact": same_cost_as_exact_weighted_greedy,

        "unweighted_greedy_worse_exact": worse_than_exact_unweighted_greedy,
        "weighted_greedy_worse_exact": worse_than_exact_weighted_greedy,

        "unweighted_greedy_avg_ratio": average(unweighted_greedy_ratios),
        "weighted_greedy_avg_ratio": average(weighted_greedy_ratios),

        "unweighted_greedy_max_ratio": max(unweighted_greedy_ratios),
        "weighted_greedy_max_ratio": max(weighted_greedy_ratios),

        "unweighted_greedy_avg_time": average(unweighted_greedy_times),
        "weighted_greedy_avg_time": average(weighted_greedy_times),
        "exact_avg_time": average(exact_times),
    })

with open("data/weighted_bounded_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=raw_results[0].keys())
    writer.writeheader()
    writer.writerows(raw_results)

with open("data/weighted_bounded_summary.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=summary_results[0].keys())
    writer.writeheader()
    writer.writerows(summary_results)
