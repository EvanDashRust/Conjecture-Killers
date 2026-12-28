"""Exact finite controls for bounded_gap_singleton.md.

Synthetic positive menus. No graph realization or conjecture is inferred.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement, product
from random import Random


def excess(a):
    ans = -min(a)
    for x in sorted(a):
        if x - 1 not in a:
            lo = x
        ans = max(ans, x - 2*lo)
    return ans


def add(a, b):
    return frozenset(x+y for x in a for y in b)


def full(terms):
    a = {0}
    for term in terms:
        a = add(a, term)
    return a


def bounded(a, r):
    sa = sorted(a)
    return all(y-x <= r*x for x, y in zip(sa, sa[1:]))


@lru_cache(None)
def baseline(a):
    if a == frozenset([1]):
        return 1, 1
    x = max(t for t in a if set(range(t, 2*t+2)) <= a)
    return x, 2*x+1


@lru_cache(None)
def q(r, j):
    x = Fraction(1)
    n = 1
    b = 1 + 1/(4*r)
    while x < 4*r*(j+3):
        n += 1
        x *= b
    return n


def verify(terms, r, actual):
    j = len(terms)
    caps = [baseline(t) for t in terms]
    start = max(range(j), key=lambda i: caps[i][1]-caps[i][0])
    lo, hi = caps[start]
    w0 = hi-lo
    if not w0:
        assert actual == {j}
        return 0, 0, 0
    lost = {start}
    paid = []
    prefix = alternate = 0
    for i, term in enumerate(terms):
        if i == start:
            continue
        w = hi-lo
        values = sorted(term)
        d, p = values[0], values[-1]
        gap = next((x for x, y in zip(values, values[1:]) if y-x > w+1), None)
        if gap is None:
            lo += d
            hi += p
            paid.append(i)
        else:
            assert w < 4*r*max(w0, j+3)
            lost.add(i)
            assert gap*r > w
            if 4*r*d <= w:
                prefix += 1
                assert 2*r*(gap-2*d) > w
                lo += d
                hi += gap
            else:
                alternate += 1
                lo += caps[i][0]
                hi += caps[i][1]
            assert 4*r*(hi-lo-w) >= w
    assert set(range(lo, hi+1)) <= actual
    assert len(lost) <= q(r, j)
    assert sum(max(terms[i])-2*min(terms[i]) for i in paid) <= hi-2*lo <= 2
    gamma = min([Fraction(1)] + [
        Fraction(max(t)-2*min(t)+1, max(t)-1) for t in terms if max(t) > 1])
    assert gamma > 0
    bound = ((1+gamma)*j+2)/gamma
    assert sum(max(terms[i]) for i in paid) <= bound
    assert sum(sorted((max(t) for t in terms), reverse=True)[q(r, j):]) <= bound
    return len(lost), prefix, alternate


def trials():
    rng = Random(640034)
    one = frozenset([1])
    counts = [0]*6
    menus = {one}
    for x in range(1, 5):
        body = frozenset(range(x, 2*x+2))
        for tail in ((), (2*x+2,), (3*x+4,), (4*x+3, 7*x+5), (1, 4*x+5)):
            menus.add(body.union(tail))
    for r in map(Fraction, (1, '3/2', 3, 8)):
        alphabet = sorted((a for a in menus if bounded(a,r)), key=sorted)
        for width in (32, 37, 60, 82):
            leading = frozenset(range(width-1, 2*width))
            second = frozenset([1, 2, 3, 6, 12, 24, 48, 96, 192])
            assert bounded(leading, r) and bounded(second, r)
            image = add(leading, second)
            pad = max(0, excess(image)-2)
            result = verify([leading, second] + [one]*pad, r, {p+pad for p in image})
            assert result[1] == 1
            counts[3] += result[1]
        for size in range(1, 5):
            for word in combinations_with_replacement(alphabet, size):
                image = full(word)
                counts[0] += 1
                assert bounded(image,r)
                for j in (0, size+1):
                    assert bounded({x+j for x in image},r)
                # Add enough bare edges that the model route fails (W).
                pad = max(0, excess(image)-2)
                row = list(word) + [one]*pad
                rng.shuffle(row)
                total = {p+pad for p in image}
                result = verify(row,r,total)
                counts[1] += 1
                counts[2] = max(counts[2], result[0])
                counts[3] += result[1]
                counts[4] += result[2]
                if min(image) >= 3 and all(v & (v-1) for v in image):
                    assert excess(image) <= -3
                    verify(word,r,image)
                    counts[5] += 1
    assert min(counts) > 0
    return counts


def bands():
    tests = 0
    for r, m, edges in product((1, 2, 13), (3, 5, 17), (3, 7, 21)):
        b = 1000*r*m
        for j in range(1,edges+1):
            assert b**(j+1) > 100*m*(2*b**j+m)
            # Test equality at band ends, including when just one band is empty.
            widths = [b**(k+1) for k in range(1,edges+1) if k != j]
            widths.append(b**(edges+1)+1)
            assert len(widths) == edges
            assert [i for i in range(1,edges+1)
                    if all(not (b**i < w <= b**(i+1)) for w in widths)] == [j]
            tests += 1
    return tests


if __name__ == '__main__':
    a, b, c, d, e, f = trials()
    print('sumsets', a, 'padded random-order routes', b, 'largest observed exception count', c)
    print('extra prefix cases', d, 'reserved intervals after the first', e)
    print('dyadic-free synthetic circuit totals', f, 'geometric band checks', bands())
