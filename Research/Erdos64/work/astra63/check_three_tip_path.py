"""Finite checks of the rank and crossing arguments in three_tip_path."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random

rng = Random(641054)
stats = Counter()


def check_rank(X, Y):
    """X has each label twice, Y once; use 0-based rankings."""
    order = {label: i for i, label in enumerate(Y)}
    seen, perm = set(), []
    for label in X:
        perm.append(2 * order[label] + int(label not in seen))
        seen.add(label)
    n = len(X)
    move = [u - i for i, u in enumerate(perm)]
    d = max(map(abs, move))
    assert d > 0
    assert all(X.index(a) + X[::-1].index(a) >= n - 2 * d for a in Y)
    if d not in move:
        X, Y = X[::-1], Y[::-1]
        perm = [n - 1 - x for x in reversed(perm)]
    a = next(i for i in range(n) if perm[i] == i + d)
    partners = {X[i] for i in range(a + 1, n) if perm[i] < perm[a]} - {X[a]}
    assert len(partners) >= (d - 1) / 2
    for p in partners:
        assert Y.index(p) < Y.index(X[a])
        first, last = X.index(p), n - 1 - X[::-1].index(p)
        assert last > a and (first > a or first < a < last)
        assert max(abs(v - a) for v in (first, last, 2 * Y.index(p), 2 * Y.index(p) + 1)) <= 4 * d + 1
    for p in Y:
        ranks = (X.index(p), n - 1 - X[::-1].index(p), 2 * Y.index(p), 2 * Y.index(p) + 1)
        assert max(ranks) - min(ranks) <= 2 * d + 1

    for _ in range(3):
        I = set(rng.sample(list(Y), rng.randint(1, len(Y))))
        subset = [p for p in perm if Y[p // 2] in I]
        new = {old: i for i, old in enumerate(sorted(subset))}
        assert max(abs(new[p] - i) for i, p in enumerate(subset)) <= 2 * d
    stats["paired rank systems"] += 1


def verify_center(perms):
    n = len(perms[0])

    def arc(k, left=None, right=None):
        order = perms[k]
        a = order.index(left) if left is not None else 0
        b = order.index(right) if right is not None else n - 1
        assert a <= b
        return [(k, r) for r in order[a:b + 1]]

    X, Y, Z = perms
    general = set(Z[1:-1])
    best = max((sum(perms[i].index(other) < perms[i].index(p)
                    and perms[j].index(other) < perms[j].index(p)
                    for other in general), i, j, p)
                for i, j in combinations(range(3), 2) for p in general)
    count, i, j, p = best
    assert 6 * count >= n - 3
    if (i, j) == (1, 2):
        i, j = 2, 1
    early = [a for a in perms[i]
             if a in general and perms[i].index(a) < perms[i].index(p)
             and perms[j].index(a) < perms[j].index(p)]
    if len(early) >= 2:
        a, b = early[:2]
        visited_i = arc(i, right=a) + [('c', a)]
        if perms[j].index(a) < perms[j].index(b):
            detour = arc(j, a, b)
        else:
            detour = arc(j, b, a)[::-1]
        visited_i += detour + [('c', b)] + arc(i, b, p)
    else:
        visited_i = arc(i, right=p)

    path = visited_i + [('c', p)] + arc(j, p)
    if (i, j) == (0, 1):
        other = arc(2)
        stats["first two rails"] += 1
    elif (i, j) == (0, 2):
        first = Z[0]
        other = arc(2, right=first) + [('c', first)] + arc(1, first)
        stats["low guard"] += 1
    else:
        last = Z[-1]
        other = arc(0, right=last) + [('c', last)] + arc(2, last)
        stats["high guard"] += 1
    assert len(set(path + other)) == len(path) + len(other)
    assert {path[0], other[0]} == {(0, X[0]), (2, Z[0])}
    assert {path[-1], other[-1]} == {(1, Y[-1]), (2, Z[-1])}


def all_pairs(bag, first=()):
    if not bag:
        yield first
        return
    for a in set(bag):
        j = bag.index(a)
        yield from all_pairs(bag[:j] + bag[j+1:], first + (a,))


for n in range(1, 5):
    Y = tuple(range(n))
    for X in all_pairs(Y * 2):
        check_rank(X, Y)
for _ in range(5000):
    n = rng.randint(5, 50)
    Z = list(range(n))
    first, last = Z[:], Z[:]
    rng.shuffle(first)
    rng.shuffle(last)
    check_rank(first + last, Z)
    verify_center([first, last, Z])
for key in sorted(stats):
    print(key, stats[key])
