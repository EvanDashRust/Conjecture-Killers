"""Verify protected marker propagation and the sweep arithmetic."""

from collections import Counter
from itertools import product
from random import Random

import networkx as nx

from expander_cubic_checks import circle, cycle_edges, pair, update


def window_markers():
    rng, out = Random(755430), Counter()
    for _ in range(100):
        R = rng.randrange(24, 43)
        spine = list(range(9 * R + 1))
        graph = nx.path_graph(spine)
        next_id = len(spine)
        variants = []
        for i in range(3):
            a, b = 3 * R * i, 3 * R * (i + 1)
            center = rng.randrange(a + R, b - R)
            C = cycle_edges(spine[a:b + 1])
            marker = pair(a, b)
            active = pair(center, center + 1)
            bill = 0
            for j in range(3):
                u, v = active
                if j == 0:
                    # Meet the spine on more than the designated edge.
                    x, y = u - 1, v + 2
                    first = spine[x:y + 1]
                else:
                    x, y = u, v
                    first = [x, y]
                extra = list(range(next_id, next_id + len(first) + rng.randrange(3)))
                next_id += len(extra)
                graph.add_edges_from(zip([y] + extra, extra + [x]))
                D = cycle_edges(first + extra)
                active = pair(extra[0], extra[1])
                C = update(C, D, active, marker)
                bill += len(D)
                assert len(C) <= 3 * R + 1 + bill
                out["moves"] += 1
            # Replace one retained unit step by a new private two-edge path.
            x, y = active
            w = next_id
            next_id += 1
            graph.add_edges_from([(x, w), (w, y)])
            C2 = (C - {active}) | {pair(x, w), pair(w, y)}
            choices = []
            for state in (C, C2):
                graph2 = circle(state)
                graph2.remove_edge(a, b)
                row = nx.shortest_path(graph2, a, b)
                assert len(row) == len(state) and len(row) <= 4 * R + 1
                assert not (set(row) & (set(spine) - set(spine[a:b + 1])))
                labs = nx.multi_source_dijkstra_path_length(
                    graph, spine[a + R:b - R + 1], weight=None)
                assert all(labs[v] <= R/2 for v in row if v not in spine)
                choices.append(row)
            variants.append(choices)
        assert nx.shortest_path_length(graph, 0, len(spine)-1) == len(spine)-1
        prices = set()
        for options in product(*variants):
            route = [v for section in options for v in section[:-1]] + [len(spine)-1]
            assert nx.is_simple_path(graph, route)
            assert len(route) >= len(spine)
            prices.add(len(route)-len(spine))
            out["independent routes"] += 1
        assert max(prices)-min(prices) == len(prices)-1 == 3
        out["geodesic triples"] += 1
    print("Window markers", dict(out))


def sweeps():
    rng, out = Random(830034), Counter()
    for _ in range(3000):
        D = rng.randrange(25, 901)
        R = rng.randrange(1, D//12+1)
        eps = rng.randrange(1, 26)/100
        J = int(eps*D/(2*R))
        a = sum(rng.randrange(R) for _ in range(J))
        assert a + J <= eps*D
        first = D + rng.randint(R, D)
        current = first
        target = 1 << (first+a-1).bit_length()
        found = False
        while True:
            found |= current + a <= target <= current + a + J
            if current >= 2*first+eps*D:
                break
            current += rng.randint(1, J+1)
        assert found
        assert D//(3*R)-J+1 >= D/(12*R)
        out["dyadic sweeps"] += 1
        out["nontrivial interval"] += int(J > 0)
    print("Protected intervals", dict(out))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    window_markers()
    sweeps()
