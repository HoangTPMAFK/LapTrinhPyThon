from itertools import combinations

lst = [1, 2, 3, 4]
res = [list(combinations(lst, r)) for r in range(1, len(lst) + 1)]
res = [list(sublist) for g in res for sublist in g]
print(res)