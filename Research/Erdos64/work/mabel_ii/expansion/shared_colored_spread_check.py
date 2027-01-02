"""Controls for shared_colored_spread.md, excluding comparison inputs."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import ceil, isqrt, log
from random import Random
import networkx as nx

rng = Random(413)
counts = Counter()

# A rare site persists internally down one of two sides, even if at a
# step that side is selected from a chain of several new blocks.
for steps in range(1, 16):
    survivors = Fraction()
    for bits in range(1 << steps):
        visit = 0
        for j in range(steps):
            if (bits >> j) & 1:
                break
            visit += 1
        survivors += Fraction(visit, 1 << steps)
    assert survivors == 1 - Fraction(1, 1 << steps)
    counts["fair histories"] += 1 << steps

# Two distinct close pairs of sites for a fixed pair of labels meet
# only when both ends agree. Otherwise build the simple four-arm cycle.
for _ in range(90):
    tree = nx.random_labeled_tree(35, seed=rng)
    dist = dict(nx.all_pairs_shortest_path_length(tree))
    lim = 2
    labels = [35, 36, 37]
    groups = defaultdict(list)
    for v in rng.sample(list(tree), len(tree)):
        label = rng.choice(labels)
        if not groups[label] or min(dist[v][w] for w in groups[label]) > 2*lim:
            groups[label].append(v)
    for x, y in combinations(labels, 2):
        paths = []
        for i in groups[x]:
            for j in groups[y]:
                if dist[i][j] <= lim:
                    paths.append(nx.shortest_path(tree, i, j))
        for p, q in combinations(paths, 2):
            assert set(p).isdisjoint(q)
            C = nx.Graph()
            walk = [x, *p, y, *reversed(q)]
            nx.add_cycle(C, walk)
            assert len(walk) == len(C) and set(dict(C.degree()).values()) == {2}
            assert len(p)+len(q)-2 <= 2*lim
            counts["four-arm returns"] += 1

# Pairing extremes in a width bin and adding one choice per imposed pair.
for t in range(1, 90):
    for _ in range(12):
        g = sorted(rng.sample(range(1000), t))
        assert sum(g[-1-i]-g[i] for i in range(t//2)) >= t*t//4
        counts["distinct-price bins"] += 1

for L in (2048, 8192, 32768, 131072):
    w0 = isqrt(L)+1
    n = min(L, ceil(6*w0*log(2*L)))
    for trial in range(4):
        if trial == 0:
            # Near-extremal concentration in a single short interval.
            items = list(range(L, L+n))
        else:
            items = rng.sample(range(L, 6*L+1), n)
        w = w0
        excess = -6*L*(1+w0)
        while w < 6*L:
            bins = defaultdict(list)
            for cost in items:
                bins[cost//w].append(cost)
            pairs = []
            for b in bins.values():
                b.sort()
                pairs.extend((b[-1-i]-b[i], b[i], b[-1-i]) for i in range(len(b)//2))
            pairs.sort(reverse=True)
            selected = pairs[:ceil(n/log(2*L)**2)]
            assert sum(x[0] for x in selected) >= w
            used = set()
            old = w
            for diff, a, b in selected:
                assert b-a == diff <= w and not ({a, b} & used)
                used.update((a, b))
                excess += b-2*a
                w += diff
            assert w >= 2*old
            items = [x for x in items if x not in used]
            assert len(items) >= n/2
            counts["width doublings"] += 1
        for gain in items:
            assert gain <= w
            w += gain
            excess += gain
        assert excess > 0
        counts["signed interval finishes"] += 1
assert counts["four-arm returns"]
for label, count in sorted(counts.items()):
    print(label, count)
print("OK")
