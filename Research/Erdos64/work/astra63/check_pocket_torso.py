"""Finite controls on the small sides in pocket_torso.md. Standard Python."""
from itertools import combinations
from random import Random

rng = Random(642651)


def components(adj, removed):
    todo = set(adj)-removed
    while todo:
        comp = {todo.pop()}
        stack = list(comp)
        while stack:
            x = stack.pop()
            new = todo & adj[x]
            stack.extend(new)
            todo -= new
            comp |= new
        yield frozenset(comp)


def neighbors(adj, s):
    return set().union(*(adj[v] for v in s))-set(s)


def test(graph):
    n = len(graph)
    parts = set()
    robust = set(graph)
    for size in range(3):
        for cuttuple in combinations(graph, size):
            cut = set(cuttuple)
            cs = list(components(graph, cut))
            if any(n < 2*len(c) for c in cs):
                for c in cs:
                    if 2*len(c) <= n:
                        robust -= c
                        parts.add(c)
            else:
                return None
    if any(4*len(c) > n for c in parts):
        return None
    largest = sorted([u for u in parts if not any(u < v for v in parts)],
                     key=lambda u: min(u))
    outside = set(graph)-set().union(*largest)
    assert robust == outside
    assert sum(map(len, largest))+len(robust) == n
    edges_to = {}
    for v, u in enumerate(largest):
        poles = neighbors(graph, u)
        assert 1 <= len(poles) <= 2 and poles <= outside
        for x in u:
            edges_to[x] = v
    k = set(range(n, n+rng.randint(1, 5)))
    g = {i: set(ns) for i, ns in graph.items()}
    for z in k:
        g[z] = {i for i in graph if rng.randrange(8) == 0}
        for i in g[z]:
            g[i].add(z)
    marked = {i for i in graph if rng.randrange(7) == 0} | {v for v in g if len(g[v]) < 3}
    for j in range(0, len(largest), 3):
        group = largest[j:j+3]
        union = set().union(*group)
        region = union | neighbors(graph, union) | k
        lost = {v for v in region if v in marked or not g[v] <= region}
        assert len(lost) <= len(union & marked)+2*len(group)+len(k)
    through = 0
    for _ in range(15):
        p = [rng.choice(sorted(graph))]
        while True:
            choices = sorted(graph[p[-1]]-set(p))
            if not choices:
                break
            p.append(rng.choice(choices))
        stations = [i for i, x in enumerate(p) if x in robust]
        seen = set()
        for l, r in zip(stations, stations[1:]):
            if r == l+1:
                continue
            used = {edges_to[x] for x in p[l+1:r]}
            assert len(used) == 1 and not used & seen
            seen |= used
            through += 1
    return len(largest), len(robust), through


valid = a = b = c = 0
for _ in range(1000):
    n = rng.randint(10, 24)
    p = rng.uniform(.14, .5)
    graph = {i: set() for i in range(n)}
    for x, y in combinations(range(n), 2):
        if rng.random() < p:
            graph[x].add(y)
            graph[y].add(x)
    if len(list(components(graph, set()))) > 1:
        continue
    result = test(graph)
    if result is not None:
        valid += 1
        a += result[0]
        b += result[1]
        c += result[2]
print("qualifying graphs", valid, "maximal sides", a, "robust sites", b,
      "through transitions", c)
