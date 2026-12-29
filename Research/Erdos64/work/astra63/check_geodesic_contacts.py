"""Independent finite checks for GeodesicContacts.md. Standard library."""
from collections import Counter
from itertools import product
from random import Random


def check(dx, t):
    # Each dx is displacement over t units. Subdivide exactly at integer sites.
    k = len(dx)
    assert k % 4 == 0 and k >= 1024
    assert all(abs(d) <= t for d in dx)
    P = k*t//4
    x = [0]
    for d in dx:
        for j in range(t):
            x.append(x[-1] + (1 if d > 0 else -1)*int(j < abs(d)))
    total = sum(dx)
    # Use only integer formulas. Normalized variance has denominator k^3*t^2.
    bad = [abs(k*d-total)*32 > k*t for d in dx]
    loss = sum((k*d-total)**2 for d in dx)
    if sum(bad)*128 >= k:
        assert loss * 128 * 32**2 >= k**3*t*t
        return 'slope loss', 0
    target = Counter()
    pairs = []
    for idx in range(k//4):
        if bad[idx]:
            continue
        u = idx*t
        lo, hi = u, u+P
        while lo+1 < hi:
            mid = (lo+hi)//2
            if mid-u + abs(x[mid]-x[u]) < P:
                lo = mid
            else:
                hi = mid
        # Take the left integer of the root, or the exact integer itself.
        v = hi if hi-u + abs(x[hi]-x[u]) == P else lo
        j = v//t
        s = 1 if x[v] >= x[u] else -1
        assert (t+s*dx[idx])*5 >= t
        target[j, s] += 1
        # A crossing of slope two can put the true root at a half-integer.
        for i0 in (u, u+t-1):
            for j0 in (j*t, (j+1)*t-1):
                dist = j0-i0 + abs(x[j0]-x[i0])
                assert abs(dist-P) <= 4*t
        pairs.append((idx,j))
    assert max(target.values()) <= 11
    seen = set()
    for i,j in pairs:
        if i not in seen and j not in seen:
            seen.update((i,j))
    assert len(seen)//2 >= k/400
    return 'matched', len(seen)//2


def check_variance():
    n = 0
    for v in product(range(-2,3), repeat=6):
        s = sum(v)
        assert sum((6*x-s)**2 for x in v) == 36*sum(x*x for x in v) - 6*s*s
        n += 1
    print("integer variance identities:", n)


if __name__ == "__main__":
    rng = Random(641301)
    results = Counter()
    smallest = 10**6
    for n in (1024, 2048):
        t = 8
        cases = [[d]*n for d in range(-t,t+1)]
        for j in range(100):
            d = rng.randrange(-t,t+1)
            v = [d]*n
            for i in rng.sample(range(n), rng.randrange(0,n//64)):
                v[i] = rng.randrange(-t,t+1)
            cases.append(v)
            cases.append([t*(-1 if (i//(j+1))%2 else 1) for i in range(n)])
        for dx in cases:
            label, size = check(dx, t)
            results[label] += 1
            if size:
                smallest = min(smallest, size)
    print("piecewise linear tests:", dict(results))
    print("smallest matching in the matched branch:", smallest)
    check_variance()
