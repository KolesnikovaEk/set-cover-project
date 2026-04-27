from tests.run_bounded_frequency_tests import run_bounded_tests


test_params = [
    (50, 15, 3),
    (50, 15, 4),
    (50, 15, 5),
    (50, 15, 7),
    (50, 15, 8),
    (50, 15, 10),
    (50, 15, 15),
    (50, 15, 17),
    (50, 15, 20),
    (50, 15, 25),
    (50, 15, 30),
    (50, 15, 33),
    (50, 15, 35),
    (50, 15, 40),
    (50, 15, 42),
    (50, 15, 43),
    (50, 15, 45),
    (50, 15, 46),
    (50, 15, 47)
]

run_bounded_tests(test_params, "data/bounded_frequency_vary_f_raw.csv", "data/bounded_frequency_vary_f_summary.csv")
