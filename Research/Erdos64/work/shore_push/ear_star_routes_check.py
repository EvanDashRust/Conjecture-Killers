"""Check shared-foot star formulas and the unequal crossing-ear countermodel."""
from itertools import combinations, product
from collections import Counter
import json


def wire(graph, a, b, length):
    current = a
    for j in range(length):
        if j+1 == length:
            nxt = b
        else:
            nxt = len(graph)
            graph.append(set())
        graph[current].add(nxt)
        graph[nxt].add(current)
        current = nxt


def length_set(graph, source, target):
    stack = [(source, 1 << source, 0)]
    result = set()
    while stack:
        vertex, used, distance = stack.pop()
        if vertex == target:
            result.add(distance)
            continue
        for w in graph[vertex]:
            if not used & (1 << w):
                stack.append((w, used | (1 << w), distance+1))
    return result


def star_case(first, second, sites, r):
    n = sites[-1]+1
    graph = [set() for _ in range(n+2)]
    for a in range(n-1):
        wire(graph, a, a+1, 1)
    pairs = []
    for hub, feet in enumerate((first, second), n):
        for index in feet:
            wire(graph, hub, sites[index], r)
        pairs.append(list(combinations([sites[i] for i in feet], 2)))
    lengths = length_set(graph, 0, n-1)
    b = n-1
    assert b in lengths
    for options in pairs:
        for a, end in options:
            assert b-(end-a)+2*r in lengths
    crosses = joins = 0
    for p, q in product(*pairs):
        (a, u), (c, v) = sorted((p, q))
        if a < c <= u < v:
            assert b-(c+v-a-u)+4*r in lengths
            crosses += (c < u)
            joins += (c == u)
    return crosses, joins


def theta():
    graph = [set() for _ in range(16)]
    for i in range(15):
        wire(graph, i, i+1, 1)
    wire(graph, 0, 6, 4)
    wire(graph, 5, 15, 8)
    cycles = set()
    for v, adj in enumerate(graph):
        for w in tuple(adj):
            if v >= w:
                continue
            graph[v].remove(w)
            graph[w].remove(v)
            cycles.update(d+1 for d in length_set(graph, v, w))
            graph[v].add(w)
            graph[w].add(v)
    assert cycles == {10,18,26}
    paths = length_set(graph, 0, 15)
    assert paths == {13, 15}
    return {"cycles": sorted(cycles), "terminal_paths": sorted(paths)}


def main():
    counts = Counter()
    feet = [f for k in (2,3) for f in combinations(range(6), k)]
    for a, b in combinations(feet, 2):
        if len(set(a) & set(b)) > 1:
            continue
        for sites, length in product(([0,1,2,3,4,5], [0,2,3,6,7,10]), (1,2)):
            proper, touch = star_case(a, b, sites, length)
            counts["star_graphs"] += 1
            counts["strict_crossing_tests"] += proper
            counts["end_join_tests"] += touch
    print(json.dumps({"shared_foot_checks": dict(counts), "unequal_theta": theta()}, indent=2))


if __name__ == "__main__":
    main()
