"""Finite controls for dyadic_sweep.md and logical_arbitrary_return.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(6428)
stats = Counter()


def sweep(x, q, err):
    # Fixed C=2, h=1, theta=1/4. q may move backwards, stall or repeat.
    # R is line distance. An error of either sign changes each midpoint.
    C = 2
    A = C+C*(C+1)
    K = 4*(A+2*C)
    U = 8*(K+1)
    assert all(1 <= b-a <= C for a, b in zip(x, x[1:]))
    assert all(abs(b-a) <= 2*(d-c) for a, b, c, d in zip(q, q[1:], x, x[1:]))
    i = steps = 0
    crossed = 0
    while x[-1]-x[i] > U:
        s = x[-1]-x[i]
        D = 1 << (s.bit_length()-1)
        j = i
        while x[j]-x[i]+abs(q[j]-q[i]) < D:
            j += 1
        assert j > i
        price = x[j]-x[i]
        R = abs(q[j]-q[i])
        pred = x[j-1]-x[i]+abs(q[j-1]-q[i])
        assert pred < D <= price+R <= D+A
        mid = price+R+err
        radius = max(0, (R+3)//4-C)
        crossed += 1
        if mid-radius <= D <= mid+radius:
            stats["hit_sweeps"] += 1
            stats["hits_after_skip"] += steps>0
            return
        assert R < K
        assert 4*price > s
        assert 4*(x[-1]-x[j]) < 3*s
        steps += 1
        i = j
    assert abs(q[-1]-q[0]) <= steps*K+C*(U+1)
    stats["target_misses_all_scales"] += 1
    stats["certified_steps_on_misses"] += crossed


for count in (600, 1500, 4500):
    for mode, err in product(range(6), range(-2, 3)):
        x, q = [0], [0]
        for j in range(count):
            step = rng.randint(1, 2)
            x.append(x[-1]+step)
            inc = (rng.choice((-1, 0, 1)), rng.randint(-2, 2),
                   1, 0, 1 if (j//83)%2 else -1,
                   (1 if j > count*3//4 else 0))[mode]
            q.append(q[-1]+inc)
        sweep(x, q, err)
assert stats["hit_sweeps"] and stats["target_misses_all_scales"]


# Direct finite interval checks. Omit both partial endpoint blocks.
# The assigned coordinates are twice the preceding midpoints.
for _ in range(40):
    n = rng.randint(5, 17)
    parts = []
    positions = [0]
    for _ in range(n):
        a = rng.randint(2, 7)
        c = rng.randint(2*a+1, 16)
        parts.append((a, c))
        positions.append(positions[-1]+a+c)
    order = [0]+[rng.randint(0, n) for _ in range(21)]+[n]
    for j in range(1, len(order)):
        for i in range(j):
            u, v = sorted((order[i], order[j]))
            R2 = abs(positions[v]-positions[u])
            lo = hi = 0
            bits = 1
            for t in range(u, v):
                a, c = parts[t]
                if t==u or t+1==v:
                    a = c
                lo += a
                hi += c
                out = 0
                for g in range(a, c+1):
                    out |= bits << g
                bits = out
            assert bits == (1 << (hi+1))-(1 << lo)
            assert abs(lo+hi-R2) <= 4*16
            assert 3*(hi-lo) >= R2-4*16
            stats["block_pairs"] += 1
            stats["coincident_roots"] += u==v
            stats["backward_pairs"] += order[i]>order[j]

# Check the separation of all the exponents as rational inequalities.
def chi(mu):
    return min(F(1, 10**10), mu/10)/(200*10**6)


for delta in [F(1, 10**j) for j in range(0, 73)]:
    nu = min(F(1, 10**10), delta/10)
    alpha = nu/10**6
    lam = alpha/10000
    beta = min(alpha/(20*10**6), chi(lam)/10)
    xi = beta/100
    assert 0 < xi < beta < lam < alpha/2 < delta
    assert 2*(beta+xi) < chi(lam)
    assert (1-lam)*(1+alpha/400) > 1
    assert 1-alpha/2 < (1-lam)*(1-alpha/4)
    assert 1-499*beta < (1-beta-xi)*(1-400*beta)
    assert (1-beta-xi)*(1+4*beta) > 1
    assert (1-2*beta)*(1+alpha/400) > 1
    stats["exponent_assignments"] += 1

for k in sorted(stats):
    print(k, stats[k])
