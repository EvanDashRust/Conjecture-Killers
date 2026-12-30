"""Finite arithmetic and path checks for station_price_gcd.md."""
from itertools import product
from math import gcd
from random import Random


def divisor(M):
    p = min(M)
    return gcd(2*p, *(b-p for b in M))


def menus():
    by_type = {}
    for mask in range(1,1<<10):
        M = {k+1 for k in range(10) if mask >> k & 1}
        g = divisor(M)
        for p in M:
            assert g == gcd(2*p, *(b-p for b in M))
            assert 2*gcd(*M)%g==0
            by_type.setdefault((g,p),[]).append(M)

    rng = Random(64)
    correct = 0
    for (g,p), group in by_type.items():
        for w in range(2,62,2):
            a,b = rng.randrange(1,50),rng.randrange(1,50)
            for odd in (False,True):
                A = a+b+p*odd
                base = A + 2*p*rng.randrange(2000)
                d0 = gcd(w,2*p)
                reached = {base%w}
                for _ in range(d0):
                    M = rng.choice(group)
                    reached = {(x+b-p)%w for x in reached for b in M}
                reached = {(x+2*j*p)%w for x in reached for j in range(w)}
                assert reached == {r for r in range(w)
                                   if (r-A)%gcd(g,w)==0}
                correct+=1
    print("nonempty menus, fixed and changing modulus tests", (1<<10)-1, correct)


def alternate():
    rng = Random(55)
    checks = 0
    for _ in range(3000):
        p = rng.randrange(1,200)
        a,b = rng.randrange(1,100),rng.randrange(1,100)
        Y = rng.sample(range(2,100),2)
        rid, extra = rng.choice([True, False]),rng.choice([True,False])
        x_left = 500
        x_right = rng.randrange(501,530)
        physical = [('h',0)]
        if extra:
            physical.append(('blue',-1))
        physical += [('x',i) for i in range(x_left,x_right+1)]
        sep = Y[1]-Y[0]
        physical += [('inside',i) for i in range(1,p)]
        s = 1 if sep>0 else -1
        physical += [('blue',i) for i in
                     range(2*p*Y[0], 2*p*Y[1]+s,s)]
        if rid:
            physical.append(('x',x_right+1))
        physical.append(('h',1))
        assert len(set(physical))==len(physical)
        assert (a+b+p+2*p*abs(sep))%(2*p)==(a+b+p)%(2*p)
        checks+=1
    print("opposite finishes with disjoint optional extra contacts",checks)


if __name__ == "__main__":
    assert __debug__
    menus()
    alternate()
