"""Finite controls for the apex and fold bounds. Python 3.10+ with assertions.

This is not the outer search and does not check a full graph through a cutoff.
"""
from itertools import combinations, product
from random import Random

from check_gap_regions import avoids, unknown_widths


def last_arm_low(prices, c):
    """Largest allowed combined low in condition (2), or None if unbounded."""
    X = sorted(set(prices))
    limit = None
    for i, start in enumerate(X):
        gap = 0
        for j in range(i, len(X)):
            if j > i:
                gap = max(gap, X[j] - X[j - 1])
            if c + X[j] >= 2 * start:
                cap = gap - c - 2
                limit = cap if limit is None else min(cap, limit)
                break  # later values cannot give a smaller maximum gap
    return limit


def directly_safe(prices, low, c):
    """Enumerate the actual sumset independently of the gap calculation."""
    sums = sorted({x + y for x in prices for y in range(low, 2 * low + c + 1)})
    previous = start = None
    for q in sums:
        if previous is None or q != previous + 1:
            start = q
        if q >= 2 * start:
            return False
        previous = q
    return True


def solve_joint(count, minimum, rows, tests, columns=None):
    """Combine upper-bound rows and the carry search of gap_region_search.md.

    rows are (unknown interval indices, ordinary fixed total).
    tests are (unknown arm indices, fixed low, c, interior prices).
    Supplied unknowns all have the same designated minimum.
    """
    assert minimum >= 3
    budgets, caps = [], {}
    for unknown, fixed, c, prices in tests:
        cap = last_arm_low(prices, c)
        if cap is None:
            continue
        budget = cap - fixed
        if budget < len(unknown) * minimum:
            return None
        budgets.append((unknown, budget))
        for u in unknown:
            top = budget - (len(unknown) - 1) * minimum
            if columns is not None:
                top = min(top, minimum + (1 << columns) - 1)
            caps[u] = min(caps.get(u, top), top)
    free = [u for u in range(count) if u not in caps]
    for values in product(*(range(minimum, caps[u] + 1) for u in caps)):
        fixed = dict(zip(caps, values))
        if any(sum(fixed[j] for j in ids) > cap for ids, cap in budgets):
            continue
        reduced = set()
        for ids, other in rows:
            rem = tuple(free.index(u) for u in ids if u not in fixed)
            low = sum(fixed[u] for u in ids if u in fixed)
            extra = len(ids) - len(rem)
            for x in range(low, 2 * low + extra + 1):
                reduced.add((rem, other + x))
        sol = unknown_widths(len(free), sorted(reduced), minimum, columns=columns)
        if sol is not None:
            fixed.update(zip(free, sol))
            return tuple(fixed[i] for i in range(count))
    return None


def check_intervals():
    trials = 0
    for mask in range(1, 1 << 10):
        prices = [j + 1 for j in range(10) if (mask >> j) & 1]
        for c in (-2, 0, 2):
            cap = last_arm_low(prices, c)
            for low in range(2, 17):
                assert directly_safe(prices, low, c) == (cap is None or low <= cap)
                trials += 1
    print("Endpoint interval tests", trials)


def direct_check(prices, rows, tests):
    for ids, fixed in rows:
        x = sum(prices[i] for i in ids)
        if not avoids(fixed + x, fixed + 2 * x + len(ids)):
            return False
    for ids, fixed, c, costs in tests:
        x = sum(prices[i] for i in ids)
        if not directly_safe(costs, fixed + x, c):
            return False
    return True


def check_joint():
    rng = Random(6444)
    accepted = 0
    bounded_cases = 0
    for _ in range(650):
        n = rng.randint(1, 3)
        q = rng.choice((2, 3))
        minimum = rng.randint(3, 13)
        rows, tests = [], []
        for _ in range(rng.randint(1, 4)):
            ids = tuple(sorted(rng.sample(range(n), rng.randint(1, min(n, 2)))))
            fixed = rng.randint(3, 21)
            rows.append((ids, fixed))
            c = rng.choice((0, 2)) if len(ids) == 1 else 2
            other = 1 if len(ids) == 1 else 0
            x = rng.randint(1, 25)
            costs = (x, x + rng.randint(1, 44))
            tests.append((ids, other, c, costs))
            if last_arm_low(costs, c) is not None:
                bounded_cases += 1
        direct = any(direct_check(a, rows, tests) for a in product(
            range(minimum, minimum + (1 << q)), repeat=n))
        out = solve_joint(n, minimum, rows, tests, q)
        assert (out is not None) == direct, (rows, tests, q, out, direct)
        if out is not None:
            assert direct_check(out, rows, tests)
            accepted += 1
    # One unbounded free variable and one forced to a finite range.
    rows = [((0,), 4), ((1,), 4), ((0, 1), 7)]
    tested = [((0,), 1, 0, (5, 80))]
    out = solve_joint(2, 33, rows, tested)
    assert out and direct_check(out, rows, tested)
    assert solve_joint(2, 33, rows, [((0,), 1, 0, (5, 64))]) is None
    print("Shared-variable direct comparisons 650, feasible", accepted,
          "finite-cap rows", bounded_cases, "mixed unbounded example", out)


def check_groups():
    # W has exactly two different label contacts at 0,1, and one outside
    # joint x=w. Test the graph-theoretic three-neighbor argument alone.
    total = eligible = nested = 0
    for w in range(2, 6):
        edges = list(combinations(range(w + 1), 2))
        full = (1 << w) - 1
        for bits in range(1 << len(edges)):
            total += 1
            adj = [0] * (w + 1)
            for i, (a, b) in enumerate(edges):
                if bits & (1 << i):
                    adj[a] |= 1 << b
                    adj[b] |= 1 << a
            if not adj[w]:
                continue
            outside = [0] * (full + 1)
            for s in range(1, full + 1):
                u = s & -s
                outside[s] = (outside[s ^ u] | adj[u.bit_length() - 1]) & ~s
                if outside[s].bit_count() + (s & 3).bit_count() < 3:
                    break
            else:
                eligible += 1
                for s in range(3, full, 4):
                    if outside[s].bit_count() == 1 and not (outside[s] >> w):
                        assert (full ^ s) == outside[s]
                        nested += 1
    assert nested > 0
    print("Small two-contact graphs", total, "passing topology", eligible,
          "nested extensions by exactly one", nested)


def check_closure():
    count = 0
    for A, h, k, r, lam in product((1, 5, 10**10), (0, 1, 2, 101),
                                    (1, 128, 1025), (10, 80), (1, 10**7)):
        u = 72 * A * (h + 1) * r
        v = 1 + (2 * k - 1).bit_length()
        E = 2 * A * (3 + h + 2 * h * (v + lam))
        assert 72 * A * h * r <= u
        for b in (1, 4, 159, 16 * E**2, 16 * E**2 + 1, 1 << 2048):
            logfloor = b.bit_length() - 1
            assert (2 + logfloor)**2 <= 16 * b
            if b * u <= A * ((3 + h + 2 * h * (v + lam * (2 + logfloor))) * u
                             + 18 * h * r * b):
                assert b <= 16 * E**2
            count += 1
    print("Scalar absorption controls", count)


if __name__ == "__main__":
    check_intervals()
    check_joint()
    check_groups()
    check_closure()
    print("Finite controls only. No successful empty round or Lean claim.")
