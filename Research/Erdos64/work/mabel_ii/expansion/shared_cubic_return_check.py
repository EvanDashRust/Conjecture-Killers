"""Run python -B shared_cubic_return_check.py. Uses only the standard library."""

from itertools import product, combinations
from random import Random
from collections import defaultdict


def signs():
    count = [0, 0, 0]
    U = 64
    for i, j in combinations(range(90), 2):
        for a, b in product((1, 2, 4, 8, 16), repeat=2):
            if i+a == j+b:
                assert j-i+a+b == 2*a
                count[0] += 1
            if i-a == j-b:
                assert j-i+a+b == 2*b
                count[1] += 1
            if i-a+U == j+b:
                assert j-i+a+b == U
                count[2] += 1
            assert i+a != j-b+U
    return tuple(count)


def pieces():
    rng = Random(748944)
    checks = collisions = 0
    for _ in range(300):
        n = 180
        B = set(rng.sample(range(n), rng.randrange(1, 20)))
        counter = 0
        starts = 0
        buckets = defaultdict(list)
        for i in range(n):
            if i in B:
                counter += 1
                continue
            p = 2**rng.randrange(4)
            buckets[counter, i+p].append(i)
            buckets[counter, i-p+32].append(i)
            starts += 1
        assert len(buckets) <= n+(len(B)+1)*32
        pairs = []
        for group in buckets.values():
            for i, j in zip(group[::2], group[1::2]):
                assert i < j and j-i < 32
                assert B.isdisjoint(range(i, j+1))
                pairs.append((i, j))
        assert 2*starts-len(buckets) <= 2*len(pairs)
        checks += len(buckets)
        collisions += len(pairs)
    return checks, collisions


def packing():
    # All subfamilies of size-five orders on up to six possible terminals.
    pairs = list(combinations(range(6), 2))
    tests = 0
    for member in combinations(pairs, 5):
        used = set()
        for a, b in member:
            if not used.intersection((a, b)):
                used.update((a, b))
        assert all(a in used or b in used for a, b in member)
        tests += 1
    return tests


if __name__ == "__main__":
    print("Positive, negative and mixed coincidences", signs())
    print("Cut-piece buckets and paired entries", pieces())
    print("Endpoint matchings and paying covers", packing())
