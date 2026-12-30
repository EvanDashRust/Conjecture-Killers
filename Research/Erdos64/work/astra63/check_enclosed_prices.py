"""Check unit balances, absorption and maximum accounting, not existence of bodies."""
from random import Random


def budget():
    rng = Random(472)
    for _ in range(60000):
        U = rng.randint(1, 100)
        C = rng.randint(101, 700)
        roots = rng.randint(1, 25)
        original = rng.randint(0, roots+2)
        h = units = large = A = 0
        for _ in range(roots):
            r = rng.randint(1, U)
            k = rng.randint(0, 30)
            b = k*rng.randint(1, C*8)
            v = rng.randint(0, k+r)
            if v+b > C*U:
                h += 1
                large += v+b
                A += b
                units += v-k
        T = original - roots + h + units
        assert T <= 2+(U+1)*h
        assert large <= 2*A+U*h
        assert (C-1)*(T-2) <= 4*A
        assert (C-1)*large <= 2*C*A
    return 60000


def intervals():
    checked = 0
    for gap in range(1, 6):
        for r in range(3, 10):
            for mask in range(1, 256):
                menu = [k+1 for k in range(8) if mask >> k & 1]
                if any(y-x > gap for x, y in zip(menu, menu[1:])):
                    continue
                actual = {x+d for x in menu for d in range(r, r+gap+1)}
                assert actual == set(range(r+menu[0], r+gap+menu[-1]+1))
                checked += 1
    return checked


if __name__ == "__main__":
    print("expanded and original budgets", budget())
    print("gap absorption cases", intervals())
