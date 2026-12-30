"""Finite checks of split-site sampling and conflict deletion, without graph assumptions."""
from itertools import combinations, product
from random import Random
from fractions import Fraction as Q
rng = Random(6493)


def count_loads():
    systems = 0
    for _ in range(600):
        P = rng.randint(2, 18)
        A = rng.randint(1, 10)
        m = rng.randint(3, 330)
        records = [(rng.randrange(A), rng.sample(range(100), rng.randint(2, P+1)))
                   for j in range(m)]
        U = 4*A*(P+1)
        loads = [sum(v in path for _, path in records) for v in range(100)]
        by = {}
        for kind, path in records:
            c = max(path, key=loads.__getitem__)
            d = 1 << (loads[c].bit_length()-1)
            assert all(loads[v] < 2*d for v in path)
            by.setdefault((d, kind, c), []).append(path)
        assert 4*sum(len(paths) for (d, _, _), paths in by.items() if U*len(paths)<d) <= m
        for d in {k[0] for k in by}:
            visits = [0]*100
            total = 0
            for (e, _, c), paths in by.items():
                if e != d:
                    continue
                for path in paths:
                    i = path.index(c)
                    for x in path[:i+1]+path[i:]:
                        visits[x] += 1
                    total += 1
            assert max(visits) <= 4*d
            assert sum(t*(t-1)//2 for t in visits) <= 4*d*(P+2)*total
        systems += 1
    return systems


def exact_sampler():
    # A row gives its center, two labels, and the two leg interiors.
    r = [(0, 10, 20, [1, 2], [3]), (0, 11, 20, [4], [5, 6]),
         (7, 12, 20, [1], [4, 8]), (7, 10, 21, [9, 13], [5])]
    # Ordinary labels share a bit. Special labels have a bit per leg.
    legs = [(i, side, c, row[side+1], set(row[side+3]) | {c})
            for i, row in enumerate(r) for c in row[:1] for side in [0, 1]]
    event = {(i, side): ((i, side) if label >= 20 else (label, None))
             for i, side, _, label, _ in legs}
    events = list(set(event.values()))
    conflict = [(i, j) for i, j in combinations(range(len(legs)), 2)
                if legs[i][2] != legs[j][2] and legs[i][4] & legs[j][4]]
    for i, j in conflict:
        assert event[legs[i][:2]] != event[legs[j][:2]]
    n = exp = 0
    for bits in product([0, 1], repeat=len(events)):
        active = dict(zip(events, bits))
        selected = {i for i, l in enumerate(legs) if active[event[l[:2]]]}
        centers = {c for c in (0, 7) if {legs[i][1] for i in selected if legs[i][2] == c} == {0, 1}}
        n += 1
        exp += sum(i in selected and j in selected for i, j in conflict)
        for i, j in conflict:
            if i in selected and j in selected:
                centers.discard(legs[i][2])
        chosen = []
        for c in centers:
            for side in [0, 1]:
                chosen.append(next(legs[i] for i in selected if legs[i][1:3]==(side, c)))
        for a, b in combinations(chosen, 2):
            assert (a[4] & b[4]) == ({a[2]} if a[2]==b[2] else set())
        for i in range(0, len(chosen), 2):
            assert chosen[i][3] != chosen[i+1][3]
    assert exp*4 == len(conflict)*n
    return n, len(conflict)


def constants():
    checked = 0
    for P, U, j in product([1, 4, 10, 100, 5000], [1, 32, 128, 512, 10000], range(40)):
        d = 1 << j
        p = min(1, Q(U, d))
        theta = Q(1, 128*(P+2)*U**2)
        assert theta/4 - 8*(P+2)*d*d*p*p*theta*theta >= theta/8
        checked += 1
    return checked


if __name__ == "__main__":
    print("largest-load splitter instances", count_loads())
    print("exact outcomes and cross-center conflicts", *exact_sampler())
    print("sampling inequalities", constants())
