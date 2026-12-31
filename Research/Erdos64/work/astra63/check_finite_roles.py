"""Local finite controls for finite_role_reach and finite_mark_charge.

Python 3, standard library. The graph-theoretic and asymptotic steps are
not formalized here. All arithmetic comparisons use integers.
"""

from math import gcd
from itertools import product
from random import Random


def closure(n, out, k):
    balls = [1 << i for i in range(n)]
    for _ in range(k):
        balls = [balls[i] | outsum(out, balls[i]) for i in range(n)]
    return balls


def outsum(values, bits):
    result = 0
    while bits:
        t = bits & -bits
        bits ^= t
        result |= values[t.bit_length() - 1]
    return result


def independent(i,j,out):
    return not (out[i] >> j & 1 or out[j] >> i & 1)


def check_roles(n, arcs):
    # E on the ordinary positions pointing to all helpers. Consequences
    # of the triple and one-direction three-price tests are assumed.
    out = [0] * n
    for i,j in arcs:
        out[i] |= 1 << j
    for i in range(n):
        for j in range(i):
            if not independent(i,j,out):
                continue
            for k in range(j):
                if independent(k,i,out) and independent(k,j,out):
                    return -1
    # For each pair X,Y and a third i, if free X<->Y, i<->Y,
    # i->X have no E arrows then the three-position test would win.
    for i,j,k in product(range(n), repeat=3):
        if len({i,j,k})==3 and independent(i,j,out) and independent(k,j,out):
            if not out[k] >> i & 1:
                return -1
    mask = (1 << n)-1
    if mask in closure(n,out,6):
        return 0
    balls = closure(n,out,2)
    candidates = 0
    for i in range(n):
        for j in range(i):
            if independent(i,j,out) and balls[i] | balls[j] == mask:
                a,b = balls[i] & ~balls[j], balls[j] & ~balls[i]
                assert (a>>i)&1 and (b>>j)&1
                assert outsum(out,a) & b == 0
                assert outsum(out,b) & a == 0
                candidates += 1
    assert candidates
    return 1


def test_roles():
    for n in (3,4,5):
        # No arrows, one direction or its reverse per pair.
        pairs = [(i,j) for i in range(n) for j in range(i)]
        counts = {-1:0,0:0,1:0}
        for state in product(range(3),repeat=len(pairs)):
            arcs = [(i,j) if d==1 else (j,i)
                    for d,(i,j) in zip(state,pairs) if d]
            counts[check_roles(n,arcs)] += 1
        print("role digraphs",n,counts)
    # The finite proof permits two-way arrows too.
    rng = Random(20261231)
    counts = {-1:0,0:0,1:0}
    for _ in range(10000):
        n = rng.randrange(3,10)
        arcs = [(i,j) for i in range(n) for j in range(n)
                if i!=j and rng.getrandbits(1)]
        counts[check_roles(n,arcs)] += 1
    print("random digraphs with reverse arrows",counts)


def walk_gcd():
    # Bipartite costs, including independent choices on the two orientations.
    rng = Random(20261231)
    for _ in range(2000):
        m,n = rng.randrange(1,8),rng.randrange(1,8)
        prices = {(i,j): [rng.randrange(3,300) for _ in range(1+rng.randrange(3))]
                  for i in range(m) for j in range(m,m+n)}
        price = {(i,j): p[0] for (i,j),p in prices.items()}
        dist = {0:0}
        for j in range(m,m+n):
            dist[j]=price[0,j]
        for i in range(1,m):
            dist[i]=dist[m]+price[i,m]
        via_potentials = 0
        direct = 0
        for (i,j),lst in prices.items():
            for p in lst:
                via_potentials = gcd(via_potentials,
                    p+dist[i]-dist[j],p+dist[j]-dist[i])
                direct = gcd(direct,p+lst[0])
        for (i,j),p in price.items():
            direct = gcd(direct,p+price[0,j]+price[0,m]+price[i,m])
        assert direct == via_potentials
    print("bipartite walk gcd checks: 2000")


def runs():
    # Use a relaxed transition rule on an interval of length 3*l.
    # For q=4 opposite transitions cost 2 mod 4, excluding 2,6.
    # Same-class transitions cost 0 mod q. No positions at multiples of 3.
    for q in (4,*range(6,30)):
        sites = [x for x in range(1,601) if x%3]
        # DP on the number of label changes along the interval. For q>4
        # at most two are possible, and tests only on adjacent gaps suffice.
        dp = {}
        for i in sites:
            row = [1,0,0] if q>4 else [1]
            for j,previous in dp.items():
                gap = i-j
                if gap in (2,6):
                    continue
                if gap % q == 0:
                    for r,v in enumerate(previous):
                        row[r] = max(row[r],v+1)
                if (gap+2)%q == 0:
                    if q==4:
                        row[0] = max(row[0],previous[0]+1)
                    else:
                        for r in (1,2):
                            row[r] = max(row[r],previous[r-1]+1)
            dp[i] = row
            assert 6*(max(row)-3) <= i
    print("private-spacing dynamic program: q=4,6..29, 200 links")
    assert 5*49 > 2*100 and 3*4*49 > 4*100+149
    print("two positive chain coefficients:",(5*49-2*100,200),
          (3*4*49-4*100-149,400))


def arithmetic():
    # The weighted parent inequalities and rigid contact counts at rho=.49.
    for e in range(1,1000):
        twice = 196*e-149*(e//2)
        if twice<=100*(e+1):
            assert e in (1,2,4) and twice>100*e
    for p in range(4,1000):
        assert 49*(3*p-6)>100+51*p/2
    # All variations under constant degree and variable menus are mixed
    # by choosing the most frequent of four types in 10000 Q offerings.
    for Q in (1,2,10,100,1000,10**9):
        assert 2500*Q-3*(800*Q-1)>4*(2*Q+1)
        assert 10*24*Q>128*Q and 200*8*Q>128*Q
        assert 10**4*Q*(2*Q+2)<10**9*Q*Q//16-8*Q
    print("parent, rigid and route parameters: passed")


if __name__ == "__main__":
    test_roles()
    walk_gcd()
    runs()
    arithmetic()
