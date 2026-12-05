"""All simple, disjoint physical passages in the rotating eight-star cell."""

from itertools import combinations
from math import gcd
from rotating_physical_replay import actual_region
from rotating_level_transits import normalize


def run():
    graph, tips, _ = actual_region(4, 1)
    bits = {v: 1 << j for j, v in enumerate(graph)}
    routes = {}
    costs = {}
    for a, b in combinations(tips, 2):
        walks = []

        def visit(v, seen, length):
            if v == b:
                walks.append((seen, length))
                return
            for w in graph[v]:
                if seen & bits[w] or (w in tips and w != b):
                    continue
                visit(w, seen | bits[w], length + 1)

        visit(a, bits[a], 0)
        routes[a, b] = walks
        costs[normalize([(a[1:], b[1:])])] = {length for _, length in walks}
    for p, q in combinations(routes, 2):
        if len(set(p + q)) != 4:
            continue
        state = normalize([tuple(v[1:] for v in pair) for pair in (p, q)])
        costs[state] = {x + y for a, x in routes[p] for b, y in routes[q] if not (a & b)}
    for state, lengths in sorted(costs.items()):
        low = min(lengths)
        assert gcd(*(x - low for x in lengths)) == 2
        assert max(lengths) - low >= 22
        print(f"state={state}, totals={sorted(lengths)}")
    assert len(costs) == 9


if __name__ == "__main__":
    run()
