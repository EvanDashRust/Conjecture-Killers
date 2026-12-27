"""Independent topology controls with relaxed interior degrees.

Every coarse edge is expanded to a three-edge path. No physical cycle
can have power-of-two length. Use python -B check_vector_threshold.py.
"""
from collections import Counter
from itertools import combinations
from math import comb


def graph(vertices, edges):
    g = {v: set() for v in vertices}
    for a,b in edges:
        assert a != b and b not in g[a]
        g[a].add(b)
        g[b].add(a)
    return g


def expand(g):
    h = {v:set() for v in g}
    for a, neighbors in g.items():
        for b in sorted(neighbors):
            if b <= a:
                continue
            x = len(h)
            y = x + 1
            h[x], h[y] = {a,y}, {x,b}
            h[a].add(x)
            h[b].add(y)
    return h


def components(g, deleted):
    left = set(g) - set(deleted)
    while left:
        todo = [left.pop()]
        for u in todo:
            for v in g[u] & left:
                left.remove(v)
                todo.append(v)
        yield set(todo)


def three_connected(g):
    return len(g) >= 4 and all(len(list(components(g,d)))==1
                                for k in range(3) for d in combinations(g,k))


def robust_counts(g):
    # For k >= 4 no vertex of degree <3 can belong to a robust set.
    # The deletion test itself includes ALL vertices, also subdividers.
    candidates = {v for v in g if len(g[v]) >= 3}
    compatible = {v:candidates-{v} for v in candidates}
    for k in range(3):
        for removed in combinations(g,k):
            for part in components(g, removed):
                outside = candidates - part - set(removed)
                for u in candidates & part:
                    compatible[u].difference_update(outside)
    counts = Counter()
    def visit(available, size):
        if size >= 4:
            counts[size] += 1
        while available:
            u = available.pop()
            visit(available & compatible[u], size+1)
    visit(set(candidates),0)
    return counts


def check(h):
    b, r = 6, 9
    v, y, z = 6, 7, 8
    last = z+h
    common = list(combinations(range(b),2)) + [(v,0),(v,1)]
    exits = [(2,y),(3,z)]
    outer = [(v,y),(v,z)]
    old = graph(range(r),common+exits+outer+[(y,z)])
    assert three_connected(old)

    exterior = [(i,j) for i,j in combinations(range(y,last+1),2) if j-i<=2]
    exterior += [(last-3,last)]
    full_old = graph(range(last+1),common+exits+outer+exterior)
    full_new = graph(range(last+1),common+[(2,last),(3,last)]+outer+exterior)
    assert three_connected(graph(range(v,last+1),outer+exterior+[(v,last)]))
    assert three_connected(graph([*range(b),v,last],
                                 common+[(2,last),(3,last),(v,last)]))
    orig, changed = expand(full_old), expand(full_new)
    assert len(orig)==len(changed)
    assert [len(orig[u]) for u in [v,y,z,last]]==[4,4,5,3]
    assert [len(changed[u]) for u in [v,y,z,last]]==[4,3,4,5]
    assert len(list(components(orig,())))==1
    assert len(list(components(changed,())))==1
    before, after = robust_counts(orig), robust_counts(changed)
    for k in range(4,len(orig)+1):
        assert before[k]==comb(r,k)+(k==4)
        assert after[k]==comb(h+3,k)+comb(b+2,k)
    assert after[4]>before[4]
    differing = max(k for k in range(4,len(orig)+1) if before[k]!=after[k])
    assert (differing==r and before[r]>after[r]) if h<b else (
        differing==r-1 and before[r-1]<after[r-1])
    print(f'b={b} r={r} h={h} order={len(orig)} marked-low-sites={len(orig)-len(full_old)}')
    print('  before', [before[k] for k in (9,8,7,6,5,4)])
    print('  after ', [after[k] for k in (9,8,7,6,5,4)])


if __name__ == "__main__":
    for h in (5,6):
        check(h)
