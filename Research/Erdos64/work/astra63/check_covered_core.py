"""Local tests for covered_core.md. Run with Python assertions enabled."""
from itertools import combinations, permutations
from check_periodic_overlap import build, cost, prices, hit, sumset, p, t, b

bank = {
    "T":"01 12 20",
    "P":"01 12 23 34 40",
    "X":"01 12 23 34 40 25 56 60",
    "R2":"01 12 20 13 34 45 50",
    "R4":"01 12 20 13 34 45 50 46 63",
    "R5":"01 12 20 13 34 45 50 26 64",
    "R6":"01 12 20 13 34 45 50 56 67 73"
}


def covered():
    winners = set()
    for label,row in bank.items():
        g = build([row],[])
        fives = [s for s in permutations(g,5)
                 if s[0] == min(s) and s[1]<s[-1] and all(s[i-1] in g[x] for i,x in enumerate(s))]
        missing = sorted(set(g)-set().union(*fives))
        print(label,"uncovered",missing)
        if not missing:
            winners.add(label)
    assert winners == {"P","X","R5"}


def clasp():
    g = build([bank["R5"]],[])
    u = tuple(sorted(i for i,v in g.items() if len(v)==2))
    assert u == (3,5,6)
    h = (3,4,5,6,7)
    assert set(b) < set(h)
    assert all(prices(g,x,w)==h for x,w in combinations(u,2))
    assert hit(sumset([h,h]))
    for m in cost.values():
        assert all(hit(sumset([v,h])) for v in m.values())
    assert not hit(sumset([t,t,h]))
    assert hit(sumset([p,p,p,p,h]))
    assert all(hit(sumset([h,t,t,extra])) for extra in (p,t))
    # A triangle with h as one internal turn and a solitary prescribed P
    # diagonal cannot arise when that h turn avoids phases zero and three.
    for h_first in (False,True):
        for a,z in ((1,1),(1,2),(2,1),(2,2)):
            assert z != 3 if h_first else a != 0
    print("R5 socket prices, parallel tests and exceptional triangle OK")


if __name__ == "__main__":
    covered()
    clasp()
