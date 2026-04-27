import csv
from tests.tests import small_random_tests, is_cover
from algorithms.greedy_baseline import solver as greedy_baseline
from algorithms.greedy_tiebreak import solver as greedy_tiebreak
from algorithms.exact_solver import solver as exact_solver
from algorithms.lp_bounded_frequency import solver as lp_bounded_frequency


def max_frequency(M, sets):
    f = 0
    for el in M:
        count = 0
        for subset in sets:
            if el in subset:
                count += 1
        f = max(f, count)
    return f


def average(values):
    return sum(values) / len(values)


test_params = [
    (10, 8, 0.20),
    (12, 10, 0.25),
    (15, 12, 0.20),
    (15, 15, 0.15),
    (18, 15, 0.15),
]

count_tests_for_each = 200

raw_results = []
summary_results = []

for m_size, n_sets, p in test_params:
    tests = small_random_tests(
        count_tests=count_tests_for_each,
        m_size=m_size,
        n_sets=n_sets,
        p=p,
    )

    good_cover_greedy = 0
    good_cover_tiebreak_smallest = 0
    good_cover_tiebreak_largest = 0
    good_cover_lp = 0
    good_cover_exact = 0

    same_as_exact_greedy = 0
    same_as_exact_tiebreak_smallest = 0
    same_as_exact_tiebreak_largest = 0
    same_as_exact_lp = 0

    worse_than_exact_greedy = 0
    worse_than_exact_tiebreak_smallest = 0
    worse_than_exact_tiebreak_largest = 0
    worse_than_exact_lp = 0

    greedy_relations = []
    tiebreak_smallest_relations = []
    tiebreak_largest_relations = []
    lp_relations = []

    f_values = []

    for test_id, test in enumerate(tests):
        M = set(test["M"])
        sets = test["sets"]

        f = max_frequency(M, sets)
        f_values.append(f)

        greedy_ans = greedy_baseline(M, sets)
        tiebreak_smallest_ans = greedy_tiebreak(M, sets, tie_break="smallest")
        tiebreak_largest_ans = greedy_tiebreak(M, sets, tie_break="largest")
        lp_ans = lp_bounded_frequency(M, sets, f)
        exact_ans = exact_solver(M, sets)

        greedy_ok = is_cover(M, sets, greedy_ans)
        tiebreak_smallest_ok = is_cover(M, sets, tiebreak_smallest_ans)
        tiebreak_largest_ok = is_cover(M, sets, tiebreak_largest_ans)
        lp_ok = is_cover(M, sets, lp_ans)
        exact_ok = is_cover(M, sets, exact_ans)

        if greedy_ok:
            good_cover_greedy += 1
        if tiebreak_smallest_ok:
            good_cover_tiebreak_smallest += 1
        if tiebreak_largest_ok:
            good_cover_tiebreak_largest += 1
        if lp_ok:
            good_cover_lp += 1
        if exact_ok:
            good_cover_exact += 1

        greedy_size = len(greedy_ans)
        tiebreak_smallest_size = len(tiebreak_smallest_ans)
        tiebreak_largest_size = len(tiebreak_largest_ans)
        lp_size = len(lp_ans)
        exact_size = len(exact_ans)

        greedy_relation = greedy_size / exact_size
        tiebreak_smallest_relation = tiebreak_smallest_size / exact_size
        tiebreak_largest_relation = tiebreak_largest_size / exact_size
        lp_relation = lp_size / exact_size

        greedy_relations.append(greedy_relation)
        tiebreak_smallest_relations.append(tiebreak_smallest_relation)
        tiebreak_largest_relations.append(tiebreak_largest_relation)
        lp_relations.append(lp_relation)

        if greedy_size == exact_size:
            same_as_exact_greedy += 1
        else:
            worse_than_exact_greedy += 1

        if tiebreak_smallest_size == exact_size:
            same_as_exact_tiebreak_smallest += 1
        else:
            worse_than_exact_tiebreak_smallest += 1

        if tiebreak_largest_size == exact_size:
            same_as_exact_tiebreak_largest += 1
        else:
            worse_than_exact_tiebreak_largest += 1

        if lp_size == exact_size:
            same_as_exact_lp += 1
        else:
            worse_than_exact_lp += 1

        raw_results.append({
            "m_size": m_size,
            "n_sets": n_sets,
            "p": p,
            "test_id": test_id,
            "f": f,

            "greedy_size": greedy_size,
            "greedy_ok": greedy_ok,
            "greedy_ratio": greedy_relation,

            "smallest_size": tiebreak_smallest_size,
            "smallest_ok": tiebreak_smallest_ok,
            "smallest_ratio": tiebreak_smallest_relation,

            "largest_size": tiebreak_largest_size,
            "largest_ok": tiebreak_largest_ok,
            "largest_ratio": tiebreak_largest_relation,

            "lp_size": lp_size,
            "lp_ok": lp_ok,
            "lp_ratio": lp_relation,

            "exact_size": exact_size,
            "exact_ok": exact_ok,
        })
    
    summary_results.append({
        "m_size": m_size,
        "n_sets": n_sets,
        "p": p,
        "count_tests": len(tests),
        "avg_f": average(f_values),

        "greedy_ok": good_cover_greedy,
        "smallest_ok": good_cover_tiebreak_smallest,
        "largest_ok": good_cover_tiebreak_largest,
        "lp_ok": good_cover_lp,
        "exact_ok": good_cover_exact,

        "greedy_equal_exact": same_as_exact_greedy,
        "smallest_equal_exact": same_as_exact_tiebreak_smallest,
        "largest_equal_exact": same_as_exact_tiebreak_largest,
        "lp_equal_exact": same_as_exact_lp,

        "greedy_worse_exact": worse_than_exact_greedy,
        "smallest_worse_exact": worse_than_exact_tiebreak_smallest,
        "largest_worse_exact": worse_than_exact_tiebreak_largest,
        "lp_worse_exact": worse_than_exact_lp,

        "greedy_avg_ratio": average(greedy_relations),
        "smallest_avg_ratio": average(tiebreak_smallest_relations),
        "largest_avg_ratio": average(tiebreak_largest_relations),
        "lp_avg_ratio": average(lp_relations),

        "greedy_max_ratio": max(greedy_relations),
        "smallest_max_ratio": max(tiebreak_smallest_relations),
        "largest_max_ratio": max(tiebreak_largest_relations),
        "lp_max_ratio": max(lp_relations),
    })


with open("data/small_tests_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=raw_results[0].keys())
    writer.writeheader()
    writer.writerows(raw_results)

with open("data/small_tests_summary.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=summary_results[0].keys())
    writer.writeheader()
    writer.writerows(summary_results)
