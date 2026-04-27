
from pulp import LpProblem, LpVariable, lpSum, LpMinimize, LpStatus, PULP_CBC_CMD, value

eps = 1e-9

def check_input(M: set, s:list[set], k: int) -> None:
    for el in M:
        count = 0
        for subset in s:
            if el in subset:
                count += 1
        if count > k:
            raise ValueError(f"Элемент {el} входит в {count} > k множеств")
        if count == 0:
            raise ValueError(f"Элемент {el} не покрывается ни одним множеством")

def is_cover(M: set, s: list[set]) -> bool:
    covered = set()
    for subset in s:
        covered |= subset
    return covered >= M

def solver(M: set, s: list[set], k: int) -> list[int]:
    check_input(M, s, k)
    n = len(s)
    prob = LpProblem("SetCover_LP_BoundedFrequency", LpMinimize) #составляем задачу
    x = LpVariable.dicts("x", range(n), lowBound=0, upBound=1, cat="Continuous")
    prob += lpSum(x[i] for i in range(n)) #добавляем в задачу то, что хотим минимизировать сумму x_i
    for el in M:
        covering_sets = [i for i in range(n) if el in s[i]]
        prob += lpSum(x[i] for i in covering_sets) >= 1 #добавляем в задачу ограничения
    status = prob.solve(PULP_CBC_CMD(msg=False))
    if LpStatus[status] != "Optimal":
        raise ValueError("LP не решилась оптимально")
    chosen = [i for i in range(n) if value(x[i]) >= 1.0 / k - eps]
    covered = set()
    for i in chosen:
        covered |= s[i]
    uncovered = M - covered
    while uncovered:
        el = next(iter(uncovered))
        covering_sets = [i for i in range(n) if el in s[i]]
        best_i = max(covering_sets, key=lambda i: value(x[i]))
        if best_i not in chosen:
            chosen.append(best_i)
            covered |= s[best_i]
        uncovered = M - covered
    return chosen
