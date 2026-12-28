"""The exterior-witness arithmetic of central_exit_gap.md.

The small constructive example uses a chain of triangles. Menu convolution
is exact because each end-to-end path uses distinct successive blocks.
"""
from collections import Counter
from itertools import product


def power_free(a, b):
    return b < (1 << (a-1).bit_length())


def endpoint_checks():
    stats = Counter()
    for j, r, k, c, w in product(range(5, 12), range(1, 12),
                                  range(1, 6), range(18), range(1, 14)):
        P = 1 << j
        a = P - r
        v = 2*r - k - c - 1
        if not P < a + c + w or w > v:
            continue
        lo, hi = a+c, 2*a+k+c
        assert power_free(lo+w, hi+w)
        next_y = v+a+k+2
        assert lo+next_y == 2*P+1
        assert hi+v == 2*P-1
        assert hi+v+1 == 2*P == lo+next_y-1
        for y in (v+1, (next_y+v)//2, next_y-1):
            assert lo <= 2*P-y <= hi
        stats["tested"] += 1
        stats["unattained_limit_allowed"] += w < v
    assert 2300*(50000-5970)*3 > 100000*(1192+597*3)
    print("Window checks", dict(sorted(stats.items())))


def seven():
    edges = [(6,0),(6,1),(6,2),(0,3),(1,4),(2,5),(3,4),(4,5),(5,3)]

    def paths(G, x, y, seen):
        if x == y:
            yield len(seen)
            return
        for u,v in G:
            if x in (u,v):
                w = u+v-x
                if w not in seen:
                    yield from paths(G, w, y, seen | {x})

    cycles = {d+1 for j,(u,v) in enumerate(edges)
              for d in paths(edges[:j]+edges[j+1:], u, v, set())}
    assert cycles == {3, 5, 6}
    through = set(paths(edges, 0, 1, set()))
    assert through == {2, 3, 4, 5, 6}
    return through


def short_exits():
    for j in range(5, 11):
        P = 1 << j
        a, k, c = P-5, 1, 6
        v = 2*P - 2*a - k - c - 1
        actual = {1, P}
        assert v == 2 and max(x for x in actual if x <= v) == 1
        assert min(x for x in actual if x > v) == v+a+k+2
        # In C_(P+1) the chosen consecutive exits are at positions 0,1.
        # A third site at 2 gives a via-third distance sum three.
        assert 1+2 > v
        assert power_free(P+1, P+1)
        link = {p+1 for p in seven()}
        for _ in range(a-3):
            link = {x+y for x in link for y in (1, 2)}
        assert link == set(range(a, 2*a+k+1))
        menu = {x+c for x in link}
        assert menu == set(range(a+c, 2*a+k+c+1))
        cycles = {3, 5, 6, P+1} | {x+y for x in menu for y in actual}
        assert all(z & (z-1) for z in cycles)
    print("Two-contact physical controls P=32..1024, w=1<v=2")


if __name__ == "__main__":
    assert __debug__
    endpoint_checks()
    short_exits()
