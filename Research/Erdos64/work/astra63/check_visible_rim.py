"""Finite arithmetic tests. The synthetic menus have no asserted physical model."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random


def mask(lo, hi):
    return ((1 << (hi-lo+1))-1) << lo


def members(A):
    while A:
        a = A & -A
        yield a.bit_length()-1
        A ^= a


def avoid(options, shift):
    sums = 1 << shift
    for A in options:
        r = 0
        for i in members(A):
            r |= sums << i
        sums = r
    p = 4
    while p < sums.bit_length():
        if sums >> p & 1:
            return False
        p *= 2
    return True


def connected_range(A, l, u, step):
    low, high = l, u
    prices = list(members(A))
    for x in reversed(prices):
        if x < low and x >= low-step:
            low = x
    for x in prices:
        if x > high and x <= high+step:
            high = x
    return low, high


def check(rows, bare, count):
    m = bare+len(rows)
    L = bare+sum(l for l, u, A in rows)
    U = bare+sum(u for l, u, A in rows)
    W = U-L
    D = 1 << (L.bit_length()-1)
    r, sig = L-D, 2*D-U
    s = 2*L-U
    assert all(l > 0 and 2*l+1 <= u and A & mask(l, u) == mask(l, u)
               for l, u, A in rows)
    assert r > 0 and sig > 0 and D-r-sig == W and 3 <= s <= m
    assert avoid([A for _, _, A in rows], bare)
    count["rims"] += 1
    loss = 0
    for l, u, A in rows:
        w = u-l
        lo, hi = connected_range(A, l, u, W//3+1)
        if 3*w <= 2*W:
            loss += hi-u+2*(l-lo)
        else:
            count["dominant"] += 1
        assert not A & mask(u+sig, l+W+sig)
        if W >= 12*m and w*6 <= W:
            assert lo == min(members(A))
            assert hi == max(members(A & mask(1, u+sig-1)))
            count["wide vs small"] += 1
            if hi < A.bit_length()-1:
                count["hidden jumps"] += 1
                assert min(x for x in members(A) if x > hi) >= W+l+sig+1
    assert loss <= 2*(s-3)
    count["positive enhancement"] += loss > 0

    # Use each input's exact admissible margin, not a global assertion.
    ratios = [(A.bit_length()-2*min(members(A)), A.bit_length()) for _, _, A in rows]
    x, y = min(ratios, key=lambda a: Fraction(*a))
    assert all(x*b <= a*y for a, b in ratios)
    for T in (1, 2, 5, 9, 16, 32, 64):
        value = bare
        enhance = 0
        for l, u, A in rows:
            p = A.bit_length()-1
            value += p if p <= T else 1
            if u <= T:
                last = (A & mask(1, T)).bit_length()-1
                enhance += last-u+2*(l-min(members(A)))
        assert enhance <= m+3*T*T
        assert x*value <= (2*x+3*y)*m+x*T*T
        count["cutoffs"] += 1


def family():
    rng = Random(6423)
    count = Counter()
    for _ in range(1800):
        k = rng.randrange(1, 9)
        bare = k+rng.randrange(3, 22)
        r = rng.randint(1, (bare-k-1)//2)
        sig = bare-k-2*r
        D = 1 << rng.randrange(6, 11)
        prices = [rng.randint(1, 5) for _ in range(k-1)]
        prices.append(D+r-bare-sum(prices))
        if prices[-1] <= 0:
            continue
        rows = []
        for l in prices:
            gain = rng.randint(0, max(0, (r-1)//k))
            extra = rng.randint(0, (sig-1)//k)
            u = 2*l+1
            A = mask(max(1, l-gain), u+extra)
            for j in (1, 2, 5):
                if rng.randrange(2):
                    A |= 1 << (l+j*D)
            rows.append((l, u, A))
        check(rows, bare, count)
    # Short exact controls where only one extra price is prescribed per slot.
    samples = [(l, 2*l+1, mask(l, 2*l+1) | (1 << x))
               for l in range(1, 6) for x in range(1, 21, 2)]
    for rows in combinations(samples, 2):
        for b in range(5, 16):
            if avoid([A for l, u, A in rows], b):
                check(rows, b, count)
    print("independent exact sums", dict(count))


def crossing():
    rng = Random(634)
    checked = pairs = 0
    for _ in range(5000):
        m = rng.randrange(3, 101)
        W = rng.randrange(12*m, 200*m)
        r = rng.randrange(1, m//2+1)
        sigma = max(1, m-2*r)
        placed = []
        for i in range(2):
            w = rng.randint(2, W//6)
            low = rng.randrange(1, w)
            V, G = low+w+sigma-1, low+W+sigma+1
            C = rng.randint(2, W//6)
            L = G+rng.randrange(0, 3*W)
            signed = V+C-1
            assert 12*signed <= 7*W
            placed.append((L, signed, low, w))
        (L, x, a, u), (l, y, b, v) = sorted(placed, reverse=True)
        assert W-u-v+L-x >= l and m+x+y-2*(l-b) < 0
        checked += 1
    print('two high alternatives', checked)
    for B in range(1, 300):
        a = 1
        while a**3 < B*B:
            a += 1
        for h in {1, B, B//2+1}:
            # Even the worst strict boundary beats the two near residuals.
            near, far = 2*a, 4*a+2*h+1
            assert far-2*h > 2*near
            assert 32*B*2-2*h+2 > 4*B+2*h
            pairs += 1
    print('ear multiplicity boundary cases', pairs)


if __name__ == '__main__':
    assert __debug__
    family()
    crossing()
