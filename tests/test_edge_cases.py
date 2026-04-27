import math

import pytest

from algorithms.greedy_baseline import solver as greedy_baseline
from algorithms.greedy_tiebreak import solver as greedy_tiebreak
from algorithms.exact_solver import solver as exact_solver
from algorithms.lp_bounded_frequency import solver as lp_bounded_frequency
from tests.tests import is_cover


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
    (
        "одно множество покрывает всё",
        {1, 2, 3, 4},
        [{1, 2, 3, 4}, {1}, {2}, {3}, {4}],
        1,
    ),
    (
        "каждый элемент покрывается отдельно",
        {1, 2, 3, 4},
        [{1}, {2}, {3}, {4}],
        4,
    ),
    (
        "дубликаты множеств",
        {1, 2, 3},
        [{1, 2}, {1, 2}, {2, 3}, {3}],
        2,
    ),
    (
        "greedy не оптимален",
        {1, 2, 3, 4, 5},
        [{1, 2, 3}, {2, 3, 4}, {1, 3, 5}],
        2,
    ),
    (
        "f = 1",
        {1, 2, 3},
        [{1}, {2}, {3}],
        3,
    ),
    (
        "tie-break может влиять",
        {1, 2, 3, 4, 5, 6},
        [{1, 2, 3}, {4, 5, 6}, {1, 4}, {2, 5}, {3, 6}],
        2,
    ),
]


@pytest.mark.parametrize("name,M,sets,exact_opt_size", edge_tests)
def test_exact_solver_on_edge_cases(name, M, sets, exact_opt_size):
    exact_ans = exact_solver(M, sets)
    assert is_cover(M, sets, exact_ans), name
    assert len(exact_ans) == exact_opt_size, name


@pytest.mark.parametrize("name,M,sets,exact_opt_size", edge_tests)
def test_greedy_algorithms_return_cover(name, M, sets, exact_opt_size):
    greedy_ans = greedy_baseline(M, sets)
    smallest_ans = greedy_tiebreak(M, sets, tie_break="smallest")
    largest_ans = greedy_tiebreak(M, sets, tie_break="largest")
    assert is_cover(M, sets, greedy_ans), name
    assert is_cover(M, sets, smallest_ans), name
    assert is_cover(M, sets, largest_ans), name


@pytest.mark.parametrize("name,M,sets,exact_opt_size", edge_tests)
def test_lp_bounded_frequency_returns_cover(name, M, sets, exact_opt_size):
    f = max_frequency(M, sets)
    lp_ans = lp_bounded_frequency(M, sets, f)
    assert is_cover(M, sets, lp_ans), name


@pytest.mark.parametrize("name,M,sets,exact_opt_size", edge_tests)
def test_lp_bounded_frequency_theoretical(name, M, sets, exact_opt_size):
    f = max_frequency(M, sets)
    lp_ans = lp_bounded_frequency(M, sets, f)
    assert len(lp_ans) <= f * exact_opt_size, name


@pytest.mark.parametrize("name,M,sets,exact_opt_size", edge_tests)
def test_greedy_logarithmic(name, M, sets, exact_opt_size):
    greedy_ans = greedy_baseline(M, sets)
    bound = (math.log(len(M)) + 1) * exact_opt_size
    assert len(greedy_ans) <= bound, name
