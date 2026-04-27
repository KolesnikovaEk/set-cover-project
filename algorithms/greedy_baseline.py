def solver(M: set, s:list[set]) -> list[set]:
    uncovered = M.copy()
    used = set([i for i in range(len(s))])
    chosen = []
    while uncovered and len(used) > 0:
        best_new_covered = 0
        best_ind = None
        used_list = list(used)
        for i in range(len(used_list)):
            subset = s[used_list[i]]
            count_new_covered = 0
            for el in subset:
                if el in uncovered:
                    count_new_covered += 1
            if best_new_covered < count_new_covered:
                best_new_covered = count_new_covered
                best_ind = used_list[i]
        if best_new_covered == 0:
            raise ValueError("Покрытия не существует")
        chosen.append(best_ind)
        uncovered -= s[best_ind]
        used.remove(best_ind)
    if uncovered:
        raise ValueError("Покрытия не существует")
    return chosen
