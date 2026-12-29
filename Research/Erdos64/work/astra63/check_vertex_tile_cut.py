"""Finite controls for the scaled vertex tile cut and the label gcd screen."""

from fractions import Fraction
from random import Random

RNG = Random(641520)


def rounded_hits():
    for _ in range(12000):
        t = 2**RNG.randint(0, 50)
        q = RNG.randint(3, 10**5)
        eps_inv = 2**RNG.randint(3, 18)
        p = 1 << (4 * q * eps_inv).bit_length()
        old = RNG.randint(0, p * t)
        diff = p - RNG.randint(p // (2 * eps_inv), p // eps_inv)
        new = (old // t + diff) * t + RNG.randrange(t)
        a = RNG.randint(1, (q - 2) * t)
        b = RNG.randint(1, (q - 2) * t)
        if (new - old + a + b) % 2:
            b += 1
        steps = RNG.randint(p // eps_inv, diff)
        needed = t * p - (new - old + a + b)
        assert needed % 2 == 0 and 0 <= needed <= 2 * t * steps
        assert (t * p) & (t * p - 1) == 0


def color_test():
    count, largest = 0, 0
    for n in range(6, 66):
        for d in range(1, n // 4 + 1):
            bin_of = {x: x // d for x in range(n)}
            for y in range(n):
                near = {bin_of[x] for x in range(n) if min((x-y) % n, (y-x) % n) < d}
                largest = max(largest, len(near))
                assert len(near) <= 5
                for x in range(n):
                    if min((x-y) % n, (y-x) % n) < 2*d:
                        continue
                    assert bin_of[x] not in near
                    count += 1
    return count, largest


def charged_balls():
    tests = 0
    for _ in range(400):
        # Construct many length-three branches at real labels.
        h = RNG.randint(1, 20)
        centers = list(range(RNG.randint(1, 30)))
        labels = list(range(-h, 0))
        next_vertex = len(centers)
        paths = []
        marks = set()
        paired = {}
        for a in centers:
            for _ in range(RNG.randint(0, 18)):
                u, x, y = range(next_vertex, next_vertex + 3)
                next_vertex += 3
                paths.append((a, u, x, y, RNG.choice(labels)))
                marks |= {x, y}
                paired[x] = y
                paired[y] = x
        assert all(paired[paired[x]] == x for x in marks)
        if not paths:
            continue
        # Sample a subfamily with one surviving contact per label.
        RNG.shuffle(paths)
        used = set()
        bank = []
        for a, u, x, y, label in paths:
            if label in used:
                continue
            used.add(label)
            bank.append((a, u, x, y, label))
        interiors = [vertex for _, u, x, y, _ in bank for vertex in (u, x, y)]
        assert len(interiors) == len(set(interiors))
        assert all(len(path) == 5 for path in bank)
        assert all(path[1] not in marks for path in bank)
        tests += 1
    # Verify the two- and three-layer incidence budgets independently.
    for h in range(1, 100):
        for ell in range(1, 50):
            elementary = 2*h*ell + 6*h*ell + 2*(6*h*ell + h)*ell + 4*h*ell
            q6 = 2*h*7
            enlarged = q6 + 3*2*(q6 + h)
            assert elementary + 7*enlarged + 4*h <= 1000*h*ell**2
    return tests


def exponent_ledgers():
    for a in range(3, 201):
        # lambda=a^4 makes all powers integral. Work in logarithms.
        lam, x, u, w = a**4, a**9, a**20, a**24
        assert lam < Fraction(x, 10)
        assert x*x < u
        assert w > u + 10*x + 5*lam
        assert 6*x < u


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    rounded_hits()
    print("rounded even-price checks 12000")
    print("ordered pairs and greatest blocked-bin count", *color_test())
    print("short marked contact fixtures", charged_balls())
    exponent_ledgers()
    print("exponent and charge controls OK")
