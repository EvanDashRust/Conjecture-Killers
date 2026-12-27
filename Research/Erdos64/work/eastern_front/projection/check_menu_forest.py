"""Replay the local menus and finite arithmetic of MenuForest.md."""
from itertools import combinations


def interval(low, high):
    return set(range(low, high + 1))


def prices(word, i, j):
    """The physical terminal edges are included, even for coincident contacts."""
    assert 1 <= i < j <= len(word)
    assert word[i-1] in "AD" and word[j-1] in "AD"
    owner = [k for k, c in enumerate(word, 1) if c in "DV"]
    formula = {2 + j - i}
    for p, q in combinations(owner, 2):
        if max(i, p) < min(j, q):
            formula.add(4 + abs(i - p) + abs(j - q))

    adjacency = [[] for _ in range(len(word) + 1)]
    for a, b in [(k, k+1) for k in range(1, len(word))] + [(0, k) for k in owner]:
        adjacency[a].append(b)
        adjacency[b].append(a)

    def dfs(a, seen):
        if a == j:
            yield len(seen) + 1
        else:
            for b in adjacency[a]:
                if b not in seen:
                    yield from dfs(b, seen | {b})

    assert formula == set(dfs(i, {i}))
    return formula


def add(*menus):
    result = {0}
    for menu in menus:
        result = {a + b for a in result for b in menu}
    return result


R = {3, 6, 7, 10}
P = {4, 6, 7, 10, 11, 14, 15, 18}
W = {4, 5, 6, 9, 10, 13, 14}
U = interval(5, 10)
Z = interval(3, 6)
shortcut = {4, 7, 8, 9, 10}
for menus, a, b in [
        ((R, W), 7, 17), ((P, P), 10, 22), ((P, W), 8, 25),
        ((W, W), 8, 20), ((R, R, P), 12, 32), ((R,) * 5, 21, 44)]:
    assert interval(a, b) <= add(*menus)
for menus in [(R, P), (R, R), (R,) * 3, (R,) * 4]:
    assert 16 in add(*menus)
print("Arithmetic inclusions checked")

paired = {
    "VAAVVAAV": ([(2, 3)], (6, 7)),
    "DAXVVAAV": ([(1, 2)], (6, 7)),
    "DAAVVAAV": ([(1, 2), (2, 3)], (6, 7)),
    "DAAVVXAD": ([(1, 2), (2, 3)], (7, 8)),
}
for word, (left, right) in paired.items():
    for pair in left + [right]:
        assert R <= prices(word, *pair)
    for i in sorted(set().union(*left)):
        for j in right:
            target = shortcut if word == "DAAVVXAD" and (i, j) == (1, 8) else interval(6, 8)
            assert target <= prices(word, i, j)
    print(word, "paired menus checked")

assert U <= prices("DAXVVAAV", 1, 6)
assert U <= prices("AAVVAXVD", 1, 5) | prices("AAVVAXVD", 2, 5)
for i in range(1, 6):
    assert interval(10-i, 14-i) <= prices("AAAAAVVAXVD", i, 8)
for i, j in [(1, 3), (2, 1), (3, 2)]:
    merged = set().union(*(prices("DAAD", *sorted((k, j))) for k in (i, i+1)))
    assert Z <= merged
print("Interval rows checked")

long_word = "DAAAVVAAVVXXVVAAD"
special = {(2, 4): P, (7, 8): R, (15, 16): R, (16, 17): R, (15, 17): W}
dyadic = {2**k for k in range(1, 7)}
for i, j in combinations([2, 4, 7, 8, 15, 16, 17], 2):
    menu = prices(long_word, i, j)
    if (i, j) not in [(15, 16), (16, 17)]:
        assert dyadic & menu
    if (i, j) in special:
        assert special[i, j] <= menu
    else:
        ordered = sorted(menu)
        assert interval(6, 13) <= menu or interval(7, 18) <= menu
        assert max(b-a for a, b in zip(ordered, ordered[1:])) <= 3
        assert max(menu) >= 2 * min(menu) + 4
    print(i, j, sorted(menu))

assert add(interval(6, 8), Z) == interval(9, 14)
bad = prices(long_word, 2, 3)
assert bad == {3, 7, 8, 11, 12, 15, 16, 19}
assert dyadic.isdisjoint(add(R, bad))
print("Both arithmetic obstructions checked")

extra_paired = {
    "AAVVAAVVAAD": ((5, 6), [(9, 10), (10, 11)]),
    "AVVAAVVAAVD": ((4, 5), [(8, 9)]),
    "AAAAAVVAAVVAAD": ((8, 9), [(12, 13), (13, 14)]),
}
for word, (left, options) in extra_paired.items():
    assert 8 in prices(word, *left)
    if len(options) == 1:
        assert 8 in prices(word, *options[0])
    else:
        assert 4 in prices(word, options[0][0], options[-1][1])
    for right in options:
        for pair in (left, right):
            assert R <= prices(word, *pair)
        for i in left:
            for j in right:
                menu = prices(word, i, j)
                assert interval(6, 8) <= menu or shortcut <= menu
    print(word, "extra paired menus checked")
assert R | {8} <= prices("DAAAVVAXVVAAVD", 11, 12)
Q = {3, 6, 7, 8, 11, 12}
assert Q <= prices("AVVAAVVAAAD", 4, 5)
for menu, a, b in [(R, 9, 19), (P, 9, 27), (W, 7, 22), (Q, 9, 20)]:
    assert interval(a, b) <= add(Q, menu)
print("Extra single pairs checked")
