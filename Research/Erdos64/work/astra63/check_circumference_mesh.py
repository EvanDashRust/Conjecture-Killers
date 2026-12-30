"""Enumerate small weighted menus and check the two finite inferences.

Only positive independent path prices are modelled here. In particular no
menu in the test is assumed to have an ordinary graph realization.
"""
from itertools import combinations, product

from check_short_route_coverage import lists, edges


def gap(S):
    s = sorted(S)
    return max((y - x for x, y in zip(s, s[1:])), default=0)


def sums(X, Y):
    return {x + y for x in X for y in Y}


def check():
    cases = edges_covered = small = effective = hidden = 0
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            graph = [set() for _ in range(n)]
            used = []
            for j, (x, y) in enumerate(pairs):
                if mask & (1 << j):
                    graph[x].add(y)
                    graph[y].add(x)
                    used.append((x, y))
            routes = [edges(Q) for Q in lists(graph, 0, n-1)]
            if not routes:
                continue
            core = set.union(*routes)
            choices = ((1,), (2, 3), (1, 4, 6), (3,), (7, 8), (2, 12))
            for k in range(25):
                A = {e: choices[(mask + j*k + (j+1)**2 + k//4)
                                % len(choices)] for j, e in enumerate(used)}
                if k == 0:
                    A = {e: (1,) for e in used}
                d = [[0 if i == j else 100000 for j in range(n)] for i in range(n)]
                for (i, j), S in A.items():
                    d[i][j] = d[j][i] = min(S)
                for u, i, j in product(range(n), repeat=3):
                    d[i][j] = min(d[i][j], d[i][u] + d[u][j])
                L = max(map(max, d))
                if L >= 100000:
                    continue
                dmax = max(min(S) for S in A.values())
                J = max(gap(S) for S in A.values())
                prices = {}
                for Q in routes:
                    R = {0}
                    for e in Q:
                        R = sums(R, A[e])
                    prices[frozenset(Q)] = R
                menu = sorted(set.union(*prices.values()))
                B = max(min(S) for S in prices.values())
                cases += 1
                for a, b in zip(menu, menu[1:]):
                    g = b - a
                    if g <= J:
                        continue
                    low = [Q for Q, S in prices.items() if min(S) <= a]
                    assert all(max(prices[Q]) <= a for Q in low)
                    assert b <= B
                    W = set().union(*low)
                    if W != core:
                        hidden += 1
                        assert g <= 2*L + dmax
                    else:
                        edges_covered += 1
                        assert max(max(A[e]) for e in core) <= a
                    if g > 2 * L + dmax:
                        effective += 1
                    else:
                        small += 1
                    # Check (2) whenever the low union covers.
                    if W == core:
                        for h in range(3):
                            U = max(sum(sorted(max(A[e]) for e in Q)
                                        [:max(0, len(Q)-h)]) for Q in routes)
                            assert menu[-1] <= U + h*(B-g)
    print("Connected menus", cases, "covered gaps", edges_covered,
          "hidden edges at smaller gaps", hidden)
    print("Gaps above both thresholds", effective, "others above J", small)

    collections = [set(i+1 for i in range(7) if mask & (1 << i))
                   for mask in range(1, 128)]
    absorbs = 0
    for S, T in product(collections, repeat=2):
        J = max(gap(S), gap(T))
        for v in (0, 2):
            for r in (J, J+1):
                U = {x+v for x in sums(sums(S, T), range(1, r+2))}
                assert len(U) == max(U) - min(U) + 1
                if all(w & (w-1) for w in U):
                    assert (max(S)-2*min(S))+(max(T)-2*min(T)) < v+2-(r+1)
                absorbs += 1
    print("Interval absorptions", absorbs)


if __name__ == "__main__":
    assert __debug__
    check()
