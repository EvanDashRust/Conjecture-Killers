"""Small deterministic controls for UnitPathAudit, SignedTripodCore and
SignedTripodSaving. Standard Python only. These calculations do not reproduce
the large expander reservoirs or prove the cited zero-sum digraph result.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd
from random import Random


def signed_records():
    rng = Random(424130)
    triples = negatives = half_integral = assignments = 0
    for a, b, c in product(range(1, 24), repeat=3):
        step = abs(a+b-c)
        if not step or step & (step-1):
            continue
        triples += 1
        # Doubled formal arm lengths. Routes on each pair are positive.
        f = (a+b-c, a+c-b, b+c-a)
        assert (f[0]+f[1], f[0]+f[2], f[1]+f[2]) == (2*a, 2*b, 2*c)
        negatives += min(f) < 0
        half_integral += bool(f[0] % 2)
        r, s = rng.randrange(3, 50), rng.randrange(3, 50)
        prices = a+r, b+s, c+r+s
        assert abs(prices[0]+prices[1]-prices[2]) == step
        ways = []
        for price in prices:
            first = rng.randrange(-5, 2*price+1)
            second = rng.randrange(-5, 2*price+1)
            arcs = first, second, 2*price-first-second
            changes = [price-d for d in arcs]
            assert sum(changes) == price
            ways.extend(changes)
        assert abs(sum(ways[:6])-sum(ways[6:])) == step
        for A, B, C in set(permutations((a,b,c))):
            gains = (2*A, 2*B, A+B+C)
            for mod in (1, 3, 5, 7, 9, 15, 21, 25):
                assert gcd(mod, *gains) == 1
                seen = {0}
                for _ in range(mod-1):
                    seen |= {(x+y) % mod for x in seen for y in gains}
                    if len(seen) == mod:
                        break
                assert len(seen) == mod
                assignments += 1
    return triples, negatives, half_integral, assignments


def endpoints(rng):
    tests = 0
    for _ in range(1000):
        n = rng.randint(3, 12)
        t = rng.randint(2, 8)
        universe = range(rng.randint(2, 20))
        lists = [[rng.choice(universe) for _ in range(t)] for _ in range(2*n)]
        m = max(A.count(x) for A in lists for x in universe)
        U = max(sum(A.count(x) for A in lists) for x in universe)
        for i in range(0, 2*n, 2):
            a, b = lists[i:i+2]
            loop = sum(b.count(x) for x in a)
            agree = 0
            for j in range(0, i, 2):
                c, d = lists[j:j+2]
                agree += sum(c.count(x) for x in a) * sum(d.count(y) for y in b)
                agree += sum(d.count(x) for x in a) * sum(c.count(y) for y in b)
            assert loop <= m*t
            assert agree <= 2*U*m*t*t
            tests += 1
    return tests


def labels(rng):
    # Test the role-aware extension with a different physical record per step.
    cases = 0
    for W in range(2, 130, 2):
        u = W
        while not u % 2:
            u //= 2
        for _ in range(100):
            a, b = rng.randint(32, 200), rng.randint(32, 200)
            c = a+b-rng.choice((1, 2, 4, 8, 16, 32))
            A, B, C = rng.choice(list(permutations((a, b, c))))
            gains = ((A,A), (B,B), (A,C,B))
            plans = {0: ()}
            for pos in range(u-1):
                for v, route in list(plans.items()):
                    for step in gains:
                        plans.setdefault((v+sum(step))%u, route+(step,))
            rho = rng.randrange(W)
            route = plans[(1-rho)%u]
            assert len(route) < u
            # Representatives can vary by whole moduli, including end links.
            physical = rho - A + A + W*rng.randrange(5)
            for step in route:
                physical += sum(y+W*rng.randrange(8) for y in step)
            assert (physical-1)%u == 0
            start = rng.randrange(2*W, 10*W, 2)
            last = start + 2*(W-1)
            KD = 2**16
            P = 1 << ((last*KD//8-1).bit_length())
            assert P <= start*KD//2
            k = next(k for k in range(start, last+1, 2) if k%W == P%W)
            assert (k*physical-P)%W == 0
            cases += 1
    return cases


def orientation(rng):
    # Check the end-label accounting, including negative formal path prices.
    tested = 0
    for d in (1, 2, 4, 8, 16):
        for _ in range(200):
            m = 16*d
            # Input directed-arc labels already include the initial connector.
            c = {(i,j): rng.randrange(-20, 21) for i in range(15) for j in range(15) if i != j}
            # This bounded search is only a check on the labels if a cycle is found.
            cycle = next((z for size in (2, 3, 4)
                          for z in permutations(range(min(m, 15)), size)
                          if sum(c[z[i-1],z[i]] for i in range(size)) % (2*d) == 0), None)
            if cycle is None:
                continue
            total = sum(c[cycle[i-1],cycle[i]] for i in range(len(cycle)))
            assert Fraction(total, 2) % d == 0
            tested += 1
    return tested


def exponents():
    # Exponents represented in ten-thousandths, stripping the factor h where needed.
    assert 10010+100 < 10200 and 10100+800 < 1000+9980  # check intermediate scales
    assert 10010+800 < 1000+9980
    assert 9970 - (10010+1000) == -1040
    assert -1040-400+2470 > 100
    # Tripods
    assert 10050+140 < 10260
    assert 2*140+140+(10260-9900)+1+140 < 1000
    assert 10050+1000 < 1200+10020
    assert 9900-5*140-2500-40 == 6660
    assert 10050 + (5*140-6660) < 9970
    assert 9970-(10050+1200) == -1280
    assert -1280-4*140+2500 > 140
    assert 10050+40-2*6500 == -2910
    # Large core
    assert 180+184 < 400 and 400+320 < 800
    assert 504+1+13*4 == 557
    assert 145+25 < 200 and 145-9*10 > 50
    assert 30+2 < 50 and 12+6+1 < 30
    assert 51+12+6+2 < 200 and 51+12 > 51+6+1


if __name__ == "__main__":
    assert __debug__
    rng = Random(44276)
    print("dyadic records, negative arms, half-integer arms, residue assignments",
          signed_records())
    print("weighted list bounds", endpoints(rng))
    print("role-aware tail and last-window closures", labels(rng))
    print("sampled directed residue circuits", orientation(rng))
    exponents()
    print("exponent checks passed")
