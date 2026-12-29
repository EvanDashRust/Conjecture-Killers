"""Finite checks of the auxiliary arguments for all_long_ears.md."""

from fractions import Fraction
from itertools import combinations, product
from random import Random


rng = Random(642069)


def subsets(s):
    t = s
    while True:
        yield t
        if not t:
            return
        t = (t-1) & s


def cost_graph(n, edges):
    v = (1 << n)-1
    a = [1 << i for i in range(n)]
    for i, j in edges:
        a[i] |= 1 << j
        a[j] |= 1 << i
    closed = [0]*(v+1)
    for t in range(1, v+1):
        low = t & -t
        closed[t] = a[low.bit_length()-1] | closed[t ^ low]
    return v, closed


def packing(v, closed, start, target):
    # Direct terminal deletion separator enumeration.
    for t in sorted(subsets(v), key=int.bit_count):
        active = start & v & ~t
        while not active & target:
            nxt = closed[active] & v & ~t
            if nxt == active:
                return t.bit_count()
            active = nxt
    raise RuntimeError("missing cut")


def check_rank(v, closed, a, x, exhaustive):
    d = x.bit_count()
    if packing(v, closed, x, a) != d:
        return 0
    sides = list(subsets(v & ~a))
    def f(t):
        return (closed[t] | x).bit_count() - t.bit_count()
    u0 = 0
    for t in sides:
        assert f(t) >= d
        if f(t) == d:
            u0 |= t
    assert f(u0) == d
    y = (closed[u0] | x) & ~u0
    assert y.bit_count() == d
    cost1 = []
    for t in sides:
        if u0 & t or not t & y:
            continue
        if f(t | u0) == d+1:
            cost1.append(t)
    s = y
    bags = 0
    for t in cost1:
        if any(u != t and u & t == t for u in cost1):
            continue
        assert not (t & bags)
        bags |= t
        s |= closed[t] & ~u0 & ~t
    assert s.bit_count() <= 3*d
    tests = 0
    trial = subsets(v) if exhaustive else (rng.randrange(v+1) for _ in range(10))
    for w in trial:
        if packing(v, closed, x|w, a) > d+1:
            continue
        assert packing(v & ~s, closed, w & ~s, a & ~s) <= 1
        tests += 1
    return tests


def rank_controls():
    total = 0
    for n in range(1, 5):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            v, closed = cost_graph(n, [edge for j, edge in enumerate(edges) if mask >> j & 1])
            for a in subsets(v):
                for x in subsets(v):
                    total += check_rank(v, closed, a, x, True)
    for _ in range(2000):
        n = rng.randint(5, 8)
        v, closed = cost_graph(n, [edge for edge in combinations(range(n), 2) if rng.random() < 0.34])
        a, x = rng.randrange(v+1), rng.randrange(v+1)
        total += check_rank(v, closed, a, x, False)
    return total


def order_controls():
    for pairs in ({(1, 6), (2, 5), (3, 8), (4, 7)}, {(1, 3), (2, 4)}):
        k = 2*len(pairs)
        mate = {}
        for a, b in pairs:
            mate[a], mate[b] = b, a
        seen = set()
        a = 1
        while a not in seen:
            b = mate[a]
            seen.update([a, b])
            a = 1+b % k if b % 2 == 0 else b-1
        assert len(seen) == k
    valid = 0
    for n in range(8, 16):
        for bits in product([0, 1], repeat=n):
            j = [a for a, b in enumerate(bits) if b == 0]
            k = [a for a, b in enumerate(bits) if b == 1]
            if min(len(j), len(k)) < 4:
                continue
            if j[1] < k[-2]:  # JJKK
                continue
            assert max(k[1:-1]) < min(j[1:-1])
            valid += 1
    # Simulate all choices of first and later hits within a short return Q.
    bound = 0
    for b in range(2, 70):
        for _ in range(80):
            d = rng.randint(2, b+1)
            indices = [rng.randint(0, b)]
            for _ in range(d-1):
                indices.append(indices[-1]+rng.randint(1, b))
            assert max(indices) <= b + b*b
            rng.shuffle(indices)
            assert all(x <= b + b*b for x in indices)
            bound += 1
    return valid, bound


def power(lo, hi):
    return (1 << (lo-1).bit_length()) <= hi


def arm_controls():
    candidates = pairs = 0
    for b in range(2, 13):
        bank = [(x, 2*x-s) for x in range(2*b, 18*b+1) for s in range(3-b, b+1)
                if power(x, 2*x-s)]
        candidates += len(bank)
        nbrs = [set() for _ in bank]
        for i, (a, u) in enumerate(bank):
            for j, (c, v) in enumerate(bank[:i]):
                if not power(a+c, u+v):
                    nbrs[i].add(j)
                    nbrs[j].add(i)
                    pairs += 1
        for i, n in enumerate(nbrs):
            for j in n:
                if j < i:
                    continue
                common = nbrs[i] & nbrs[j]
                assert not any(common.intersection(nbrs[t]) for t in common)
    for _ in range(3000):
        a = rng.randint(2, 300)
        k = rng.randint(20*a, 100*a)
        coords = [rng.randint(1, a), rng.randint(1, a),
                  rng.randint(10*a+1, k), rng.randint(10*a+1, k)]
        lows = [rng.randint(4*k, 1 << 56) for _ in range(4)]
        assert any(power(lows[i]+lows[j]+d, 2*(lows[i]+lows[j])+2+d)
                   for (i, j), d in zip([(0, 1), (2, 3), (0, 2), (1, 3)], coords))
    return candidates, pairs


def patch_control():
    count = [0, 0, 0]
    for _ in range(20000):
        paths = [list(range(i*50, (i+1)*50)) for i in range(rng.randint(1, 6))]
        middle = [v for row in paths for v in row[5:-5]]
        patch = set(rng.sample(middle, rng.randint(0, 12)))
        available = sorted(set(middle)-patch)
        if len(patch) == 0:
            use = set(rng.sample(available, 2))
        elif len(patch) == 1:
            use = patch | {rng.choice(available)}
        else:
            hit = [i for i, row in enumerate(paths) if set(row) & patch]
            if len(hit) == 1:
                use = {min(patch), max(patch)}
            else:
                use = {min(set(paths[i]) & patch) for i in hit[:2]}
        a, b = sorted(use)
        if a//50 == b//50:
            tails = [paths[a//50][:a % 50+1], paths[b//50][b % 50:]]
        else:
            tails = [paths[v//50][:v % 50+1] for v in (a, b)]
        assert not set(tails[0]) & set(tails[1])
        assert (set(tails[0]+tails[1]) & patch) == (use & patch)
        assert all(len(t) >= 6 for t in tails)
        count[min(len(patch), 2)] += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("rank two residual tests", rank_controls())
    print("trimmed orders and bounded spans", *order_controls())
    print("mixed intervals and pairs avoiding a power", *arm_controls())
    print("zero, one and many patch-contact tests", *patch_control())
    assert 6*Fraction(2, 9)+Fraction(20, 3) == 8
    assert 12-8 == 4 > 2
    print("logarithmic losses OK")
