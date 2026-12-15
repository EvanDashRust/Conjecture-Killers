"""DFS checks of the small anchored obstruction and the superincreasing control."""
from itertools import combinations, product


def adjacency(edges):
    graph = {}
    for a,b in edges:
        assert a != b and b not in graph.get(a, ())
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set()).add(a)
    return graph


def lengths(g, s, t):
    result = set()
    seen = {s}
    def visit(v):
        if v == t:
            result.add(len(seen)-1)
            return
        for w in g[v]-seen:
            seen.add(w)
            visit(w)
            seen.remove(w)
    visit(s)
    return result


def cycle_lengths(g):
    result = set()
    for v,neighbors in g.items():
        higher = {u: n-{v} for u,n in g.items() if u > v}
        higher = {u: n & higher.keys() for u,n in higher.items()}
        for a,b in combinations(neighbors & higher.keys(), 2):
            result.update(d+2 for d in lengths(higher,a,b))
    return result


def assert_2connected(g):
    for v in g:
        start = next(w for w in g if w != v)
        frontier = [start]
        seen = {start,v}
        while frontier:
            for u in g[frontier.pop()] - seen:
                seen.add(u)
                frontier.append(u)
        assert len(seen) == len(g)


def four_pole():
    edges = [(0,5),(0,6),(1,3),(1,6),(2,4),(2,5),(3,4),(3,6),(4,5),
             (7,8),(8,9),(7,9),(1,7),(2,10),(10,11),(11,12),(12,8),
             (10,13),(13,11)]
    g = adjacency(edges)
    assert_2connected(g)
    assert {v for v,n in g.items() if len(n) == 2} == {0,9,12,13}
    assert all(len(n) in (2,3) for n in g.values())
    routes = lengths(g,0,9)
    cycles = cycle_lengths(g)
    assert routes == set(range(4,14))
    assert cycles == {3,5,6,7,9,10,11,12,13,14}
    return routes,cycles


def sparse_chain():
    digits = (8,26)
    edges = []
    next_label = 0
    end = None
    for m in digits:
        a = next_label
        b = a+m+2
        c = b+m+2
        center = c+1
        if end is not None:
            edges.append((end,a))
        edges.extend((i,i+1) for i in range(a,c))
        edges.extend((center,x) for x in (a,b,c))
        end = c
        next_label = center+1
    g = adjacency(edges)
    chain = lengths(g,0,end)
    longest = max(chain)
    d = 1 << (longest+1).bit_length()
    prev = 0
    start = max(g)+1
    for i in range(start,start+d):
        edges.append((prev,i))
        prev = i
    edges.append((prev,end))
    g = adjacency(edges)
    assert_2connected(g)
    routes = lengths(g,prev,end)
    cycles = cycle_lengths(g)
    assert routes == {1} | {d+s for s in chain}
    assert chain == {longest-sum(loss) for loss in
                     product(*[(0,m,2*m+2) for m in digits])}
    assert min(b-a for a,b in zip(sorted(routes),sorted(routes)[1:])) == 8
    assert all(v & (v-1) for v in cycles)
    assert len(g) == 208
    return routes,cycles


if __name__ == "__main__":
    for case in (four_pole,sparse_chain):
        a,b = case()
        print(case.__name__, "paths",sorted(a),"cycles",sorted(b))
