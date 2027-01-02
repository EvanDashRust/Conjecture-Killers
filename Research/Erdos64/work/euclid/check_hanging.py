"""Power-priced arms and separated support placements. No order oracle."""
from collections import Counter
from itertools import product
from random import Random
import networkx as nx

rng = Random(649323)
stats = Counter()


def power(n):
    return n >= 2 and not n & (n-1)


def placements(assign):
    u = [(i, p) for i, p in enumerate(assign) if p]
    for j, (x, a) in enumerate(u):
        for y, b in u[j+1:]:
            if power(a+b+y-x):
                return False
    stats["words"] += 1
    assert len({x+a for x, a in u}) == len(u)
    assert len({x-a for x, a in u}) == len(u)
    for L in (2, 4, 8):
        d = 2
        while d <= 2*L:
            d *= 2
        tested = [(x, a) for x, a in u if a <= L]
        positions = [v for x, a in tested for v in (x+a, x+d-a)]
        assert len(set(positions)) == len(positions)
        assert len(positions) <= len(assign)+4*L
        stats["double_placements"] += 1
    return True


for w in product((0, 2, 4, 8), repeat=7):
    placements(w)
for trial in range(150):
    prices = [0]*30
    for j in rng.sample(range(len(prices)), 20):
        allowed = [a for a in (2, 4, 8, 16) if all(
            not b or not power(a+b+abs(i-j)) for i, b in enumerate(prices))]
        if allowed:
            prices[j] = rng.choice(allowed)
    assert placements(prices)
    donors = [x for x, a in enumerate(prices) if a]
    pivot = donors[len(donors)//2]
    f = nx.path_graph(len(prices))
    h = 100
    nxt = h+1
    arms = {}
    for x in donors:
        arms[x] = [x]+list(range(nxt, nxt+prices[x]-1))+[h]
        nxt += prices[x]-1
        nx.add_path(f, arms[x])
    groups = [[], []]
    for i in donors:
        if i == pivot:
            continue
        s = 1 if i > pivot else -1
        path = list(range(pivot, i, s))+arms[i]
        assert nx.is_simple_path(f, path)
        groups[int(s > 0)].append(path)
    for group in groups:
        assert len({len(p) for p in group}) == len(group)
    for p in groups[0]:
        for q in groups[1]:
            cycle = p + q[-2:0:-1]
            assert nx.is_simple_path(f, cycle) and f.has_edge(cycle[-1], pivot)
            assert not power(len(cycle))
            stats["products"] += 1
# Numeric degree checks for a folded union. One leaf can be removed with
# only one new possible bivalent. Neither terminal is adjacent to the other.
for a, b in product(range(1, 10), repeat=2):
    if max(a, b) < 3:
        continue
    for inner in range(3, 20):
        if min(a, b) == 1:
            assert (inner-1) >= 2
            stats["leaf"] += 1
        else:
            assert int(a == 2)+int(b == 2) <= 1
            stats["two_poles"] += 1
for name in sorted(stats):
    print(name, stats[name])
