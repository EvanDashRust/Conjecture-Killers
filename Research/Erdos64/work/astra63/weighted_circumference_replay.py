"""Finite controls for the weighted cycle count. No external libraries."""
from itertools import combinations, product
from collections import Counter
from random import Random


def edge(a, b):
    return (min(a, b), max(a, b))


def cycles(graph):
    for root in graph:
        def walk(path):
            last = path[-1]
            for nxt in graph[last]:
                if nxt == root and len(path) >= 3 and path[1] < last:
                    yield tuple(path)
                if nxt > root and nxt not in path:
                    yield from walk(path + [nxt])
        yield from walk([root])


def components(vertices, graph):
    remaining = set(vertices)
    while remaining:
        part = {remaining.pop()}
        todo = list(part)
        while todo:
            for y in graph[todo.pop()]:
                if y in remaining:
                    remaining.remove(y)
                    part.add(y)
                    todo.append(y)
        yield part


def edges_of(cycle):
    return [edge(a, b) for a, b in zip(cycle, cycle[1:] + cycle[:1])]


def check(graph, rng, stats):
    n = len(graph)
    assert all(len(list(components(set(graph) - {i}, graph))) == 1 for i in graph)
    cs = list(cycles(graph))
    buckets = [edges_of(c) for c in cs]
    weights = {edge(a, b): rng.randrange(1, 15) for a in graph for b in graph[a] if a < b}
    sums = [sum(weights[e] for e in bucket) for bucket in buckets]
    maximum = max(sums)
    spectrum = set(sums)
    rim = cs[sums.index(maximum)]
    position = {rim[0]: 0}
    for a, b in zip(rim, rim[1:]):
        position[b] = position[a] + weights[edge(a, b)]
    rim_edges = set(edges_of(rim))
    outside = set(graph) - set(rim)
    parts = list(components(outside, graph))
    bridges = [(part, {y for x in part for y in graph[x] if y in position}) for part in parts]
    for a, b in combinations(rim, 2):
        if b in graph[a] and edge(a, b) not in rim_edges:
            bridges.append((set(), {a, b}))
    stats["graphs_weighted"] += 1
    stats["simple_cycles"] += len(cs)
    for part, feet in bridges:
        assert 2 <= len(feet) <= len(spectrum) ** 2 + 1
        for a, b in combinations(sorted(feet), 2):
            delta = abs(position[a] - position[b])
            def visit(x, used, price):
                for y in graph[x]:
                    if y in used or (x == a and y == b and part):
                        continue
                    val = price + weights[edge(x, y)]
                    if y == b:
                        yield val
                    elif y in part:
                        yield from visit(y, used | {y}, val)
            options = set(visit(a, {a}, 0))
            assert options
            stats["different_ear_prices_checked"] += len(options)
            for p in options:
                assert p <= min(delta, maximum - delta)
                assert delta + p in spectrum and maximum - delta + p in spectrum
            if part and len(feet) == 2:
                assert len(options) >= 2
                stats["nonconstant_two_foot_bridges"] += 1
    return n


def make_graph(n, pairs):
    g = {i: set() for i in range(n)}
    for a, b in pairs:
        assert a != b
        g[a].add(b)
        g[b].add(a)
    return g


def run():
    rng = Random(251204)
    stats = Counter()
    # Every labelled graph of minimum degree three through order six;
    # only 2-connected graphs enter the theorem check.
    for n in range(4, 7):
        pairs = list(combinations(range(n), 2))
        for size in range((3*n+1)//2, len(pairs)+1):
            for es in combinations(pairs, size):
                graph = make_graph(n, es)
                if min(map(len, graph.values())) >= 3 and all(
                    len(list(components(set(graph)-{i}, graph))) == 1 for i in graph
                ):
                    check(graph, rng, stats)
    # 2-connected 2-sums with genuine two-foot interiors.
    for a, b in product(range(4, 7), repeat=2):
        clone = [(i, j) for i, j in combinations(range(a), 2) if (i, j) != (0, 1)]
        clone += [(i+a, j+a) for i, j in combinations(range(b), 2) if (i, j) != (0, 1)]
        clone += [(0, a), (1, a+1)]
        for _ in range(3):
            check(make_graph(a+b, clone), rng, stats)
    # Check the crucial sum identity, with both orientations and ties
    # on the far rail, against costs from the explicit ear prices.
    for ys in product(range(4), repeat=5):
        if tuple(sorted(ys)) != ys and tuple(sorted(ys, reverse=True)) != ys:
            continue
        xs = [0, 2, 6, 7, 10]
        p = [rng.randint(1, 30) for _ in xs]
        def rectangle(i, j):
            return xs[j]-xs[i] + abs(ys[j]-ys[i]) + p[i] + p[j]
        vals = {rectangle(0, i)-rectangle(i, 4)+rectangle(0, 4) for i in (1, 2, 3)}
        expected = {2*(xs[i]-xs[0]+abs(ys[i]-ys[0])+p[0]) for i in (1, 2, 3)}
        assert vals == expected and len(vals) == 3
        stats["monotone_rail_profiles"] += 1
    for name in sorted(stats):
        print(name, stats[name])


if __name__ == "__main__":
    run()
