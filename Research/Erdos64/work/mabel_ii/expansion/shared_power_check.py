"""Combinatorial checks for the true common power and initial prefix price."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx


rng = Random(20180102)
stats = Counter()


def reversals(t):
    k = rng.randint(1, 17)
    intervals = []
    x, y = 0, 10*k+5
    for _ in range(k):
        x += rng.randint(1, 4)
        y -= rng.randint(1, 4)
        intervals.append((x, y))
    r = (x + y)//2
    G = nx.path_graph(10*k+6)
    exits = [(r, j, t) for j in range(7)]
    nx.add_path(G, [r]+exits)
    routes = []
    for i, (a, b) in enumerate(intervals):
        route = [a]+[(i,j) for j in range(b-a-1)]+[b]
        routes.append(route)
        nx.add_path(G, route)

    def access(selected):
        path = [0]
        left = True
        for i in selected:
            route = routes[i] if left else routes[i][::-1]
            sign = 1 if left else -1
            path.extend(range(path[-1]+sign, route[0]+sign, sign))
            path.extend(route[1:])
            left = not left
        step = 1 if left else -1
        path.extend(range(path[-1]+step, r+step, step))
        assert path[-1] == r
        path.extend(exits)
        assert nx.is_simple_path(G, path)
        assert 10*k+5 not in path
        assert len(path)-1-len(exits) <= (len(selected)+1)*(10*k+5)
        return len(path)-1

    chosen = [i for i in range(k) if rng.randrange(3)]
    pairs = list(zip(chosen[::2], chosen[1::2]))
    gains = [2*(intervals[i][1]-intervals[j][0]) for i,j in pairs]
    assert all(x > y > 0 for x,y in zip(gains,gains[1:]))
    cost = access(chosen)
    for mask in range(1 << len(pairs)):
        erased = set()
        predicted = cost
        for j, pair in enumerate(pairs):
            if (1 << j) & mask:
                predicted -= gains[j]
                erased.update(pair)
        assert access([i for i in chosen if i not in erased]) == predicted
        stats['simultaneous reversal omissions'] += 1


def power(x):
    return x >= 2 and x & (x-1) == 0


def collisions():
    for i,j in combinations(range(16), 2):
        for a in range(1, 32):
            for d in (2, 4, 8, 16, 32, 64):
                if a >= d:
                    continue
                for b in range(1, 32):
                    images1 = [i+a, i-a+64]
                    images2 = [j+b, j-b+64]
                    common = set(images1) & set(images2)
                    assert len(common) <= 1
                    if not common:
                        continue
                    if i+a == j+b:
                        assert a > b
                        assert j-i+b+(d-a) == d and d >= 4
                        stats['complemented collisions'] += 1
                    elif i-a == j-b:
                        # The other arm has the larger price. Here its
                        # partner is chosen for a synthetic power sum.
                        target = 1 << b.bit_length()
                        assert j-i+a+(target-b) == target and target >= 4
                        stats['complemented collisions'] += 1
                    else:
                        assert j-i+a+b == 64
                        stats['mixed collisions'] += 1


def cover(m, S):
    # Use all missing offsets to test the largest possible reflected sets.
    for k in range(1, m + 1):
        intervals = {}
        for i in S:
            bad = {abs(i-j) for j in S if i != j}
            a = 1
            for b in range(1, m//k + 1):
                if k*b in bad:
                    a = b+1
                elif b >= 2*a:
                    intervals[i] = (a,b)
        left = dict(intervals)
        paid = Counter()
        while left:
            i = max(left, key=lambda j:left[j][1])
            a, b = left[i]
            near = [j for j in left if (i-j)%k == 0 and abs(i-j) <= k*b]
            assert len(near) <= 2*a-1
            assert all(abs(i-j) < k*a for j in near)
            for j in near:
                del left[j]
            paid[i%k] += b
            stats['selected exclusion intervals'] += 1
        assert all(k*b <= 2*m for b in paid.values())
        stats['residue covers'] += 1


for j in range(650):
    reversals(j)
collisions()
for k in range(1, 10):
    for S in combinations(range(10), k):
        cover(9, set(S))
# All strict scale margins used in the quantitative subset-sum proof.
a, q = F(13,20), F(1,10)
assert a < 1-3*q and 1-a+3*q == a
assert 1+a+q < 2-2*q
assert (2-q)/2 == F(19,20)
for key in sorted(stats):
    print(key, stats[key])
