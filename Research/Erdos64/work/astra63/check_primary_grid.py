"""Finite controls. No large graph-theoretic or asymptotic implication is machine-verified."""
from itertools import combinations_with_replacement, product
from random import Random

def power(n):
    return n >= 4 and n & (n - 1) == 0

def grid():
    labels = [set(i for i in range(3) if mask >> i & 1) for mask in range(8)]
    roles = [(x, y) for x, y in combinations_with_replacement(labels, 2)
             if 0 in x | y and all(a + b != 2 for a in x for b in y)]
    checks = 0
    for x, y in product(roles, repeat=2):
        u, v = set.union(*x), set.union(*y)
        d2 = (all(any(2 - r in v for r in a) for a in x) and
              all(any(2 - r in u for r in a) for a in y))
        d3 = all(any(3 - r in b | {3} for r in a | {3}) for a, b in product(x, y))
        assert not d2 or 2 in u | v
        assert not d3 or 2 not in u & v
        checks += 2
    lens = []
    for n in range(4, 9):
        allowed = [word for word in product((0, 1), repeat=n)
                   if all(word[i] or word[i+2] for i in range(n-2))
                   and not any(word[i] and word[i+3] for i in range(n-3))]
        lens.append(len(allowed))
    assert lens == [5, 5, 3, 1, 0], lens
    print("Parallel role comparisons", checks, "admissible bit words", lens)

def charging():
    count = [0] * 5
    for p, q, r in product((32, 64, 128, 256, 512), repeat=3):
        for d in (-8, -6, -4, -2, 2, 4, 6, 8):
            j, k = p - q + d, r - p + d
            if q < p and r < p:
                assert j > k and j - k + q + r == 2 * p
            if q == p or r == p:
                assert j == d or k == d
            if q < p:
                assert abs(j - d) + p + 2 + q - 2 == 2 * p
            if r < p:
                assert abs(k - d) + p + 2 + r - 2 == 2 * p
            count[0] += 1
    for m in range(9):
        for k, l in product(range(m+1), repeat=2):
            for p, q in product((32, 64, 128, 256), repeat=2):
                a, b = p + 2*k, q + 2*(m-l)
                if power(a + b - 2*m):
                    assert k == l and p == q
                count[1] += 1
    for m in range(9):
        for D in (32, 64, 128):
            for a in range(1, D + 2*m):
                b = D - a + 2*m
                # earlier pair [0,2m], later [c,c+2m].
                for c in range(2*m+2, 2*m+24, 2):
                    a2 = a - c
                    if a2 > 0:
                        assert b + a2 + c - 2*m == D
                        count[2] += 1
                    b2 = b + c
                    D2 = 256
                    a3 = D2 + 2*m - b2
                    if a3 > 0:
                        assert b + a3 + c - 2*m == D2
                        count[2] += 1
    for depth in range(1, 9):
        for r in range(depth+1):
            for l in range(r+1):
                for p in (32, 64, 128):
                    a = p + 2*(r-l)
                    b = p - 2*(depth-l)
                    assert a + b + 2*(depth-r) == 2*p
                    assert b + 2*depth == p + 2*l
                    count[3] += 1
    for p in (32, 64, 128):
        for d in range(1, 7):
            for a,b in product(range(1, p), repeat=2):
                if a + b != p + 2*d:
                    continue
                for z in range(1, min(a, p//2)):
                    assert (a - z - 2*d) + z + b == p
                    count[4] += 1
    print("Translation, bounded reverse, injectivity, earlier socket and collision identities", count)

def middle():
    rng = Random(20261231)
    ct = 0
    for _ in range(300):
        amounts = [rng.choice((1, 2)) for _ in range(rng.randrange(60))]
        vals = {0}
        for z in amounts:
            vals |= {z + q for q in vals}
        S = 512
        x = rng.randrange(500)
        for a in range(1, len(amounts)-1):
            t = a % 2
            for p in (4, 8, 16, 32):
                j = x + t + S - p
                k = x + t - S + p
                assert j > x+S//2 and k < x-S//2
                assert a+t in vals and a-t in vals
                assert (j-x)+a+p-(a+t) == S
                assert (x-k)+a+p-(a-t) == S
                ct += 1
    print("One-sided middle tests", ct)

if __name__ == "__main__":
    grid()
    charging()
    middle()
    print("PASS")
