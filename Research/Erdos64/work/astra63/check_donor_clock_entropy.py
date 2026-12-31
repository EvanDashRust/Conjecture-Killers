"""Finite controls only for donor_clock_entropy.md. Standard library; assertions required."""
import itertools
from fractions import Fraction as F
from math import log
import random

random_source = random.Random(6672026)
assert __debug__

def phi(x):
    return x * log(x) - x + 1 if x else 1.0

# Include zero, constant and uneven child weights. A missing nonempty
# child has weight >= 1/(2K) on every good cell.
pot = drops = 0
for k in range(2, 5):
    for counts in itertools.product(range(1, 5), repeat=k):
        n = sum(counts)
        if 2*k*min(counts) < n:
            continue
        for old in itertools.product(*(range(a+1) for a in counts)):
            x = sum(old)/n
            delta = sum(a*phi(b/a) for a,b in zip(counts, old))/n - phi(x)
            pot += 1
            assert delta >= -1e-12
            if 0 in old:
                z = max(a for a,b in zip(counts, old) if b==0)/n
                lo = -x*log(1-z) if z<1 else 0
                assert delta >= lo-1e-12 and lo >= x/(2*k)-1e-12
                drops += 1
            # Newly occurring points only lower the potential.
            assert phi(min(1.0, x+1/n)) <= phi(x)+1e-12
print("good weighted child configurations", pot, "with an empty color", drops)

# Random trees with nonuniform masses and cumulative assignments,
# respecting a missing child at all positive charges.
trees = levels = charges = 0
for _ in range(200):
    k = random_source.randrange(2, 5)
    q = random_source.randrange(1, 8)
    h = 7 if k<=2 else 4
    sizes = [random_source.randrange(1,5) for _ in range(k**h)]
    n = sum(sizes)
    marks = [[0]*q for _ in sizes]
    inc = [0]*q
    repeat = [0]*q
    for layer in range(h):
        levels += 1
        next_sizes, next_marks = [], []
        for a in range(0,len(sizes),k):
            sub = sizes[a:a+k]
            wt = sum(sub)
            occ = [sum(m[c] for m in marks[a:a+k]) for c in range(q)]
            good = 2*k*min(sub)>=wt
            nxt = []
            for c in range(q):
                now = occ[c]
                if good and all(m[c] for m in marks[a:a+k]):
                    nxt.append(now)
                    continue
                delta = random_source.randrange(wt-now+1)
                inc[c] += delta
                if good:
                    charges += now>0
                    repeat[c] += now
                nxt.append(now+delta)
            next_sizes.append(wt)
            next_marks.append(nxt)
        sizes,marks = next_sizes,next_marks
    trees += 1
    assert all(a<=n for a in inc)
    assert all(r<=2*k*n for r in repeat)
print("cumulative-color trees", trees, "levels", levels, "repeat charges", charges)

# Enumerate all donor endpoint bounds for examples of the physical
# parameters. Integer computations, no graph claims.
placements = 0
for v in (4, 5, 9, 16, 41, 73, 1000):
    for theta in (F(1,40), F(1,2**16), F(1,10**20)):
        for t in (F(1,2), F(1,10**3), F(1,10**8)):
            k = 1
            while k <= 10**12*v/(theta**2*t):
                k *= 2
            for D in (k**4, k**5):
                u = k
                m = D//(64*v)
                for tau in (m*2+1, m*v+1):
                    assert 128*v*tau >= D and 32*tau <= D
                    for s in (0,D//4,D//2-1,D//2,D-1):
                        target = s+tau if s<=D//2 else s-tau
                        assert 0 <= target < D
                        g = D//k
                        for sj in (target//g*g, target//g*g+g-1):
                            assert abs(sj-s)*256*v>=D
                            assert abs(sj//g-s//g)-5 >= k//(512*v)
                            for h in (-2*u,0,2*u):
                                for old in (0,D//(32*k)):
                                    for ext in (-3*u,7*u+4):
                                        err = abs(abs(sj-s)+h-tau-old+ext)
                                        assert err<=10*D//k
                                        assert theta**2*t*D/(6*10**6*v)>=1000*D//k
                                        placements += 1
print("integer donor, origin and endpoint placements", placements)

# Relative rates and comparison with the linear scale count, ignoring
# asymptotically negligible additive terms only here.
rates = 0
for ep in (F(1), F(1,2), F(1,1000)):
    for exponent in range(5,125):
        k = 1<<exponent
        delta_scale = ep/(10**6*k)
        assert (2*k+1)*4*delta_scale < F(9,10)*(ep/4)
        rates += 1
print("leading coefficient comparisons",rates)
print("OK; no graph existence, analytic dependency or formal verification claim")
