from itertools import combinations

def is_cover(M: set, s: list[set]) -> bool:
    covered = set()
    for subset in s:
        covered |= subset
    return covered >= M

def solver(M: set, s:list[set]) -> list[set]:
    for n in range(len(s) + 1):
        for comb in combinations(range(len(s)), n):
            chosen = [s[i] for i in comb]
            if is_cover(M, chosen):
                return list(comb)
    raise ValueError("Покрытия не существует")

