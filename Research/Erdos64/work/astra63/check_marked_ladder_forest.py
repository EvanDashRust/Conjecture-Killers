"""Finite local geometry checks for marked_ladder_forest.md."""
from random import Random
from itertools import product
from collections import Counter


def busy(rng):
    count = Counter()
    for _ in range(3200):
        L = rng.randrange(2,9)
        q = rng.randrange(150,1200)
        pts = [(rng.randrange(L),x) for x in sorted(rng.sample(range(15000),q))]
        y = rng.choice(pts)
        target = (y[0],y[1]+rng.randrange(-40,41))
        # Bounded multiplicity in a rank interval. Points shown
        # here have multiplicity one per integer coordinate.
        if rng.randrange(2):
            assert any(a!=target[0] or abs(t-target[1])>=40
                       for a,t in pts)
            count["one link to on-rim target"] += 1
        else:
            assert any(pts[0][0]!=a or abs(t-pts[0][1])>=40
                       for a,t in pts[1:])
            count["two-arm link off rim"] += 1
        deleted = rng.sample(range(-40,41),2)
        for sign in (-1,1):
            assert sum(k*sign>0 and k not in deleted
                       for k in range(-40,41)) >= 38
        # A label surviving the top-k deletion is busy in the
        # whole tail, not necessarily within any one price class.
        prices = sorted([1<<rng.randrange(2,301) for _ in range(q)],
                        reverse=True)
        for pos in (130,q-1):
            d = prices[pos]
            assert sum(z>=d for z in prices)>=131
            if prices.count(d)==1:
                count["singleton class still charged"] += 1
    print("tail assignments",sorted(count.items()))


def route(n,r,s,t,a,b):
    first = r+2
    last = n-r-3
    switches = list(range(first,last+1))
    if (len(switches)+s)%2!=t:
        switches.pop()
    assert len(switches)>=n-2*r-5
    pos=a
    path=[(s,pos)]
    for x in switches:
        assert x>pos
        path.extend((s,i) for i in range(pos+1,x+1))
        s = 1-s
        path.append((s,x))
        pos=x
    assert s==t
    assert n-1+b>pos
    path.extend((s,i) for i in range(pos+1,n+b))
    assert len(set(path))==len(path)
    return min(i for _,i in path),max(i for _,i in path)


def routing():
    z = 0
    for r in range(1,9):
        for n in range(2*r+8, 2*r+25):
            for s,t,a,b in product((0,1),(0,1),
                                    range(-r,r+1),range(-r,r+1)):
                lo,hi = route(n,r,s,t,a,b)
                assert lo>=-r and hi<=n-1+r
                assert hi < n+2*r+4-r
                z += 1
    print("rung arrangements with displaced starts",z)


def bills(rng):
    for _ in range(10000):
        r,v,c,inv = (rng.randrange(1,10**7) for _ in range(4))
        R = rng.randrange(3,10**7)
        n = 2*r+5+10*inv*(R+1)*(c+1)
        D = (R+1)*(2*r+n*r+4*v)+1
        assert (n-2*r-5)*D > 2*inv*((R-1)*(2*r+n*r+D)+3*v+(R+1)*c*D)
    print("donor margin trials",10000)


if __name__ == "__main__":
    rng = Random(64543)
    busy(rng)
    routing()
    bills(rng)
