"""Deterministic independent small controls for polynomial role propagation.

All simple graphs through six sites are included, with no reliance on
dyadic exclusion except in the explicit closing check.
"""

from itertools import combinations
from math import gcd


def bits(mask):
    while mask:
        b = mask & -mask
        mask ^= b
        yield b.bit_length()-1


def paths(adj, start, end):
    n = len(adj)
    ans = [[] for _ in range(n)]

    def visit(v, interior):
        for w in bits(adj[v] & ~(interior | (1<<start))):
            if w == end:
                ans[interior.bit_count()+1].append(interior)
            else:
                visit(w, interior | 1<<w)

    visit(start, 0)
    return ans


def small_graphs():
    count = tests = ok = closure = 0
    for n in range(3,7):
        edges = list(combinations(range(n),2))
        # By symmetry the three named sites can always be 0,1,2.
        x,y,z = 0,1,2
        for code in range(1<<len(edges)):
            adj = [0]*n
            for i in bits(code):
                a,b = edges[i]
                adj[a] |= 1<<b
                adj[b] |= 1<<a
            count += 1
            xs = paths(adj,x,z)
            ys = paths(adj,y,z)
            links = paths(adj,x,y)
            universe = [[i for i in range(1<<n) if not i & ((1<<v)|(1<<z))]
                        for v in [x,y]]
            blocked = [[[] for _ in range(n)] for _ in (x,y)]
            for v,spectra in enumerate([xs,ys]):
                for d,menu in enumerate(spectra):
                    blocked[v][d] = sorted(
                        (cut for cut in universe[v] if all(cut & p for p in menu)),
                        key=lambda cut: (cut.bit_count(),cut))
            huge = 1000
            cover = [[vs[0].bit_count() if vs else huge for vs in tbl] for tbl in blocked]
            for Q in (3,4,5,6,7,8):
                for k in range(1,min(n,Q)):
                    if cover[y][k] <= Q-k:
                        continue
                    for p in range(1,min(n,Q-k+1)):
                        a = p+k
                        for route in links[p]:
                            if route & (1<<z):
                                continue
                            tests += 1
                            cuts = blocked[x][a] if a<n else universe[x]
                            for cut in cuts:
                                if cut.bit_count() <= Q-a:
                                    assert cut & ((1<<y)|route)
                            if a<n and cover[x][a] > Q-a:
                                ok += 1
                # If k is robust at x and j+k<=Q, a second real path of
                # length j necessarily has a disjoint mate, except a doubled
                # single edge which is not a cycle.
                for k in range(1,min(n,Q)):
                    if cover[x][k] <= Q-k:
                        continue
                    for j in range(1,min(n,Q-k+1)):
                        if j+k not in (4,8):
                            continue
                        for route in xs[j]:
                            assert any(not route & p for p in xs[k])
                            closure += 1
        print("through order",n,"graphs",count,"implications",tests,
              "available conclusions",ok,"physical closures",closure)


def walk_horizon():
    # Compare an intentionally loose Frobenius upper bound plus the worst
    # fixed closing price and multiplicative recurrence gap with the horizon.
    for s in range(3,10001):
        q = (100*s)**12
        for h in (1,2,3,4,5,6,10,12):
            bound = h*(3*s*(s+2))**2 + 3*(s+2)
            assert 32*bound < q
    print("walk horizons, s=3..10000: passed")


def growth():
    # Rational comparison of all first-minimum exponents in the moving
    # threshold variant, for a mesh of real exponents.
    from fractions import Fraction as F
    for i in range(1,10000):
        nu=F(i,10000)
        sig=min(F(1,1000),(1-nu)/100)
        gamma=sig/10
        assert nu+83*sig<1-sig*gamma
        assert nu+166*gamma<1-2*gamma
        assert F(99,100)<1-2*gamma
        assert 2*gamma*300<1
    print("first-minimum exponents, 9999 rational cases: passed")


if __name__ == "__main__":
    small_graphs()
    walk_horizon()
    growth()
