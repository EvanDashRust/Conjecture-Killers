"""Local tests for successful_block.md. Python 3.10+ and standard library."""
from itertools import product
from collections import Counter

assert __debug__


def block_tests(stats):
    # Enumerate all trees of at most six ordered blocks with parent i < j.
    # Block zero is always a circle, the rest bridges or circles.
    for n in range(1, 7):
        for ps in product(*(range(i) for i in range(1, n))):
            parent = (-1,) + ps
            for cs in product((1, 3, 5), repeat=n - 1):
                lengths = (4,) + cs
                sums = []
                descendants = [set() for _ in parent]
                for i, p in enumerate(parent):
                    sums.append(lengths[i] + (sums[p] if p >= 0 else 0))
                    j = p
                    while j >= 0:
                        descendants[j].add(i)
                        j = parent[j]
                # A tag is a witness of eligibility. Cost one = bridge.
                tags = [i for i, c in enumerate(lengths) if c != 1]
                for threshold in (3, 4):
                    usable = [i for i in tags if lengths[i] >= threshold]
                    b = max(usable, key=sums.__getitem__)
                    assert not set(usable) & descendants[b]
                    stats["rooted choices"] += 1
                    sizes = [sum(max(1, lengths[j] - 1)
                                 for j in descendants[k] | {k})
                             for k in range(n) if parent[k] == b]
                    if sizes and max(sizes) > sums[b]:
                        stats["large child side without eligible block"] += 1
                    else:
                        # Two branches, one section in selected block,
                        # and two external edges per opening at most.
                        bound = 2 + lengths[b] - 1 + sum(sorted(sizes)[-2:])
                        assert bound <= sums[b] ** 2 + 2 * sums[b] + 2
                        stats["opening size controls"] += 1
                    if descendants[b]:
                        # Every immediate child requires two label edges.
                        # The block minus the entry and one joint survives.
                        assert lengths[b] - 2 >= 1
                        stats["nonempty remainder after two deletions"] += 1


def cost_tests(stats):
    # Exact tests of independent interval addition in small weighted strings.
    # Each triple encodes maximum, supplied lower and supplied upper.
    choices = ((1, 1, 1), (2, 2, 2), (6, 1, 4), (10, 2, 9), (13, 3, 10))
    for n in range(6):
        for slots in product(choices, repeat=n):
            upper = sum(s[0] for s in slots)
            vals = {0}
            for _, lo, hi in slots:
                vals = {v + w for v in vals for w in range(lo, hi + 1)}
            assert len(vals) == max(vals) - min(vals) + 1
            # delta0 = 1/4, K3 = 3
            assert 4 * (max(vals) - 2 * min(vals)) >= upper - 12 * n
            for pole in ((8, 1, 6), (64, 8, 48), (256, 24, 160)):
                M, a, b = pole
                if n * 24 > upper + M:
                    continue
                lo = min(vals) + a
                hi = max(vals) + b
                assert 8 * (hi - 2 * lo) >= upper + M
                R = 1 << (hi.bit_length() - 1)
                assert R - lo >= (M + upper) / 16
                stats["combined access intervals"] += 1
                stats["upper below actual maximum"] += int(hi < upper + M)


if __name__ == "__main__":
    stats = Counter()
    block_tests(stats)
    cost_tests(stats)
    for key in sorted(stats):
        print(key, stats[key])
    print("PASS local rooted-tree and interval arithmetic only")
