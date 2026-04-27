from itertools import combinations

def is_cover(M: set, s: list[set]) -> bool:
    covered = set()
    for subset in s:
        covered |= subset
    return covered >= M


def cost_of_choice(choice: tuple[int], costs: list[float]) -> float:
    total = 0
    for i in choice:
        total += costs[i]
    return total


def solver(M: set, s: list[set], costs: list[float]) -> list[int]:
    best_choice = None
    best_cost = float("inf")
    for n in range(len(s) + 1):
        for comb in combinations(range(len(s)), n):
            chosen = [s[i] for i in comb]
            if is_cover(M, chosen):
                current_cost = cost_of_choice(comb, costs)
                if current_cost < best_cost:
                    best_cost = current_cost
                    best_choice = list(comb)
    if best_choice is None:
        raise ValueError("Покрытия не существует")
    return best_choice
