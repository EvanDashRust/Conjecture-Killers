"""All arities, one correction, translated prices and whole-chain bills."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd
from random import Random

from serial_pressure_check import add, width

counts = Counter()
rng = Random(201641)


def row(sets):
    sets = sorted(sets, key=max, reverse=True)
    current = sets[0]
    corrections = 0
    for A in sets[1:]:
        z = int(max(current) == max(A))
        corrections += z
        combined = add(current, A)
        assert len(combined)-1 >= min(max(current)+len(A)-1,
                                     len(current)-1+2*(len(A)-1)-z)
        current = combined
    assert corrections <= 1
    f, w = len(current)-1, width(current)
    d = [max(a) for a in sets]
    sigma = 2*sum(d)-max(d)
    for alpha in (F(1, 3), F(1, 2), F(4, 5), F(1), F(6, 5)):
        b = sum(max(0, alpha*max(a)-len(a)+1) for a in sets)
        assert f+w >= alpha*sigma-2*b-1
        counts["single correction inequalities"] += 1
    counts["corrections incurred"] += corrections


def threshold():
    for j in range(1, 40):
        eps = F(j, 40)
        c = F(1, 4+j)
        alpha, m = c, 0
        while alpha < 1+eps/4:
            alpha *= 1+eps/2
            m += 1
        r, eta = c*eps/1000, eps/16
        seed = min(eps/(4*2**m), eta*r**m/2)
        assert seed > 0 and eta - 24*r/c > eta/2
        assert 1+eps-2*eta > 1+eps/2
        assert (1+eps)/2 - 24*r/c > F(1, 2)+eps/4
        for z in (seed, F(1, 5), F(1, 2)):
            assert z*(1+eps) >= z*(1+eps/2)
        counts["truncation thresholds"] += 1


def ring():
    c, gamma = F(1, 10), F(1, 9)
    for _ in range(2200):
        eps = F(rng.randint(1, 30), 31)
        lam = min(gamma, eps/2)
        tau = c*lam/400
        P = [rng.randrange(8, 2000000) for _ in range(rng.randrange(1, 61))]
        # Include a wide range of tiny charges, also repeated prices.
        P += [rng.randrange(8, 50)]*rng.randrange(1, 101)
        total = sum(P)
        small = [p for p in P if p < tau*total]
        k = len(P)-len(small)
        assert tau*k <= 1
        shift = len(P)+1
        cost = (2*len(small)+gamma*sum(small)-36*tau*total/c-3
                +eps*(total-sum(small))/2-shift)
        assert cost >= lam*total-36*tau*total/c-4-1/tau
        assert 36*tau/c < lam/2
        counts["whole chain invoices"] += 1
        counts["small terms"] += len(small)


if __name__ == "__main__":
    menus = []
    for i in range(1, 16):
        A = {0} | {k+1 for k in range(4) if (i >> k) & 1}
        if gcd(*A) == 1:
            menus.append(A)
    for sets in combinations_with_replacement(menus, 4):
        row(sets)
    for _ in range(570):
        row([rng.choice(menus) for _ in range(rng.randrange(2, 29))])
    threshold()
    ring()
    for label, n in sorted(counts.items()):
        print(label, n)
    print("OK")
