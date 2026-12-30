"""Finite combinatorial controls for clipped distance and the shadow list."""
from itertools import combinations, product
import random


def outermost():
    tests = 0
    for n in range(3, 12):
        for y in range(-1, n):
            for r in range(1, min(n, 7) + 1):
                for xs in combinations((i for i in range(n) if i != y), r):
                    if y == -1:
                        discarded = {xs[0], xs[-1]}
                    else:
                        discarded = set()
                        if xs[0] < y:
                            discarded.add(xs[0])
                        if xs[-1] > y:
                            discarded.add(xs[-1])
                    assert len(discarded) <= 2
                    for a in set(xs) - discarded:
                        assert any(
                            not min(a2, end) <= a <= max(a2, end)
                            and not min(a2, end) <= y <= max(a2, end)
                            for a2 in discarded for end in (0, n - 1)
                        )
                        tests += 1
    return tests


def slot_cases():
    # Incompatibility is a matching on distinct slots. Test all possible
    # incompatibility neighbourhoods of the indicated single-live traversal.
    tests = 0
    for n in range(1, 9):
        for sizes in product(range(1, 4), repeat=n):
            if sum(sizes) < 2:
                continue
            if n == 1:
                assert sizes[0] > 1
                tests += 1
                continue
            for slot in range(n):
                if sizes[slot] != 1:
                    continue
                for bad in [-1] + [i for i in range(n) if i != slot]:
                    if n == 2 and bad != -1:
                        # Either binary, or delete the single-live slot and
                        # traverse the opposite crossing with at least two.
                        assert sizes[bad] >= 2 or sum(sizes) == 2
                    else:
                        assert any(i not in (slot, bad) for i in range(n))
                    tests += 1
    return tests


def expansion_checks(rng):
    cases, continuations, increments = 0, 0, 0
    for _ in range(5000):
        M = rng.randint(5, 300)
        h = rng.randint(1, M)
        a = rng.randint(1, 8)
        real_live = a
        frozen = 0
        u, b = a + 1, 0
        f = rng.randint(1, 40)
        for j in range(1, f + 1):
            turns = rng.randrange(h)
            b += rng.randint(0, 2 * turns)
            extra = rng.randint(0, 4 * turns)
            u += rng.randint(0, 2 * turns + extra)
            a += extra
            real_children = rng.randint(1, 4)
            counting_children = real_children if real_children > 1 else rng.randint(2, 5)
            real_live += real_children - 1
            frozen += counting_children - real_children
            slots = rng.randint(1, 30 * M)
            raw = counting_children + rng.randint(0, 2 * slots)
            u += rng.randint(0, slots + raw)
            a += raw - 1
            assert real_live + frozen >= j + 1 and a >= real_live + frozen
            assert u - 2 * a <= 30 * M * j + 2 * h * j
            assert b <= 2 * h * j
            continuations += 1
            increments += turns
        cases += 1
    return cases, continuations, increments


def reserve_checks(rng):
    for _ in range(20000):
        p = rng.randint(8, 1000)
        K = rng.randint(3, p)
        cap = 10 * K
        v = [rng.randint(cap + 1, 100 * cap) for i in range(30)]
        v.sort()
        count = rng.randrange(1, len(v))
        H = v[count - 1]
        assert sum(v[:count]) <= H * count
        assert sum(v[count:]) >= H * (len(v) - count)
        assert (K + v[-1] - 1) // K <= 2 * v[-1] / K
    return 20000


if __name__ == "__main__":
    r = random.Random(272982)
    print("outermost partner selections", outermost())
    print("slot configurations", slot_cases())
    print("shadow simulations, continuations, binary moves", expansion_checks(r))
    print("reserve inequalities", reserve_checks(r))
    print("finite checks only; no proof of growth bounds or full graph hypotheses")
