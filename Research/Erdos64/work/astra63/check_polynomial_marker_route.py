"""Finite checks of reset losses and fixed-run reflection, not asymptotic certification."""

from itertools import product
from random import Random
from bisect import bisect_left

rng = Random(67422)


def budget_test():
    checked = 0
    for L in range(1000, 6000, 100):
        for U in range(500, min(3001, L+1), 20):
            b = (4*L+U-1)//U
            h = U//(20*b)
            if h < 4:
                continue
            assert U - 3*b*h >= U//2
            assert b*U//2 > L
            assert 2*h < U//4
            assert (3*h)//2 + h + h//4 <= 3*h
            checked += 1
    return checked


def reflect(scale, B, q):
    offsets = [0]
    binary = []
    changes = set(rng.sample(range(scale), q))
    since = 0
    for i in range(scale):
        if i in changes:
            step = rng.randint(1, 20)
            ok = False
            since = 0
        else:
            step = 2
            ok = (since + 1 >= B or rng.getrandbits(1) == 1)
            since = 0 if ok else since + 1
        binary.append(ok)
        offsets.append(offsets[-1]+step)
    W = offsets[-1]
    l = 20*(B+1)
    a = rng.randint(0, 8*W)
    D = 1 << ((a+W-1).bit_length())
    x = max(0, D-a-2*W) + rng.randint(0, 3)
    p = [2*(W-f) for f in offsets]
    asc = p[::-1]
    forced = set()
    valid = 0
    for y in range(a, a+W//10+1):
        low = D-x-y-l+1
        high = low+l-1
        if not 0 <= low <= high <= 2*W:
            continue
        if any(p[j] >= low and p[j+1] <= high for j in changes):
            continue
        index = bisect_left(asc, low)
        found = False
        for j in range(min(scale-1, scale-index), -1, -1):
            if p[j] > high:
                break
            if binary[j]:
                yp = D-x-p[j]
                assert y <= yp < y+l
                forced.add(j)
                found = True
                break
        assert found
        valid += 1
    assert l * len(forced) >= valid
    return len(forced), valid


if __name__ == "__main__":
    print("Finite recursion budgets", budget_test())
    tests = [reflect(n, B, q) for n, B, q in product((1000, 2000, 5000),
                                                     (1, 2, 4, 8, 16),
                                                     (0, 1, 2, 5, 8))]
    print("Mixed stretches", len(tests), "forced binary positions", sum(x for x,_ in tests),
          "retained run starts", sum(y for _,y in tests))
