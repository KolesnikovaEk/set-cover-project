from tests.run_bounded_frequency_tests import run_bounded_tests


test_params = [
    (10, 15, 3),
    (30, 15, 3),
    (50, 15, 3),
    (70, 15, 3),
    (90, 15, 3),
]

run_bounded_tests(test_params, "data/bounded_frequency_vary_M_raw.csv", "data/bounded_frequency_vary_M_summary.csv")
