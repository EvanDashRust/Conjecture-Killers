"""Local controls for perturbing a clamped traversal. Python 3.10+."""
from itertools import product, combinations
from random import Random

rng = Random(2964)


def permitted(x, y, c, u, v, d):
    return (x-u)*(y-v) >= 0 or abs(x-u)+abs(y-v) <= c+d


def access():
    n = 0
    # Scale the horizontal advance independently of the two possible paid endpoints.
    for a, b, c, d, x, f, dx, y in product(
        range(-2, 3), range(-2, 3), (1, 2), (1, 2),
        (110, 170, 300, 390, 470), (1, 2, 5), range(-4, 5),
        (-50, -10, -1, 0, 1, 2, 3, 5, 10, 60)
    ):
        if abs(a)>c or abs(b)>d:
            continue
        # contacts at a and 600+b, opposite ordinates 0 and f
        r = min(x, 600-x)
        E = 1 + 2*c + 2*d + f
        if r <= 10*(E+1):
            continue
        t = (r+2*E)//20 + 1
        assert t < r/5
        q = t-abs(dx)
        if q < 1:
            continue
        u = x+dx
        if permitted(u, y, q, a, 0, c) and permitted(u, y, q, 600+b, f, d):
            assert 0 <= y <= f
            n += 1
    return n


def interval_check():
    # Each marked span contains an assigned segment with both ends inside one band.
    # Distinct assignments use distinct bands. Test the covering and charging rule.
    nhit = point = stop = 0
    for _ in range(10000):
        bars = sorted([0, 500] + [rng.randrange(501) for _ in range(45)])
        bands = list(zip(bars, bars[1:]))
        intervals = []
        for a, b in bands:
            if b-a < 6 or rng.randrange(3):
                continue
            u = rng.randint(a, (a+b)//2)
            v = rng.randint((a+b)//2+1, b)
            x = rng.randint(max(0, u-30), u)
            y = rng.randint(v, min(500, v+30))
            intervals.append((x, y))
        selected = []
        for l, r in sorted(intervals, key=lambda t:t[0]-t[1]):
            if all(b < l or a > r for a, b in selected):
                selected.append((l, r))
        assert all(any(2*a-b <= x and y <= 2*b-a for a, b in selected)
                   for x, y in intervals)
        per_band = [sum(l-1 <= b and r+1 >= a for l, r in selected)
                    for a, b in bands]
        assert max(per_band) <= 5
        point = max(point, max(per_band))
        for i, (a, b) in enumerate(bands):
            assert per_band[i] <= max(1, b-a+3)
        nhit += len(selected)
        stop = max(stop, len(selected))
    return nhit, point, stop

def ladder():
    # Two independent ordered passages from either extreme to a common target.
    count = 0
    for s in range(5, 24):
        for sign in (1, -1):
            for j in range(2, s-2):
                visits = []
                for start in range(2):
                    outer = (s-1 if sign > 0 else 0) if start else 0
                    axis = start
                    d = 1 if j >= outer else -1
                    P = []
                    for i in range(outer, j+d, d):
                        X = i
                        Y = 3*s + sign*i
                        entry = (X, Y)[axis]
                        if P:
                            k = 1 if entry > P[-1] else -1
                            P.extend(range(P[-1]+k, entry+k, k))
                        else:
                            P.append(entry)
                        P.append(1000+i)
                        if i != j:
                            P.append((X, Y)[1-axis])
                        else:
                            P.append(10000)
                        axis ^= 1
                    assert len(P) == len(set(P))
                    A = [u for u in P if u < 1000]
                    assert P[0] == (max(A) if start else min(A))
                    visits.append(P[-1])
                    count += 1
                assert visits == [10000, 10000]
    return count


def reachable(N, roots, forbidden):
    out = set(roots)-forbidden
    q = list(out)
    while q:
        v = q.pop()
        add = N[v]-out-forbidden
        out |= add
        q.extend(add)
    return out

def nested():
    # Compare single-joint components for nested cuts on an A spine with
    # disjoint initial approaches and optional cross-edges to the cuts.
    pairs = tests = 0
    for _ in range(1000):
        k = 12
        N = {i: set() for i in range(72)}
        A = set(range(k))
        paths = [[v+i*k for i in range(5)] for v in range(k)]
        side = set(range(60, 72))
        def edge(u, v):
            N[u].add(v)
            N[v].add(u)
        for R in [list(range(k))]+paths:
            for u, v in zip(R, R[1:]):
                edge(u, v)
        for u in side:
            for _ in range(rng.randint(1, 5)):
                edge(u, rng.randrange(60))
        Q = [set(range(60, 72)), set(range(66, 72)), set(range(70, 72))]
        pieces = []
        for i, R in enumerate(paths):
            cuts = rng.choice(Q)
            s = rng.randrange(4)
            r = R[s]
            V = reachable(N, [R[s+1]], cuts | {r})
            tests += 1
            if V & A or any(V & set(path) for j, path in enumerate(paths) if j != i):
                continue
            assert set().union(*(N[x] for x in V))-V <= cuts|{r}
            pieces.append(V)
        for x, y in combinations(pieces, 2):
            pairs += 1
            assert not x & y
    return tests, pairs


if __name__ == "__main__":
    print("boundary cost tests", access())
    print("interval charges", *interval_check())
    print("two ladder entrances", ladder())
    print("nested cut tests and pairs", *nested())
