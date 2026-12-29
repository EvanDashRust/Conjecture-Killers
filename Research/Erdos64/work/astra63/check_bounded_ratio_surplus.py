"""Finite geometry and arithmetic checks for the three owner proofs.

Python 3.12+, standard library, with assertions enabled. No construction
of a full two-terminal body or limit-law verification is intended.
"""
from fractions import Fraction as Q
import heapq
import random
from itertools import combinations, product


def order_checks():
    tests = 0
    # Every accepted same-side or straddling obstruction must be able
    # to list its spine sites in order with no repeated visits.
    for n in range(6, 21):
        for a, b, c, y, z in combinations(range(n), 5):
            route = list(range(a+1)) + [y] + list(range(b, c+1)) + list(range(z, n))
            assert len(set(route)) == len(route)
            assert route[0] == 0 and route[-1] == n-1
            tests += 1
        for y, a, b, z in combinations(range(n), 4):
            route = list(range(y+1)) + list(range(a, b+1)) + list(range(z, n))
            assert len(set(route)) == len(route)
            assert route[0] == 0 and route[-1] == n-1
            tests += 1
    return tests


def short_tests():
    rng = random.Random(292)
    cases = links = 0
    for _ in range(2500):
        n = rng.randrange(8, 160)
        count = rng.randrange(1, n//4+1)
        graph = [[] for i in range(n+count)]
        for i in range(n-1):
            graph[i].append((i+1, 1))
            graph[i+1].append((i, 1))
        targets = set()
        records = {}
        for u in rng.sample(range(n), rng.randrange(1, n)):
            v = rng.randrange(n+count)
            if u == v:
                continue
            graph[u].append((v, 0))
            graph[v].append((u, 0))
            targets.add(v)
            records[u] = v
        dist = [10**9]*len(graph)
        dist[0] = 0
        previous = {}
        q = [(0, 0)]
        while q:
            d, i = heapq.heappop(q)
            if dist[i] != d:
                continue
            for v, c in graph[i]:
                if d+c < dist[v]:
                    previous[v] = i, c
                    dist[v] = d+c
                    heapq.heappush(q, (d+c, v))
        goal = n-1
        seen = {goal}
        paid = set()
        while goal:
            i, c = previous[goal]
            assert dist[i]+c == dist[goal] and i not in seen
            if c:
                assert i < n and abs(i-goal) == 1
                if i in records:
                    assert dist[records[i]] == dist[i] and dist[i] not in paid
                    paid.add(dist[i])
            else:
                links += 1
            seen.add(i)
            goal = i
        assert len(paid) <= len(targets)
        cases += 1
    return cases, links


def offset_checks():
    rng = random.Random(293)
    n = 0
    for _ in range(10000):
        nterms = rng.randrange(2, 26)
        sets = []
        for i in range(nterms):
            x = rng.randrange(1, 9)
            sets.append({x, x+1} if rng.random() < .4 else {x})
        start = sum(map(min, sets))
        adjust = sum(len(s) > 1 for s in sets)
        r = rng.randrange(-40, 180)
        lifts = {r}
        for S in reversed(sets):
            lifts = {l-m for l in lifts for m in S}
        assert lifts == set(range(r-start-adjust, r-start+1))
        D = 1024
        c = rng.randrange(1, 30)
        s = c-min(lifts)
        assert (D-s)+(D-min(lifts))+c == 2*D
        n += 1
    return n


def surplus():
    rng = random.Random(294)
    runs = 0
    # Test the reserved-interval algebra on small exact summands.
    for _ in range(1200):
        d = rng.randrange(1, 15)
        B = rng.randrange(2*d+3, 2*d+12)
        lo, hi = d, B
        opt = set(range(lo, hi+1))
        for i in range(rng.randrange(4, 18)):
            l = rng.randrange(1, B-d+1)
            h = l+rng.randrange(1, B-d+1)
            opt = {v+s for v in opt for s in (l, h)}
            lo += l
            hi += h
            assert opt == set(range(lo, hi+1))
        runs += 1
    for den in range(1, 2500):
        gamma = Q(1, den)
        d = Q(1)
        b = d/3
        u = b*gamma/16
        cost = gamma*d/50
        assert gamma*(b-u)-2*u-cost > gamma*d/8
    assert Q(1, 100)+Q(100, 102) < 1
    return runs


if __name__ == "__main__":
    assert __debug__
    print("half-cap route patterns", order_checks())
    print("shortest paths and jumps", *short_tests())
    print("lifted offset tests", offset_checks())
    print("reserve systems", surplus())
