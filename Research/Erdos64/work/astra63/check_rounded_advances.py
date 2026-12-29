"""Finite controls for rounded_advances.md, independent of the proof."""
from itertools import product
from random import Random


def ceiling(a, t):
    return (a+t-1)//t


def arithmetic():
    count = 0
    for t in (1, 2, 4, 8, 16):
        for a, b, x, y in product(range(t), repeat=4):
            for v in (1, 2, 7):
                # All possible residues. Independent quotients cancel.
                q = ceiling(a, t) + ceiling(b, t) + y//t - x//t
                actual = a + b + y - x
                assert t*(q-v) >= actual - 4*t*v
                assert t*(q+v) <= actual + 4*t*v
                count += 1
    return count


def budgets():
    count = 0
    for b in range(1, 34):
        for t in (8, 16, 32, 64, 128, 256):
            if t <= 4*b:
                continue
            for s in range(t, 2*t):
                for k in range(s+1):
                    sibling = max(k, s-b-k-1)
                    assert 4*sibling >= t
                    count += 1
    return count


def true_prices():
    """Recompute the pair menu by Minkowski addition on intervening blocks."""
    rng = Random(3852)
    count = pairs = dyadics = 0
    for _ in range(110):
        t = rng.choice((1, 2, 4, 8))
        n = rng.randrange(2, 8)
        # u=e+suffix gives actual selected movements at the checkpoints.
        u = [rng.randrange(t, 2*t) for _ in range(n)]
        e = [rng.randint(0, v) for v in u]
        caps = [{rng.randint(1, 24*t) for _ in range(5)} for _ in range(n)]
        # Make independent moves with some missing lengths at each gap.
        gaps = []
        x = [e[0]]
        for i in range(n-1):
            a = rng.randrange(1, t+2)
            b = rng.randrange(1, t+2)
            choices = {a, a+1, a+3}
            more = set(range(b, b+8*t+1, 2))
            totals = {s+r for s in choices for r in more}
            middle = a+b+4*t+1
            assert all(middle+j in totals for j in range(-4*t, 4*t+1))
            gaps.append(totals)
            x.append(x[-1]-e[i]+u[i]+middle+e[i+1])
        E = [{ceiling(a, t) for a in menu} for menu in caps]
        assert all(t*len(y) >= len(z) for y, z in zip(E, caps))
        for i in range(n-1):
            lower = {a+u[i]-e[i] for a in caps[i]}
            for j in range(i+1, n):
                lower = {a+b for a in lower for b in gaps[j-1]}
                upper = {b+e[j] for b in caps[j]}
                real = {a+b for a in lower for b in upper}
                for a, b in product(E[i], E[j]):
                    c = a+b+x[j]//t-x[i]//t
                    for z in range(c-(j-i), c+(j-i)+1):
                        assert t*z in real
                        if z >= 4 and z & (z-1) == 0:
                            dyadics += 1
                            assert t*z & (t*z-1) == 0
                        count += 1
                lower = {a+u[j] for a in lower}
                pairs += 1
    return pairs, count, dyadics


if __name__ == "__main__":
    print("rounding error arrays", arithmetic())
    print("sibling lower bound arrays", budgets())
    print("checkpoint pairs, rounded targets, power lifts", *true_prices())
