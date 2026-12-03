"""Independent local collar and puncture checks; no graph census."""
from itertools import combinations_with_replacement, product


def graph(theta):
    edges = [(i, (i + 1) % 6) for i in range(6)]
    if theta:
        edges += [(1, 6), (6, 7), (7, 5)]
    g = {v: set() for edge in edges for v in edge}
    for i, j in edges:
        g[i].add(j)
        g[j].add(i)
    return g


def paths(g, v, t, barred=()):
    def dfs(s, seen, length):
        if s == t:
            return {length}
        return set().union(*(dfs(w, seen | {w}, length + 1) for w in g[s]-seen))
    return dfs(v, {v, *barred}, 0)


def local():
    for theta in (False, True):
        g = graph(theta)
        assert paths(g, 0, 3) == ({3, 6} if theta else {3})
        assert paths(g, 1, 3, [0, 5]) == {2}
        assert paths(g, 5, 3, [0, 1]) == {2}
        assert paths(g, 1, 5, [0]) == ({3, 4} if theta else {4})
        cycles = set()
        for i in g:
            for j in sorted(g[i]):
                if j < i:
                    continue
                g[i].remove(j)
                g[j].remove(i)
                cycles |= {d+1 for d in paths(g,i,j)}
                g[i].add(j)
                g[j].add(i)
        assert cycles == ({5,6,7} if theta else {6})


def hits(intervals):
    return any(max(4, 1 << (a-1).bit_length()) <= b for a,b in intervals)


def offset_sum(a, b, j):
    return [(x+u+j, y+v+j) for x,y in a for u,v in b]


def audit(k):
    a, c, b = 3*k//2, 5*k//2, 13*k-1
    donors = {"A": [(a,a), (3*k,4*k+2)], "B": [(c,c), (b,b), (15*k,16*k+2)]}
    for extra in range(13):
        assert not hits(offset_sum(donors["A"],donors["B"],2+extra))
    assert not hits([(a+3*k-16,a+4*k+2-16),
                     (c+b-16,c+b-16),
                     (c+15*k-16,c+16*k+2-16),
                     (28*k-21,29*k-19)])
    def menu(name, defects, short):
        if short:
            return [(3,4)]
        return [(x-defects,y-defects) for x,y in donors[name]]
    options = [(name, k, short) for name,k,short in product(donors,range(3),(True,False)) if k or not short]
    for name, defects, short in options:
        for cap in (0,1):
            assert hits(offset_sum(menu(name,defects,short),[(cap,cap)],0))
    for left,right in combinations_with_replacement(options,2):
        for j in (0,1,2):
            untouched_mixed_seam = left[0] != right[0] and not (left[1] or right[1]) and j == 2
            assert hits(offset_sum(menu(*left), menu(*right), j)) != untouched_mixed_seam


if __name__ == "__main__":
    local()
    for exponent in range(6, 101):
        audit(2**exponent)
    print("Literal collars and every matching of two selected port pairs pass, K=2^6 ... 2^100.")
