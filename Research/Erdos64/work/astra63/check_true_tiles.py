"""Arithmetic and finite replacement tests for true_tiles.md and the score rule."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def hit(bits):
    p = 4
    while p < bits.bit_length():
        if (bits >> p) & 1:
            return True
        p *= 2
    return False


def simulate(tiles, R, k, reserve, step, rest, all_bare):
    """Enumerate the exact data, independent of the endpoint calculation."""
    terms = []
    assert len(reserve) % 2 == 0 and len(reserve)*step >= 2*R
    assert all(b-a == step for a, b, old in reserve)
    if all_bare:
        assert len({(a-old) % 2 for a, b, old in reserve}) == 1
        assert (k*len(tiles)+sum(old for a, b, old in reserve)
                + sum(a for a, b in rest)) % 2 == 0
    terms.extend([a, b] for a, b, _ in reserve)
    terms.extend(list(range(a, b+1)) for a, b in rest)
    if all_bare:
        pairs = defaultdict(list)
        for lo, hi in tiles:
            pairs[lo % 2, hi % 2].append((lo, hi))
        leftovers = 0
        for group in pairs.values():
            if len(group) % 2:
                group.pop()
                terms.append([k])
                leftovers += 1
            for (x, y), (u, v) in zip(group[::2], group[1::2]):
                terms.append([x+u, y+v])
        assert leftovers <= 4
    else:
        terms.extend([a, b] for a, b in tiles)
    vals = 1
    for options in terms:
        prev, vals = vals, 0
        for t in options:
            vals |= prev << t
    lo, hi = sum(min(c) for c in terms), sum(max(c) for c in terms)
    assert vals == sum(1 << t for t in range(lo, hi+1, 2 if all_bare else 1))
    assert not all_bare or lo % 2 == 0
    if hi >= 2*lo:
        assert lo >= 3 and hit(vals)
        return True
    return False


def main():
    rng = Random(6425)
    count = Counter()
    for step, bare in ((1, False), (2, False), (2, True)):
        for i in range(400):
            R = rng.randrange(8, 24)
            k = rng.randrange(2, R//2)
            reserve = []
            parity = i % 2
            for j in range(2*R+2):
                old = rng.randrange(2, 8)
                x = rng.randrange(1, 5)
                x += (x-old-parity) % 2
                reserve.append((x, x+step, old))
            rest = [(1, 1)]*rng.randrange(0, 6)
            if not bare and step == 2:
                a = rng.randrange(1, 12)
                rest.append((a, 2*a))
            lo, hi = (R//2, R) if i % 4 == 0 else (max(1, R//6), R)
            tiles = [(rng.randint(1, lo), rng.randint(lo, hi))
                     for _ in range(rng.randrange(20, 121))]
            if bare and (k*len(tiles)+len(rest)+sum(x[2] for x in reserve)) % 2:
                rest.append((1, 1))
            passed = simulate(tiles, R, k, reserve, step, rest, bare)
            count[(step, bare, passed)] += 1
        assert count[step, bare, True]
    print('step, bare, certified interval has nonnegative excess', dict(count))
    ntest = 0
    for k, d, y, loss in product(range(1, 60), range(1, 60), range(1, 12), range(0, 121, 3)):
        b = max(k, (2*y*d + d - y*loss + y-1)//y)
        assert (2*y+1)*(b-2*d) >= k-2*y*loss
        ntest += 1
    print('damaged margin conversions', ntest)
    count = 0
    for k, period in product(range(3, 40), range(2, 70)):
        m = 4*k+period*3
        scores = [rng.randrange(-k, 8*k) for _ in range(m)]
        values = [sum(scores[i:m-k+1:k]) for i in range(k)]
        assert sum(values) == sum(scores[:m-k+1])
        assert k*max(values) >= sum(scores)-(k-1)*max(scores)
        count += 1
    print('offset checks', count)


if __name__ == '__main__':
    assert __debug__
    main()
