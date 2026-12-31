"""Finite placement checks. This script does not test the limiting comparison."""

from random import Random

rng = Random(661470)
samples = 0
activated = 0
assigned = 0
discarded_count = 0

for _ in range(2000):
    n = rng.randrange(20, 140)
    t = rng.randrange(3, 20)
    p = 0
    raw = []
    while p < n:
        k = min(n - p, rng.randrange(1, t + 1))
        # One footprint has k previously disjoint assignments in a small
        # X interval and a shuffled neighboring Y interval.
        raw.append((p, k))
        p += k
    y_values = list(range(n))
    for i in range(0, n, t):
        block = y_values[i:i+t]
        rng.shuffle(block)
        y_values[i:i+t] = block
    records = []
    for p, k in raw:
        x = tuple(range(p, p+k))
        y = tuple(y_values[i] for i in x)
        if max(y)-min(y) > 2*t:
            continue
        # Each logical reference crossing can be given the common t
        # cost for this local permutation. The physical upper proxy
        # may be much larger. Also test smaller costs on singleton
        # blocks at sites with small displacement.
        length = max(1, abs(x[0] - y[0]))
        price = max(length, max(y)-min(y), k-1, rng.randint(1, 3*t))
        s = min(t, price)
        assert length <= s
        assert max(x)-min(x) <= 2*s and max(y)-min(y) <= 2*s
        records.append((s, x, y, length))
    winners = []
    for s, x, y, length in sorted(records, reverse=True):
        assigned += len(x)
        for u, a, b, ell, cost in winners:
            assert s <= u
            dx, dy = x[0]-a[0], y[0]-b[0]
            if min(abs(dx), abs(dy)) <= 4*(s+u):
                if abs(dx) <= 4*(s+u):
                    assert all(abs(i - a[0]) <= 10*u for i in x)
                else:
                    assert all(abs(i - b[0]) <= 10*u for i in y)
                cost[0] += len(x)
                discarded_count += len(x)
                break
            assert dx * dy > 0
        else:
            winners.append((s, x, y, length, [len(x)]))
    assert all(cost[0] <= 42*s for s, x, y, length, cost in winners)
    assert sum(cost[0] for s, x, y, length, cost in winners) == sum(len(i[1]) for i in records)
    q = sorted(winners, key=lambda a:a[1][0])
    for a, b in zip(q, q[1:]):
        assert max(a[1]) < min(b[1])
        assert max(a[2]) < min(b[2])
    samples += 1
    activated += len(winners)

print("Samples", samples, "total assignments", assigned, "winner boxes", activated)
print("Assignments charged to earlier winners", discarded_count)
