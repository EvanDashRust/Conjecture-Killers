"""A one-unit clean single with g=1 whose owner sees both ends.
Only necessary tests are used. Bit positions start at the left endpoint.
"""
from itertools import product


def masks(n, fixed):
    """All supersets of the fixed endpoints avoiding gaps 2, 6, 14."""
    forbidden = (2, 6, 14)
    if any(fixed & (fixed << d) for d in forbidden):
        return
    def extend(mask, pool):
        if not pool:
            yield mask
            return
        b = pool & -pool
        pool ^= b
        yield from extend(mask, pool)
        if all(not ((b << d | b >> d) & mask) for d in forbidden):
            yield from extend(mask | b, pool)
    yield from extend(fixed, (1 << n)-1-fixed)


def pack(starts, span=3):
    total = 0
    while starts:
        first = (starts & -starts).bit_length()-1
        total += 1
        starts >>= first+span
    return total


def triples(mask):
    return pack(mask & (mask >> 2))


def check(n, duals):
    left, right = 1, 1 << (n-1)
    ends = left | right
    d = left if duals == 1 else ends
    all_sites = (1 << n)-1
    holes = (0,) if duals == 1 else [1 << i for i in range(1, n-1)]
    checked, words = 0, set()
    for owner, x in product(masks(n, ends), holes):
        if owner & x:
            continue
        checked += 1
        free = d | (all_sites & ~(owner | x))
        if triples(free) > n//3-1:
            continue
        if duals == 2 and 1+triples(free & ~owner) > n//3-1:
            continue
        # g=1 excludes two direct paths, three legs, or one
        # direct path together with two disjoint legs.
        direct = free & (free >> 6)
        legs = (owner & (free >> 2)) | (free & (owner >> 2))
        if pack(direct, 7) >= 2 or pack(legs) >= 3:
            continue
        if any(pack(legs & ~((511 << i) >> 2)) >= 2
               for i in range(n-6) if (direct >> i) & 1):
            continue
        word = ''.join('XAVD'[((free >> i) & 1) + 2*((owner >> i) & 1)]
                       for i in range(n))
        words.add(min(word, word[::-1]))
        assert triples(ends | (all_sites & ~owner)) == n//3, word
    print(f'd={duals} n={n:2} masks={checked} words={sorted(words)}')


for count in (1, 2):
    for order in range(2, 21 if count == 1 else 28, 3):
        check(order, count)
