from tests.tests import bounded_frequency_tests, is_cover
from time import perf_counter
import csv

from algorithms.greedy_baseline import solver as greedy_baseline
from algorithms.greedy_tiebreak import solver as greedy_tiebreak
from algorithms.exact_solver import solver as exact_solver
from algorithms.lp_bounded_frequency import solver as lp_bounded_frequency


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


def run_bounded_tests(test_params, raw_filename, summary_filename):
    raw_results = []
    summary_results = []
    count_tests_for_each = 200
    for m_size, n_sets, f in test_params:
        tests = bounded_frequency_tests(
            count_tests=count_tests_for_each,
            m_size=m_size,
            n_sets=n_sets,
            f=f,
        )

        good_cover_greedy = 0
        good_cover_smallest = 0
        good_cover_largest = 0
        good_cover_lp = 0
        good_cover_exact = 0

        same_as_exact_greedy = 0
        same_as_exact_smallest = 0
        same_as_exact_largest = 0
        same_as_exact_lp = 0

        worse_than_exact_greedy = 0
        worse_than_exact_smallest = 0
        worse_than_exact_largest = 0
        worse_than_exact_lp = 0

        greedy_relations = []
        smallest_relations = []
        largest_relations = []
        lp_relations = []

        greedy_times = []
        smallest_times = []
        largest_times = []
        lp_times = []
        exact_times = []

        real_f_values = []

        for test_id, test in enumerate(tests):
            M = set(test["M"])
            sets = test["sets"]

            current_f = real_max_frequency(M, sets)
            real_f_values.append(current_f)

            start = perf_counter()
            greedy_ans = greedy_baseline(M, sets)
            greedy_time = perf_counter() - start
            greedy_times.append(greedy_time)

            start = perf_counter()
            smallest_ans = greedy_tiebreak(M, sets, tie_break="smallest")
            smallest_time = perf_counter() - start
            smallest_times.append(smallest_time)

            start = perf_counter()
            largest_ans = greedy_tiebreak(M, sets, tie_break="largest")
            largest_time = perf_counter() - start
            largest_times.append(largest_time)

            start = perf_counter()
            lp_ans = lp_bounded_frequency(M, sets, current_f)
            lp_time = perf_counter() - start
            lp_times.append(lp_time)

            start = perf_counter()
            exact_ans = exact_solver(M, sets)
            exact_time = perf_counter() - start
            exact_times.append(exact_time)

            greedy_ok = is_cover(M, sets, greedy_ans)
            smallest_ok = is_cover(M, sets, smallest_ans)
            largest_ok = is_cover(M, sets, largest_ans)
            lp_ok = is_cover(M, sets, lp_ans)
            exact_ok = is_cover(M, sets, exact_ans)

            if greedy_ok:
                good_cover_greedy += 1
            if smallest_ok:
                good_cover_smallest += 1
            if largest_ok:
                good_cover_largest += 1
            if lp_ok:
                good_cover_lp += 1
            if exact_ok:
                good_cover_exact += 1

            greedy_size = len(greedy_ans)
            smallest_size = len(smallest_ans)
            largest_size = len(largest_ans)
            lp_size = len(lp_ans)
            exact_size = len(exact_ans)

            greedy_relation = greedy_size / exact_size
            smallest_relation = smallest_size / exact_size
            largest_relation = largest_size / exact_size
            lp_relation = lp_size / exact_size

            greedy_relations.append(greedy_relation)
            smallest_relations.append(smallest_relation)
            largest_relations.append(largest_relation)
            lp_relations.append(lp_relation)

            if greedy_size == exact_size:
                same_as_exact_greedy += 1
            else:
                worse_than_exact_greedy += 1

            if smallest_size == exact_size:
                same_as_exact_smallest += 1
            else:
                worse_than_exact_smallest += 1

            if largest_size == exact_size:
                same_as_exact_largest += 1
            else:
                worse_than_exact_largest += 1

            if lp_size == exact_size:
                same_as_exact_lp += 1
            else:
                worse_than_exact_lp += 1

            raw_results.append({
                "m_size": m_size,
                "n_sets": n_sets,
                "input_f": f,
                "test_id": test_id,
                "real_f": current_f,

                "greedy_size": greedy_size,
                "greedy_time": greedy_time,
                "greedy_ok": greedy_ok,
                "greedy_ratio": greedy_relation,

                "smallest_size": smallest_size,
                "smallest_time": smallest_time,
                "smallest_ok": smallest_ok,
                "smallest_ratio": smallest_relation,

                "largest_size": largest_size,
                "largest_time": largest_time,
                "largest_ok": largest_ok,
                "largest_ratio": largest_relation,

                "lp_size": lp_size,
                "lp_time": lp_time,
                "lp_ok": lp_ok,
                "lp_ratio": lp_relation,

                "exact_size": exact_size,
                "exact_time": exact_time,
                "exact_ok": exact_ok,
            })

        summary_results.append({
            "m_size": m_size,
            "n_sets": n_sets,
            "input_f": f,
            "count_tests": len(tests),
            "avg_real_f": average(real_f_values),

            "greedy_ok_count": good_cover_greedy,
            "smallest_ok_count": good_cover_smallest,
            "largest_ok_count": good_cover_largest,
            "lp_ok_count": good_cover_lp,
            "exact_ok_count": good_cover_exact,

            "greedy_equal_exact": same_as_exact_greedy,
            "smallest_equal_exact": same_as_exact_smallest,
            "largest_equal_exact": same_as_exact_largest,
            "lp_equal_exact": same_as_exact_lp,

            "greedy_worse_exact": worse_than_exact_greedy,
            "smallest_worse_exact": worse_than_exact_smallest,
            "largest_worse_exact": worse_than_exact_largest,
            "lp_worse_exact": worse_than_exact_lp,

            "greedy_avg_ratio": average(greedy_relations),
            "smallest_avg_ratio": average(smallest_relations),
            "largest_avg_ratio": average(largest_relations),
            "lp_avg_ratio": average(lp_relations),

            "greedy_max_ratio": max(greedy_relations),
            "smallest_max_ratio": max(smallest_relations),
            "largest_max_ratio": max(largest_relations),
            "lp_max_ratio": max(lp_relations),

            "greedy_avg_time": average(greedy_times),
            "smallest_avg_time": average(smallest_times),
            "largest_avg_time": average(largest_times),
            "lp_avg_time": average(lp_times),
            "exact_avg_time": average(exact_times),
        })

    with open(raw_filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=raw_results[0].keys())
        writer.writeheader()
        writer.writerows(raw_results)

    with open(summary_filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=summary_results[0].keys())
        writer.writeheader()
        writer.writerows(summary_results)


test_params = [
    (12, 10, 2),
    (12, 10, 3),
    (15, 12, 3),
    (15, 15, 4),
    (18, 15, 4),
]

run_bounded_tests(test_params, "data/bounded_frequency_raw.csv", "data/bounded_frequency_summary.csv")
