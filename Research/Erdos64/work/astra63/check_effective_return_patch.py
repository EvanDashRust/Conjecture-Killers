"""Bookkeeping checks for effective_return_patch.md, not its terminating search."""

from collections import Counter
from random import Random


rng = Random(641300)


def ball(graph, root, sites, radius):
    known, layer = {root}, {root}
    for _ in range(radius):
        layer = (set().union(*(graph[v] for v in layer)) & sites) - known
        known |= layer
        if not layer:
            break
    return known


def record(graph, center, second, radius, sites, decoration):
    own = ball(graph, center, sites, radius)
    assert second in own
    return center, second, tuple((v, decoration[v], tuple(sorted(graph[v] & own))) for v in sorted(own))


def histogram_tests():
    counts = Counter()
    for n in range(4, 15):
        for _ in range(35):
            g = [set() for _ in range(n)]
            for i in range(n):
                for j in rng.sample(range(i), rng.randint(0, min(i, 2))):
                    g[i].add(j)
                    g[j].add(i)
            degree = list(map(len, g))
            hist = Counter(degree)
            assert sum(j*c for j, c in hist.items()) <= 4*n
            for d in range(3, 9):
                sites = {x for x in range(n) if degree[x] <= d}
                assert (d+1)*(n-len(sites)) <= 4*n
                assert Counter(degree[x] for x in sites) == Counter({j: hist[j] for j in range(d+1)})
                decoration = {}
                for x in sites:
                    lost = len(g[x]-sites)
                    arm = 0 if not lost else 1
                    exceptional = (degree[x] < 3 or lost > 1)
                    if exceptional:
                        arm = 0
                    if not exceptional:
                        assert len(g[x] & sites) >= 2
                        assert len(g[x] & sites) > 2 or arm
                    decoration[x] = (degree[x], arm, exceptional)
                counts["tables"] += 1
                for radius in (1, 2, 3):
                    forward, backward = Counter(), Counter()
                    for x in sites:
                        local = ball(g, x, sites, 3*radius)
                        for y in ball(g, x, sites, radius):
                            forward[record(g, x, y, radius, local, decoration)] += 1
                            backward[record(g, y, x, radius, local, decoration)] += 1
                            counts["transports"] += 1
                    assert forward == backward
    return counts["tables"], counts["transports"]


def power(a, b):
    return (1 << (a-1).bit_length()) <= b


def flag_tests():
    tested = triggered = 0
    for b in range(1, 40):
        for _ in range(120):
            k = rng.randint(11*b, 80*b)
            cutoff = rng.randint(4*k, 20*k)
            # Correlate the four costs within a small neighborhood of a dyadic.
            target = 1 << (cutoff.bit_length()+1+rng.randrange(8))
            low = [rng.randint(target-k, target+k) for _ in range(4)]
            assert all(x > cutoff for x in low)
            ds = [rng.randint(1,b), rng.randint(1,b), rng.randint(10*b+1,k), rng.randint(10*b+1,k)]
            hits = []
            for (i,j), d in zip([(0,1),(2,3),(0,2),(1,3)], ds):
                hits.append(power(low[i]+low[j]+d, 2*low[i]+2*low[j]+2+d))
            assert any(hits)
            tested += 1
            triggered += not all(hits)
    return tested, triggered


def ledger():
    for k in range(1, 81):
        for ell in (1, 2, 10, 40, 400, 4000):
            for h, y in ((0,1),(1,0),(10,1),(1,100)):
                scale = h*ell**2+y
                b = k+2
                mixed = 8*b*(h+y)+2*(h+2*h*ell)*ell+3*y
                assert mixed <= 12*b*scale
                assert (k+1)*(2*h*ell+2*(k+2)*y+mixed) <= 50*(k+2)**2*scale
                assert 2*h*ell+2*y+24*scale <= 30*scale


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("histogram tables and ordered transport entries", *histogram_tests())
    print("clipped four-position tests and nonuniform hits", *flag_tests())
    ledger()
    print("projection budgets OK")
