"""Run python -B shared_clock_images_check.py. No dependencies."""
from itertools import combinations, product
from random import Random

rng = Random(439001)


def deep():
    checks = legal = 0
    for d in range(3, 18):
        for x, y, z in product(range(d), repeat=3):
            costs = ((y-x) % d, (z-y) % d, (z-x) % d)
            # Enumerate all solutions of (1) through the middle residue.
            for b in range(d):
                a, c = (costs[0]-b) % d, (costs[1]-b) % d
                if (a+c-costs[2]) % d:
                    continue
                legal += 1
                assert 2*b % d == 0
        for i, j, k, l in combinations(range(2*d+2), 4):
            if k-i <= d/2 or l-j <= d/2 or k-j >= d/2:
                continue
            first = k-i
            second = l-j
            reverse = first+(k-j)+second-(l-i)
            assert reverse == 2*(k-j) and reverse % d
            checks += 1
    return legal, checks


def forest():
    powers = [1, 2, 4, 8, 16]
    counts = {}
    for k in range(1, 5):
        low = 2*k
        cases = 0
        for pos in combinations(range(12), k):
            for vals in product(powers, repeat=k):
                left = {i+w for i, w in zip(pos, vals)}
                right = {i-w for i, w in zip(pos, vals)}
                low = min(low, len(left)+len(right))
                cases += 1
        counts[k] = low, cases
        assert low == k + 1
    return counts


def offset():
    rounds = 0
    for _ in range(100):
        options = [2**i for i in range(7, 20)]
        pairs = []
        for j in range(100):
            origins = sorted(rng.sample(range(2**16), 4))
            arms = [(i, 2**rng.randrange(6)) for i in origins]
            pairs.extend(combinations(arms, 2))
        scores = []
        for u in options:
            losses = 0
            for (i, x), (j, y) in pairs:
                price = x + y + j - i
                if i+x == j+y:
                    assert price == 2*x
                if i-x == j-y:
                    assert price == 2*y
                if i-x+u == j+y:
                    assert price == u
                    losses += 1
                assert i+x != j-y+u
                rounds += 1
            scores.append(losses)
        assert sum(scores) <= len(pairs)
        assert min(scores) <= len(pairs)/len(options)
    return rounds


if __name__ == "__main__":
    print("Triple congruences and crossing contradictions", deep())
    print("Two-column least count and instances by arms", forest())
    print("Pair comparisons over candidate offsets", offset())
