"""Finite arithmetic/link and path checks. No bound on graph order is certified."""
from collections import Counter
from itertools import product
from math import comb
from random import Random


def polynomial():
    count = 0
    for M in list(range(1, 101)) + [2**j for j in range(8, 201)]:
        k = 161*M
        b = 200*M*k
        a = 100*b*b
        q = comb(a+2, 3)
        v = q+3*comb(q, 2)
        assert 9*comb(a, 2)*comb(2*b, 3) < b*comb(a, 3)
        assert q <= a**3 and v*v <= 4*a**12
        for p in (4, 5, 7, 10, 101, 2**30+5):
            T = 8*M*p
            assert k*p > 20*T and b*p > 16*k*T
            assert 4*((p-1)//2) >= p
            assert 4*(p//2-1) >= p or p % 2
            count += 1
    print("clique transition thresholds", count)
    # Generate nonmonotone costs of successive enlarged clique cycles.
    reversals = jumps = 0
    for M in (1, 2, 3, 6):
        for p in (4, 5, 6, 9, 15):
            T = 8*M*p
            low = (p+3)//4
            start, stop = 161*M, 200*M*161*M

            def path(i, j):
                rng = Random((i << 45) + (j << 12) + M*p)
                return rng.randrange(low, T)

            def turn(i, j, k):
                return (i*20737 + j*39 + k*733) % T

            k = start
            total = sum(path(i, (i+1) % k)
                        + turn((i-1) % k, i, (i+1) % k) for i in range(k))
            target = 1 << total.bit_length()
            while total < target:
                assert k < stop
                prev = total
                total -= (path(k-1, 0) + turn(k-2, k-1, 0)
                          + turn(k-1, 0, 1))
                total += (path(k-1, k) + path(k, 0) + turn(k-2, k-1, k)
                          + turn(k-1, k, 0) + turn(k, 0, 1))
                assert total-prev <= 5*T and total >= low*(k+1)
                reversals += total < prev
                k += 1
                jumps += 1
            assert prev < target <= prev+(k-1)*low
    assert reversals
    print('insertions', jumps, 'decreases', reversals)


def holes(interval):
    a, b = interval
    return (1 << max(2, (a-1).bit_length())) <= b


def add(current, x):
    a, b = x
    return [(lo+a, hi+b) for lo, hi in current]


def variation():
    rng = Random(64221)
    records = Counter()
    for _ in range(18000):
        k = rng.randrange(2, 10)
        h = rng.randrange(2, 20)
        base = rng.randrange(3, 5*k*h)
        switches = []
        for j in range(k):
            pair = []
            for side in range(2):
                length = rng.randrange(1, h+1)
                heavy_edges = rng.choice([0, 0, 1, 1, length])
                if heavy_edges:
                    price = heavy_edges * rng.choice([2, 5, 15, 120, 2**55])
                else:
                    price = 0
                bare = length-heavy_edges
                pair.append((bare+price, bare+2*price+heavy_edges, length))
            switches.append(pair)
        switches.sort(key=lambda pair: max(q[0] for q in pair), reverse=True)
        mx = [max(t[0] for t in pair) for pair in switches]
        diff = sum(abs(x[0]-y[0]) for x, y in switches[2:])
        M = base + sum(x[2] for x, y in switches)
        records['families'] += 1
        if k > 2 and mx[1] >= 2*h:
            options = [(base, base)]
            for pair in switches[:2]:
                options = add(options, max(pair)[:2])
            assert options[0][1]-options[0][0] >= mx[0]
            for pair in switches[2:]:
                # Independent full union over both choices, no sampled prices.
                options = add(options, pair[0][:2])+add(options, pair[1][:2])
            options.sort()
            lo, hi = options[0]
            for a, b in options[1:]:
                assert a <= hi+1
                hi = max(hi, b)
            assert 2*lo-hi <= M+k*h-2*diff
            records['bridged'] += 1
            if not holes((lo, hi)):
                assert 2*diff <= M+k*h
                records['surviving bridged'] += 1
        else:
            assert diff <= 2*k*h
    print('disjoint variations', dict(records))


def separation():
    # Check exact uncertainty windows at all three consecutive powers,
    # including distinct exponents which get progressively farther apart.
    n = 0
    for s in range(8):
        delta = (1 << s)
        for i, j, k in product(range(s+3, s+18), repeat=3):
            x, y, z = 1 << i, 1 << j, 1 << k
            if i == j:
                assert i+1 == (x+y).bit_length()-1
            if i == j == k:
                a = x+y+z
                prev = 1 << (a.bit_length()-1)
                assert min(a-prev, 2*prev-a) > 4*delta
            if i != j:
                assert abs(x+y-z) > 3*delta
            n += 1
    print('diverging positions', n)

    # A single high-cost jump separates tip groups without creating a
    # number of starts proportional to its price.
    rng = Random(64222)
    groups = 0
    for B in range(2, 129):
        for step in range(20):
            costs = [rng.choice([1, 2, B-1, 32*B, 1 << (70+step)])
                     for _ in range(B)]
            coords = [0]
            for w in costs:
                coords.append(coords[-1]+w)
            chosen = sorted(rng.sample(coords, rng.randrange(1, len(coords)+1)))
            starts = []
            for x in chosen:
                if not starts or x-starts[-1] >= 32*B:
                    starts.append(x)
                assert x-starts[-1] < 32*B
            assert all(b-a >= 32*B for a, b in zip(starts, starts[1:]))
            groups += len(starts)
    print('separated groups', groups)


if __name__ == '__main__':
    assert __debug__
    polynomial()
    variation()
    separation()
