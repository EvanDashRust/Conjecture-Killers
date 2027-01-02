"""Run python -B shared_port_weighted_check.py. Pure standard library."""
from fractions import Fraction
from random import Random

rng = Random(2271)


def edits():
    total = 0
    for _ in range(2000):
        m = rng.randint(200,500)
        old = [rng.randint(1,1000) for _ in range(m)]
        W = sum(old)
        aux = [W+m*w for w in old]
        assert sum(aux)==2*m*W
        cap = rng.randint(10,m)
        allowed = [i for i,v in enumerate(aux) if v<cap*W]
        rng.shuffle(allowed)
        chosen = []
        cost = 0
        for i in allowed:
            if cost+aux[i]>=cap*W:
                break
            chosen.append(i)
            cost += aux[i]
        assert len(chosen)<cap
        assert m*sum(old[i] for i in chosen) < W*cap
        total += 1
    return total


def scales():
    tests = 0
    for i in range(1,100):
        eps = Fraction(i,100)
        for f in range(11,24):
            d = eps/f
            # Maximum length factor, geometry scale and new edge bill.
            assert 5*d-eps<0 and 6*d-eps<0
            assert 2*d<eps/4
            tests += 1
    return tests


def prices():
    total = 0
    for _ in range(2000):
        r = rng.randint(10,500)
        target = 1<<40
        trigger = target*(1-1/r**2)
        B = target*r
        # Large upward changes are allowed. Use the first price below
        # the offset target, a relative downward change of at most 1/r.
        for _ in range(10):
            B *= rng.uniform(1,10)
        while B>=trigger:
            B *= 1-1/r
        assert target/2 < B < trigger
        assert B*(1+1/r**4) <= target <= B*(1+3/r)
        total += 1
    return total


if __name__=="__main__":
    print("Two-unit budgets",edits(),"scale margins",scales(),"dyadic crossings",prices())
