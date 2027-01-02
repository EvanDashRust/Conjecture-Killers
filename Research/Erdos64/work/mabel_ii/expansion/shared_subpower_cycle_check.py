"""Run python -B shared_subpower_cycle_check.py with NetworkX."""

from itertools import combinations
from math import isqrt
from random import Random
import networkx as nx

rng = Random(711007)


def prices():
    cases = 0
    for m in range(1000, 22000, 11):
        width = 5*isqrt(m)
        least = rng.randint(1, width)
        end = rng.randint(width+1, m)
        p = 1 << (end+least).bit_length()
        t = least
        while t < p-end:
            t += rng.randrange(1, 1+isqrt(t))
        assert p <= 2*(end+least)
        assert t <= 3*m and end-width <= p-t <= end
        cases += 1
    return cases


def intermediate():
    tested = 0
    for _ in range(1000):
        p = rng.randrange(10**8, 10**12)
        step = p
        while step > isqrt(p):
            arity = rng.randrange(2, 30)
            rest = step-rng.randint(0, 30)
            splits = sorted(rng.sample(range(1, rest), arity-1))
            children = [y-x for x, y in zip([0]+splits, splits+[rest])]
            step = max(children)
            tested += 1
        assert step*30 >= isqrt(p)-30
    return tested


def traversals():
    checks = 0
    for g in nx.graph_atlas_g()[::3]:
        if len(g) < 4 or not nx.is_biconnected(g):
            continue
        for x, y in combinations(g, 2):
            off = g.subgraph(set(g) - {x, y})
            pieces = list(nx.connected_components(off))
            if len(pieces) < 2:
                continue
            for A in pieces:
                choices = [h for h in nx.all_simple_paths(
                    g.subgraph(A | {x, y}), x, y) if len(h) >= 3]
                outside = list(nx.all_simple_paths(g.subgraph(set(g)-A), x, y))
                for q in choices:
                    for r in outside:
                        assert set(q) & set(r) == {x, y}
                        cycle = q + list(reversed(r[1:-1]))
                        assert len(cycle) == len(set(cycle))
                        assert len(cycle) == len(q)+len(r)-2
                        checks += 1
    return checks


if __name__ == "__main__":
    print("Exterior power placements", prices())
    print("Intermediate scale tree steps", intermediate())
    print("True opposite-side cycles", traversals())
