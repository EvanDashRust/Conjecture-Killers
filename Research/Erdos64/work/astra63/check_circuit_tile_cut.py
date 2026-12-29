"""Finite graph controls for circuit_tile_cut.md. Standard Python."""
from functools import lru_cache
from itertools import combinations, product
from random import Random
rng = Random(64251)


def packing(masks):
    @lru_cache(None)
    def opt(i, used):
        if i == len(masks):
            return 0
        x = opt(i+1, used)
        if not masks[i] & used:
            x = max(x, 1 + opt(i+1, used | masks[i]))
        return x
    return opt(0, 0)


def cover(masks, n):
    if not masks:
        return 0
    for k in range(1, n+1):
        for c in combinations(range(n), k):
            x = sum(1 << i for i in c)
            if all(m & x for m in masks):
                return k
    raise AssertionError


def paths(edges, q, colors):
    # Ring vertices 0..q-1, ring edges omitted. Original vertex-simple paths.
    rings = set(range(q))
    adj = {}
    for i, (u,v) in enumerate(edges):
        adj.setdefault(u, []).append((v,i))
        adj.setdefault(v, []).append((u,i))
    def rec(x, y, seen, mask):
        if y != x and y in rings:
            if x < y and colors[x] != colors[y]:
                yield mask, sum(1 << u for u in seen)
            return
        for v,i in adj.get(y, ()):
            if v not in seen:
                yield from rec(x, v, seen | {v}, mask | (1 << i))
    return sorted(pair for x in rings for pair in rec(x, x, {x}, 0))


def line_paths(edges, q, colors):
    # Check the auxiliary representation. A simple path here may
    # correspond to a nonminimal connected set in the original graph.
    def starts(i):
        return [x for x in edges[i] if x < q]
    graph = [set() for e in edges]
    for i,j in combinations(range(len(edges)), 2):
        if any(x >= q and x in edges[j] for x in edges[i]):
            graph[i].add(j)
            graph[j].add(i)
    stack = [(i, 1 << i, colors[x])
             for i in range(len(edges)) for x in starts(i)]
    found = set()
    while stack:
        i, mask, c = stack.pop()
        if any(colors[x] != c for x in starts(i)):
            found.add(mask)
            continue
        for j in graph[i]:
            if mask >> j & 1 == 0:
                stack.append((j, mask | (1 << j), c))
    return found


def check_routing():
    trials = excess = sharp = 0
    for q in range(4,9):
        for _ in range(400):
            n = rng.randrange(q+1, q+5)
            p = rng.randrange(3, q+1)
            colors = [p*i//q for i in range(q)]
            choices = [(x,y) for x,y in combinations(range(n), 2)
                       if y>=q or y-x not in (1,q-1)]
            edges = rng.sample(choices, rng.randrange(1, min(10,len(choices))+1))
            family = paths(edges, q, colors)
            edge_paths = sorted({a for a,b in family})
            vertex_paths = sorted({b for a,b in family})
            aux = line_paths(edges, q, colors)
            assert set(edge_paths) <= aux
            for x in aux:
                assert any(m & x == m for m in edge_paths)
            a = packing(edge_paths)
            b = packing(vertex_paths)
            c = cover(edge_paths, len(edges))
            assert a <= c <= 2*a
            assert b <= cover(vertex_paths, n) <= 2*b
            if a > b:
                excess += 1
            if c == 2*a and a:
                sharp += 1
            trials += 1
    print("routing cases, edge-vertex separations, factor-two equality", trials, excess, sharp)
    assert excess > 0 and sharp > 0


def check_assembly():
    tests = hits = 0
    for _ in range(500):
        k = rng.randrange(3,7)
        geom = []
        for i in range(k):
            d = rng.randrange(2,9)
            b = rng.randrange(2*d+1, 3*d+3)
            geom.append((d,d+1,b))
        for mask in range(1 << k):
            possible = {0}
            lower = upper = 0
            for i,X in enumerate(geom):
                Y = X if mask >> i & 1 else X[:1]
                possible = {a+b for a in possible for b in Y}
                lower += min(Y)
                upper += max(Y)
            picks = [rng.choice(X) if mask >> i & 1 else X[0]
                     for i,X in enumerate(geom)]
            vertices = []
            for i,p in enumerate(picks):
                vertices += [i] + [(i,p,h) for h in range(1,p)]
            assert len(set(vertices)) == len(vertices) in possible
            assert min(possible) == lower and max(possible) == upper
            H = max(b for d,_,b in geom)
            loss = upper - lower
            start = lower
            for x in range(lower, upper+1):
                if x not in possible:
                    start = x+1
                else:
                    loss = min(loss, (start-lower)+(upper-x))
            assert loss <= H**2
            if upper - 2*lower >= 2*loss:
                assert any(not x & (x-1) for x in possible)
                hits += 1
            tests += 1
    print("tile families, interval hits", tests, hits)
    assert hits > 0


if __name__ == "__main__":
    check_routing()
    check_assembly()
