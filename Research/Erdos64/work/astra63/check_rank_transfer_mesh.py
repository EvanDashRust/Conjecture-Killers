"""Finite arithmetic checks for rank transfer, separate from any graph claim."""

from random import Random
from collections import Counter

rng = Random(64175)


def window(a):
    # Include test endpoints with very little safety margin.
    p = rng.randint(6*a, 100*a)
    u = rng.randint(a, p-4*a)
    D = 1 << (((3*(u+p)+4*a)//3).bit_length()-1)
    b = D-u
    assert 6*b > 3*(p-u)+4*a
    target = b - (a+7)//8
    # Model a nearest price x with gap at most a+o(a), or the maximum.
    x = p if target >= p else target - rng.randint(0, a + a//100)
    assert x >= a
    assert a <= 8*(b-x) and 3*(b-x) <= 4*a
    k = (3*a)//8
    exceptions = set(rng.sample(range(k), 3))
    advances = [rng.randint(1, 9) if j in exceptions else 2 for j in range(k)]
    partial = [0]
    for step in advances:
        partial.append(partial[-1]+step)
    positions = [2*(partial[-1]-t) for t in partial]
    selected = set()
    missed = 0
    import bisect
    pos = list(reversed(positions))
    for y in range(u, u+a//50+1):
        low = D-x-y-39
        high = low+39
        assert 12*low >= a and 3*high <= 4*a and high <= positions[0]
        if any(positions[j] >= low and positions[j+1] <= high for j in exceptions):
            missed += 1
            continue
        i = bisect.bisect_left(pos, low)
        j = k-i
        assert j < k and j not in exceptions
        yp = D-x-positions[j]
        assert y <= yp <= y+39
        selected.add(j)
    assert 40*len(selected) >= a//50+1-missed
    return len(selected), missed


def fair_counts(k, size):
    count = 1 << k
    prices = [set(j for j in range(size) if rng.random() < .1)
              for _ in range(count)]
    rows = [prices]
    while len(rows[-1]) > 1:
        last = rows[-1]
        rows.append([a|b for a,b in zip(last[::2], last[1::2])])
    tested = 0
    for z in range(size):
        hits = Counter()
        for j in range(count):
            forced = 0
            for i in range(k-1, -1, -1):
                child = j >> i
                if z not in rows[i][child]:
                    break
                forced += z not in rows[i][child ^ 1]
            hits[forced] += 1
        for l in range(k+1):
            assert sum(hits[q] for q in range(l,k+1)) * (1 << l) <= count
            tested += 1
    return tested


if __name__ == "__main__":
    checks = [window(rng.randint(2000, 14000)) for _ in range(600)]
    print("Windows", len(checks), "distinct forced positions", sum(x for x,_ in checks),
          "discarded starts", sum(y for _,y in checks))
    print("Fair-choice tail inequalities", sum(fair_counts(6, 24) for _ in range(100)))
