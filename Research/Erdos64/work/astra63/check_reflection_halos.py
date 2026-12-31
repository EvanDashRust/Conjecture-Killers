"""Finite arithmetic controls for reflection_halos.md. Standard library only.

Cell widths for density > a/b have integral numerator at denominator a.
This checks the elementary two-sided formulas and actual reflected overlaps.
No numerical or formal proof of the bilinear maximal estimate is intended.
"""
from itertools import product
from random import Random


def halos(word, a, b, verify=False):
    assert 0 < a < b
    primitive = [0]
    for v in word:
        primitive.append(primitive[-1] + b * v - a)
    left = [0] * len(word)
    right = [0] * len(word)
    m = 0
    for j, v in enumerate(word):
        if not v:
            left[j] = min(a, primitive[j] - m)
        m = min(m, primitive[j + 1])
    m = primitive[-1]
    for j in reversed(range(len(word))):
        if not word[j]:
            right[j] = min(a, m - primitive[j + 1])
        m = max(m, primitive[j])
    mass = sum(word) * (b - a)
    assert sum(left) == mass - (primitive[-1] - min(primitive))
    assert sum(right) == mass - max(primitive)
    merged = sum(min(a, u + v) for u, v in zip(left, right))
    assert merged <= 2 * mass
    if primitive[-1] <= 0:
        assert 2 * merged >= mass
    if verify:
        # Independent direct test at all subcell midpoints. A maximizing
        # outward endpoint of a positive primitive gain is a cell boundary.
        for j, val in enumerate(word):
            if val:
                continue
            for i in range(a):
                twice = 2 * primitive[j] - 2 * i - 1
                assert (i < left[j]) == any(2 * p < twice for p in primitive[:j+1])
                assert (a-i <= right[j]) == any(2 * p > twice for p in primitive[j+1:])
    return left, right


def common(n, u, v, p, q):
    """Overlap in [0,n] of two sets consisting of left and right end portions."""
    return n - max(0, n-u-v) - max(0, n-p-q) + max(0, n-max(u,p)-max(v,q))


def check_pair(word, d):
    # eta=1/d; mirror around middle of the full word
    assert d >= 16
    n = len(word)
    e = sum(u == v for u, v in zip(word, reversed(word)))
    assert e * d*d*256 <= n
    u, v = halos(word, d-1, d)
    p, q = halos([1-t for t in word], d-2, d)
    denom = (d-1)*(d-2)
    match = sum(common(denom, (d-2)*i, (d-2)*j, (d-1)*k, (d-1)*l)
                for i,j,k,l in zip(u,v,reversed(q),reversed(p)))
    assert match * 8 * d > n * denom
    return e


def main():
    count = 0
    for n in range(1, 11):
        for word in product((0, 1), repeat=n):
            for a,b in [(1,3),(1,2),(2,3),(4,5),(7,8),(10,16),(15,16)]:
                halos(word,a,b,verify=True)
                count += 1
    print("word/threshold checks of directed widths, union and boundary costs:", count)

    count = 0
    for n in range(1,11):
        for word in product((0, 1),repeat=n):
            for d in (16, 31, 64):
                check_pair(word + tuple(1-v for v in reversed(word)),d)
                count += 1
    print("anti-mirrored continuous words with exact positive overlap:", count)

    rng = Random(58641)
    sizes = []
    for spacing in (1, 47, 32768, 131072):
        n = 131072
        half = [rng.randrange(2) for _ in range((n + spacing - 1)//spacing)]
        word = [half[i//spacing] for i in range(n)]
        if spacing == n:
            word = [1]*n
        w = word + [1-v for v in reversed(word)]
        for j in (n-1, 1337):
            w[j] ^= 1
        sizes.append((n*2,check_pair(w,16)))
    print("noisy tests at allowed error limit (length, errors):", sizes)
    print("PASS: elementary arithmetic only; no maximal-operator bound checked")


if __name__ == "__main__":
    main()
