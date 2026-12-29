"""Finite checks for ContactTranslations.md and TotalGapDiameter.md."""
from collections import Counter
from fractions import Fraction
from itertools import product
import math
from random import Random


def cubes(rng):
    # Check the load of the canonical bit-order paths, then delete edges.
    cases = 0
    for d in range(1,9):
        n = 1 << d
        load = Counter()
        for i,j in product(range(n), repeat=2):
            p = i
            for a in range(d):
                if (p ^ j) & (1 << a):
                    q = p ^ (1 << a)
                    load[min(p,q), max(p,q)] += 1
                    p = q
            assert p == j
        assert len(load) == d*n//2 and max(load.values()) <= n
        for _ in range(100):
            missing = set(rng.sample(list(load), rng.randint(0, n//20)))
            par = list(range(n))
            def root(u):
                while par[u] != u:
                    u = par[u]
                return u
            for a,b in load:
                if (a,b) not in missing:
                    par[root(a)] = root(b)
            assert 10*max(Counter(map(root, range(n))).values()) >= 9*n
            cases += 1
    print("cube component trials after edge deletions:", cases)


def translations(rng):
    cases = 0
    for d in (3,4):
        n = 1 << (3*d)
        t = 4
        for _ in range(50):
            common = rng.randint(-t,t)
            dx = [common]*n
            for j in rng.sample(range(n),rng.randint(0,n//20)):
                dx[j] = rng.randint(-t,t)
            X = [0]
            for z in dx:
                for j in range(t):
                    X.append(X[-1]+(1 if z>=0 else -1)*int(j < abs(z)))
            total = X[-1]
            bad = [32*abs(n*v-total)>n*t for v in dx]
            cum = [0]
            for v in bad:
                cum.append(cum[-1]+int(v))
            for a in range(1,d+1):
                gap = 1 << (3*d-a)
                h = gap*t
                count = Counter()
                fail = 0
                for j in range(n):
                    if j & gap or bad[j]:
                        continue
                    if 32*(cum[j+gap]-cum[j]) > gap:
                        fail += 1
                        continue
                    u = j*t
                    lo,hi = u,u+h
                    while lo+1 < hi:
                        mid = (lo+hi)//2
                        if mid-u+abs(X[mid]-X[u]) < h:
                            lo = mid
                        else:
                            hi = mid
                    err = hi-u+abs(X[hi]-X[u])-h
                    assert err in (0,1)
                    # Actual v can be hi-1/2; its displacement is h-(v-u).
                    v2 = 2*hi-err
                    xdiff = 2*h+2*u-v2
                    assert abs(X[u+h]-X[u]) <= xdiff
                    sign = 1 if X[hi] >= X[u] else -1
                    assert 5*(t+sign*dx[j]) >= t
                    count[v2//(2*t),sign] += 1
                    cases += 1
                assert fail <= 32*sum(bad)
                assert max(count.values(), default=0) <= 11
    print("translated pairs passing slope and window conditions:", cases)


def strands(rng):
    cases = 0
    for n in range(1,10):
        for _ in range(8):
            forward = [rng.randrange(11) for i in range(n)]
            backward = [rng.randrange(11) for i in range(n-1)]+[0]
            A = [x+y for x,y in zip(forward, backward)]
            laws = []
            for start in range(3):
                for coin in product((1,2),repeat=n-1):
                    X = [start]
                    for delta in coin:
                        X.append((X[-1]+delta)%3)
                    Z = [forward[i]*int(X[i]==0)+
                         backward[i]*int(i<n-1 and X[i]!=0 and X[i+1]!=0)
                         for i in range(n)]
                    laws.append(Z)
            count = len(laws)
            for i in range(n):
                assert sum(z[i] for z in laws)*3 == count*A[i]
                for j in range(i+1,n):
                    cov = Fraction(sum(z[i]*z[j] for z in laws),count)-Fraction(A[i]*A[j],9)
                    assert abs(cov)*2**(j-i-1) <= 2*A[i]*A[j]
                    cases += 1
    print("exact two-layer covariance comparisons:", cases)


def charge_test(rng):
    trials = 0
    for _ in range(5000):
        v = [rng.randint(0,100) for j in range(rng.randint(2,28))]
        if sum(v)==0:
            continue
        x = [z*len(v)/sum(v) for z in v]
        alpha = rng.uniform(.005,.5)
        left = 1-math.fsum(z**(1-alpha) for z in x)/len(x)
        right = alpha*(math.fsum(abs(z-1) for z in x)/len(x))**2/4
        assert left+1e-12 >= right
        trials += 1
    print("coarsening comparisons (floating point):", trials)


if __name__ == '__main__':
    rng = Random(6407319)
    cubes(rng)
    translations(rng)
    strands(rng)
    charge_test(rng)
