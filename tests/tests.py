import random


def generate_one_test(m_size=10, n_sets=10, p=0.3):
    sets = []
    M = list(range(m_size))
    for _ in range(n_sets):
        current_set = set()
        for x in M:
            if random.random() < p:
                current_set.add(x)
        if len(current_set) == 0:
            current_set.add(random.choice(M))
        sets.append(current_set)
    covered = set()
    for s in sets:
        covered |= s
    for x in M:
        if x not in covered:
            index = random.randint(0, n_sets - 1)
            sets[index].add(x)
    return {"M": M, "sets": sets}
    


def small_random_tests(count_tests=100, m_size=10, n_sets=10, p=0.3):
    tests = []
    for _ in range(count_tests):
        test = generate_one_test(m_size, n_sets, p)
        tests.append(test)
    return tests


def large_random_tests(count_tests=20, m_size=100, n_sets=100, p=0.05):
    tests = []
    for _ in range(count_tests):
        test = generate_one_test(m_size, n_sets, p)
        tests.append(test)
    return tests

def generate_bounded_frequency_test(m_size: int, n_sets: int, f: int) -> dict:
    M = list(range(m_size))
    sets = [set() for _ in range(n_sets)]
    for el in M: # выбираем множества в которые войдет элемент
        cnt = random.randint(1, min(f, n_sets))
        chosen_sets = random.sample(range(n_sets), cnt)
        for idx in chosen_sets:
            sets[idx].add(el)

    return {"M": M, "sets": sets}


def bounded_frequency_tests(count_tests: int, m_size: int, n_sets: int, f: int) -> list[dict]:
    tests = []
    for _ in range(count_tests):
        tests.append(generate_bounded_frequency_test(m_size, n_sets, f))
    return tests



def is_cover(M, sets, chosen_indexes):
    covered = set()
    for idx in chosen_indexes:
        covered |= sets[idx]
    return covered >= set(M)

