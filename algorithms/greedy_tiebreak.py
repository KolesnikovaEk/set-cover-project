import random

def choose_candidate(candidates: list[int], s: list[set], tie_break: str) -> int:
    if tie_break == "first":
        return min(candidates)
    if tie_break == "smallest":
        return min(candidates, key=lambda i: (len(s[i]), i))
    if tie_break == "largest":
        return max(candidates, key=lambda i: (len(s[i]), -i))
    raise ValueError("Неизвестный tie_break")


def solver(M: set, s:list[set], tie_break: str = 'first') -> list[set]:
    uncovered = M.copy()
    used = set([i for i in range(len(s))])
    chosen = []
    while uncovered and len(used) > 0:
        best_new_covered = 0
        candidates = []
        used_list = list(used)
        for i in range(len(used_list)):
            subset = s[used_list[i]]
            count_new_covered = 0
            for el in subset:
                if el in uncovered:
                    count_new_covered += 1
            if best_new_covered < count_new_covered:
                best_new_covered = count_new_covered
                candidates = [used_list[i]]
            elif count_new_covered == best_new_covered and count_new_covered > 0:
                candidates.append(used_list[i])
        if best_new_covered == 0:
            raise ValueError("Покрытия не существует")
        best_ind = choose_candidate(candidates, s, tie_break)
        chosen.append(best_ind)
        uncovered -= s[best_ind]
        used.remove(best_ind)
    if uncovered:
        raise ValueError("Покрытия не существует")
    return chosen

