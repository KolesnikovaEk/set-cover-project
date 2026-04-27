def solver(M: set, s: list[set], costs: list[float]) -> list[int]:
    if len(s) != len(costs):
        raise ValueError("Число множеств и число стоимостей должны совпадать")
    uncovered = M.copy()
    used = set([i for i in range(len(s))])
    chosen = []
    while uncovered and len(used) > 0:
        best_ratio = float("inf")
        best_ind = None
        used_list = list(used)
        for i in range(len(used_list)):
            subset = s[used_list[i]]
            count_new_covered = 0
            for el in subset:
                if el in uncovered:
                    count_new_covered += 1
            if count_new_covered > 0:
                ratio = costs[used_list[i]] / count_new_covered
                if ratio < best_ratio:
                    best_ratio = ratio
                    best_ind = used_list[i]
        if best_ind is None:
            raise ValueError("Покрытия не существует")
        chosen.append(best_ind)
        uncovered -= s[best_ind]
        used.remove(best_ind)
    if uncovered:
        raise ValueError("Покрытия не существует")
    return chosen
