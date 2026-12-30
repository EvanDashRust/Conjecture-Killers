"""Explicit thresholds and independent controls for long_even_factors.md."""
from itertools import combinations, product
from random import Random


def certificate(m):
    r = 67 if m <= 238 else 69 if m <= 247 else (m-1)//3
    assert 3*r+1 <= m and 5*m <= 18*r
    assert 3*r*r - 2*r >= 63*(3*r+1) + 1
    assert 5*m - 25*(r-1) + 410 < 0
    b = 2*r
    w, i = 1, 1
    while w < r+2*i:
        v = min(w+1, b-1)
        for u in range(v, 0, -1):
            q, s = divmod(b, u+v)
            if r-2*i > q*u+min(u, s):
                w += u
                i += 1
                break
        else:
            raise AssertionError((m, r, i, w))
    a = r-2*i
    for h in range(a//2+1):
        if m-a + h*(h+1-a) > w+1:
            continue
        width = w+(a-2*h)*(m-b)+a*(a-1)//2-h*(h-1)
        if width >= m-2 and 3*width >= (r+3)*(m+1)-2:
            return r, i, h, width
    raise AssertionError((m, r, w, a))


def direct(m, r, ds):
    assert len(ds) == len(set(ds)) == r
    bits = 1
    for d in ds:
        bits |= bits << (m-d)
    w = bits.bit_length()-1
    a = (((1 << ((w//2)+1))-1) & ~bits).bit_length()
    assert w-2*a >= m-2 and 3*(w-2*a) >= (r+3)*(m+1)-2


def main():
    cases = [certificate(m) for m in range(235, 961)]
    for r in range(320, 330):
        e = r//10 - 1
        assert 10*5**e > (6*r + 5)*4**e
    print("finite adjacent certificates", len(cases), "first", cases[0], "last", cases[-1])
    rng = Random(64)
    cnt = 0
    for m in [235, 236, 239, 247, 248, 287, 500, 960, 961, 1201]:
        r = certificate(m)[0] if m < 961 else (m-1)//3
        for i in range(r+1):
            ds = [2*j+1+int(j >= i) for j in range(r)]
            if any((m-d) % 2 for d in ds):
                direct(m, r, ds)
                cnt += 1
        for _ in range(30):
            ds = rng.sample(range(1, 2*r+1), r)
            if any((m-d) % 2 for d in ds):
                direct(m, r, ds)
                cnt += 1
    print("direct subset sum checks", cnt)
    count = 0
    for n in range(2, 11, 2):
        # Three seams joining a terminal to two different pivots and the
        # arrival. Compare the two terminal turns to the third turn.
        for a, b, c in combinations(range(n), 3):
            def price(i, j):
                return min(abs(i-j), n-abs(i-j))+1
            assert (price(a, b)+price(b, c)+price(a, c)) % 2 == 1
            for x, y in product(range(2), repeat=2):
                # Each seam gets one bit plus the bits of its sockets.
                assert ((x ^ y) ^ ((x+a+b+1) & 1) ^ ((y+a+c+1) & 1)) == (b+c) % 2
                count += 1
    print("parity identities", count)


if __name__ == "__main__":
    assert __debug__
    main()
