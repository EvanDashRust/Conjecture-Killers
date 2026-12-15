"""22-site sharp prescribed-edge example, with physical spectrum and width checks."""
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path


def expand(g, v):
    n = len(g)
    sockets = (v, n, n + 1)
    near = sorted(g[v])
    for u in near:
        g[u].remove(v)
    for w, u in zip(sockets, near):
        g[w] = (set(sockets) - {w}) | {u}
        g[u].add(w)


def replay_width(g, order):
    h = {v: r.copy() for v, r in g.items()}
    assert set(order) == set(h) and len(order) == len(h)
    maximum = 0
    for u in order:
        near = h.pop(u)
        maximum = max(maximum, len(near))
        for v in near:
            h[v].discard(u)
            h[v].update(near - {v})
    assert maximum == 3


def short_cycles(g, length):
    """A 2k cycle is two internally disjoint k-paths between opposite vertices."""
    tours = set()
    for start in g:
        paths = [[start]]
        for _ in range(length // 2):
            paths = [p + [w] for p in paths for w in g[p[-1]] if w not in p]
        by_end = defaultdict(list)
        for p in paths:
            if start < p[-1]:
                by_end[p[-1]].append(p)
        for choices in by_end.values():
            for p, q in combinations(choices, 2):
                if set(p[1:-1]).isdisjoint(q[1:-1]):
                    tour = p + q[-2:0:-1]
                    a = tour.index(min(tour))
                    fwd = tour[a:] + tour[:a]
                    tours.add(tuple(min(fwd, [fwd[0]] + fwd[:0:-1])))
    return sorted(tours)


def check_cubic_three_connected(g):
    assert all(len(r) == 3 and v not in r and all(v in g[w] for w in r)
               for v, r in g.items())
    for pair in combinations(g, 2):
        alive = set(g) - set(pair)
        seen = {min(alive)}
        frontier = set(seen)
        while frontier:
            frontier = (alive & set.union(*(g[v] for v in frontier))) - seen
            seen.update(frontier)
        assert seen == alive


def three_sum_control(small):
    names = [(s, v) for s in range(2) for v in range(22) if v != 4]
    edges = [(names.index((s, u)), names.index((s, v))) for s in range(2)
             for u, v in small if 4 not in (u, v)]
    pairs = list(zip((1, 20, 21), (20, 1, 21)))
    edges += [(names.index((0, u)), names.index((1, v))) for u, v in pairs]
    graph = {v: set() for v in range(len(names))}
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)
    check_cubic_three_connected(graph)
    order = [0, 3, 4, 5, 6, 9, 10, 2, 11, 12, 13, 14, 7, 8, 1, 16, 18, 17,
             15, 19, 20, 21, 24, 25, 26, 27, 30, 31, 23, 32, 33, 34, 35, 28,
             29, 37, 39, 38, 22, 36, 40, 41]
    replay_width(graph, order)
    assert not short_cycles(graph, 4) and not short_cycles(graph, 8)
    cycles = short_cycles(graph, 16)
    assert cycles
    cycle_edges = [set(tuple(sorted((tour[i-1], v))) for i, v in enumerate(tour))
                   for tour in cycles]
    minimum = min(sum(tuple(sorted(e)) not in c for c in cycle_edges) for e in edges)
    assert minimum > 0
    data = dict(order=len(names), edges=sorted([min(u, v), max(u, v)] for u, v in edges),
                deleted_vertex_in_each_copy=4, cross_pairs_in_source_labels=pairs,
                width_three_elimination_order=order, C16=cycles[0])
    out = Path(__file__).with_name("partial3_sharp_42.json")
    out.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print("42-site double, 3-connectivity and width-three order checked")
    print("all C4/C8/C16 counts:", [0, 0, len(cycles)])
    print("minimum C16 count surviving a single edge deletion:", minimum)


def main():
    g = {u: set(range(4)) - {u} for u in range(4)}
    expanded = [1, 3, 5, 0, 5, 9, 4, 17, 4]
    for v in expanded:
        expand(g, v)
    check_cubic_three_connected(g)
    order = [0, 3, 4, 5, 6, 7, 10, 11, 2, 12, 13, 14, 15, 8, 9, 17,
             19, 18, 1, 16, 20, 21]
    replay_width(g, order)
    marked = [1, 4]
    assert 4 in g[1]
    short = {k: short_cycles(g, k) for k in (4, 8)}
    edges = sorted([v, w] for v in g for w in g[v] if v < w)
    g[1].remove(4)
    g[4].remove(1)
    assert not short_cycles(g, 4) and not short_cycles(g, 8)
    dyadic = short_cycles(g, 16)
    assert dyadic
    data = dict(order=len(g), edges=edges, marked_edge=marked,
                K4_triangle_expansions=expanded, width_three_elimination_order=order,
                all_C4_C8_before_deletion=short, C16_after_deletion=dyadic[0])
    output = Path(__file__).with_name("partial3_sharp_22.json")
    output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print("order", len(g), "edges", len(edges), "3-connectivity and width-three order checked")
    print("all C4/C8 counts before deletion", [len(short[k]) for k in (4, 8)])
    print("all C4/C8/C16 counts after deleting", marked, [0, 0, len(dyadic)])
    print("one C16:", list(dyadic[0]))
    three_sum_control(edges)


if __name__ == "__main__":
    main()
