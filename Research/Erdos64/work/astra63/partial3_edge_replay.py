"""Alternate partial-3-tree certificate: critical exclusions and edge-subset traces."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product


def atom(kind):
    if kind == "K4":
        return 4, list(combinations(range(4), 2))
    if kind == "K33":
        return 6, [(u, v) for u in range(3) for v in range(3, 6)]
    return 8, [(u, v) for u, v in combinations(range(8), 2)
               if (u ^ v).bit_count() == 1]


def triangle_graph(n, edges, tiles):
    verts = {}
    for u in range(n):
        near = sorted(y for x, y in edges if x == u)
        near += sorted(x for x, y in edges if y == u)
        for w in near:
            verts[u, w] = (u, w) if u in tiles else (u, -1)
    graph = {p: set() for p in verts.values()}
    links = [(verts[u, w], verts[w, u]) for u, w in edges]
    for u in tiles:
        links += list(combinations((val for (v, _), val in verts.items() if u == v), 2))
    for a, b in links:
        graph[a].add(b)
        graph[b].add(a)
    return graph


def width_at_most_three(graph):
    # The filled graph on any surviving set depends solely on eliminated
    # vertices: two survivors are adjacent if joined through eliminated sites.
    vs = sorted(graph)
    adj = [sum(1 << vs.index(v) for v in graph[u]) for u in vs]
    full = (1 << len(vs)) - 1

    @cache
    def eliminate(gone):
        if gone == full:
            return True
        for i, neighbors in enumerate(adj):
            if gone >> i & 1:
                continue
            touched = neighbors
            while True:
                grown = touched
                internal = touched & gone
                while internal:
                    bit = internal & -internal
                    grown |= adj[bit.bit_length() - 1]
                    internal ^= bit
                if grown == touched:
                    break
                touched = grown
            if (touched & ~(gone | (1 << i))).bit_count() <= 3:
                if eliminate(gone | (1 << i)):
                    return True
        return False

    return eliminate(0)


def circuits(n, edges):
    """Enumerate connected edge subsets of degree two on their support."""
    neighbors = [sorted(b if a == u else a for a, b in edges if u in (a, b))
                 for u in range(n)]
    traces = []
    for size in range(3, n + 1):
        for chunk in combinations(edges, size):
            incident = [set() for _ in range(n)]
            for a, b in chunk:
                incident[a].add(b)
                incident[b].add(a)
            support = [u for u, row in enumerate(incident) if row]
            if any(len(incident[u]) != 2 for u in support):
                continue
            reached = {support[0]}
            for _ in support:
                reached |= set.union(*(incident[u] for u in reached))
            if len(reached) != size:
                continue
            indexed = {u: neighbors[u].index((set(neighbors[u]) - incident[u]).pop())
                       for u in support}
            excluded = indexed.pop(0, None)
            cost = size if excluded is None else size - 2
            traces.append((excluded, cost, tuple(indexed.items())))
    return traces


states = [((0, 0),) * 3, ((1, 2),) * 3, ((2, 6), (2, 6), (3, 6)),
          ((3, 14), (3, 14), (5, 14))]
menus = [sorted(set(permutations(row))) for row in states]


def check(kind):
    n, edges = atom(kind)
    exclusions = {"K4": [range(4)], "K33": [(0, 3)], "Q3": [(0, 1), (0, 7)]}
    for core in exclusions[kind]:
        assert not width_at_most_three(triangle_graph(n, edges, core))
    print(kind, "critical expanded obstructions all exceed width three")
    traces = circuits(n, edges)
    for deep in (True, False):
        count = Counter()
        for flags in product((False, True), repeat=n-1):
            marked = [u for u, yes in enumerate((deep,) + flags) if yes]
            if kind == "K4":
                allowed = len(marked) < 4
            elif kind == "K33":
                allowed = len({u < 3 for u in marked}) < 2
            else:
                allowed = len({u.bit_count() % 2 for u in marked}) < 2
            if not allowed:
                continue
            options = [sum(menus[1:], []) if f else menus[0] for f in flags]
            for labels in product(*options):
                ends = [set() for _ in range(3)]
                for unused, k, visits in traces:
                    costs = [labels[u-1][port] for u, port in visits]
                    attainable = range(k + sum(a for a, _ in costs),
                                       k + sum(b for _, b in costs) + 1)
                    if unused is None:
                        if any(p in attainable for p in (4, 8, 16)):
                            count["cycle"] += 1
                            break
                    else:
                        ends[unused].update(attainable)
                else:
                    if not deep:
                        assert all({2, 6, 14} & e for e in ends)
                        count["each closing pair"] += 1
                        continue
                    for j in range(1, 4):
                        if any(all(set(range(a, b + 1)) <= e
                                   for (a, b), e in zip(perm, ends)) for perm in menus[j]):
                            count[f"state {j}"] += 1
                            break
                    else:
                        raise AssertionError((kind, marked, labels, ends))
        print(kind, "inside" if deep else "root", dict(count))


if __name__ == "__main__":
    for name in ("K4", "K33", "Q3"):
        check(name)
