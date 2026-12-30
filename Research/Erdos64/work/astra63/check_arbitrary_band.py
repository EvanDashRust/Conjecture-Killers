"""Finite controls on variable ancestry and cut arithmetic.
Small fixtures include short dyadics. Only the structural transfer is tested.
"""
from itertools import combinations
from random import Random
from check_absolute_polynomial_band import graph, endpoints, make_case, core


def prices(block, u, v):
    adj = graph(block)

    def follow(p):
        if p[-1] == v:
            yield len(p)-1
            return
        for w in adj[p[-1]]:
            if w not in p:
                yield from follow(p + (w,))
    return set(follow((u,)))


def labels(parts):
    occurrences = {}
    for _, block in parts:
        for v in endpoints(block):
            occurrences[v] = 1 + occurrences.get(v, 0)
    marked = {}
    for p, block in parts:
        ports = {x for x in endpoints(block) if occurrences[x] >= 2}
        assert len(ports) >= 2
        variable = any(len(prices(block, x, y)) > 1 for x, y in combinations(ports, 2))
        if len(ports) > 2:
            assert variable
        marked[frozenset(block)] = variable
    return marked


def check_ancestry():
    rng = Random(650)
    tested = variable = inexact_parent = refined = 0
    for i in range(140):
        G = make_case(7, i%2)
        initial, _ = core(G, set())
        before = labels(initial)
        cutoff = sorted(set().union(*(endpoints(g) for g in G)))
        for j in range(7):
            # Single-site cuts and simultaneous losses in different directions.
            cut = set(rng.sample(cutoff, 1+j//2))
            new, _ = core(G, cut)
            after = labels(new)
            for a, changed in after.items():
                ancestors = [b for b in before if a <= b]
                assert len(ancestors) == 1
                b, = ancestors
                assert not changed or before[b]
                refined += a != b
                tested += 1
                variable += changed
                inexact_parent += before[b] and not changed
    return tested, variable, inexact_parent, refined


def theta_deletion():
    # Parallel paths of equal price lose entire branches.
    tested = 0
    for w in range(3, 11):
        for b in range(2, 6):
            branches = [[0] + list(range(2+i*(w-1), 2+(i+1)*(w-1))) + [1] for i in range(b)]
            edges = {tuple(sorted((x,y))) for row in branches for x,y in zip(row, row[1:])}
            assert prices(edges, 0, 1) == {w}
            for k in range(1,b):
                rem = edges - {tuple(sorted((x,y))) for row in branches[:k]
                               for x,y in zip(row, row[1:])}
                assert prices(rem, 0, 1) == {w}
                tested += 1
    return tested


def cut_test():
    cases = 0
    for a in (20, 23, 77):
        for l in (3, 4, 10, 20, 32, 64, 1000):
            # Work on exponents only. Each phase has an initial slack factor
            # of 8 and per-round growth at most four times the stated ratio
            # on the budget including the two permanent error terms.
            d = l**a
            last = -d+4+(l*l+1)*(l**7+2)
            assert last <= -(d//2)
            assert d-l**(a+12) < -l**(a+6)
            assert -2*l**(a+6) > -l**(a+8)+1+l**7
            cases += 1
    return cases


if __name__ == "__main__":
    print("survivors, variable, lost variation, strict refinement", *check_ancestry())
    print("equal-price theta deletions", theta_deletion())
    print("round budget inequalities", cut_test())
