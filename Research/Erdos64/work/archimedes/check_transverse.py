"""Checks about measured prices at remote arms, projections and colored cuts."""
from itertools import combinations, product
from collections import Counter
from random import Random
import networkx as nx

rng = Random(640108)


def test_labels():
    count = Counter()
    for g in nx.graph_atlas_g():
        if not 2 <= len(g) <= 6 or not nx.is_connected(g):
            continue
        for _ in range(4):
            k = rng.randrange(2, 6)
            arms = [rng.sample(list(g), rng.randint(1, min(3, len(g))))
                    for _ in range(k)]
            prices = {}
            for i,j in combinations(range(k),2):
                prices[i,j] = [(len(p)+1, p) for a,b in product(arms[i], arms[j])
                               for p in nx.all_simple_paths(g,a,b)]
            allmax = max(x for data in prices.values() for x,p in data)
            # Includes returns to one label from distinct ordinary incidences.
            for foot in arms:
                for a,b in combinations(foot,2):
                    allmax = max(allmax, max(len(p)+1
                                             for p in nx.all_simple_paths(g,a,b)))
            for div in range(1, 1 << (k-1)):
                trans = [(x,p) for (i,j), values in prices.items()
                         if (div >> i ^ div >> j) & 1 for x,p in values]
                d,Q = min(trans)
                p = max(x for x,path in trans)
                assert allmax <= 2*p
                for i,v in enumerate(Q,1):
                    if 4*i < d or 4*i > 3*d:
                        continue
                    assert all(4*(1+nx.shortest_path_length(g,v,a)) >= d
                               for row in arms for a in row)
                    count["central sites"] += 1
                count["color cuts"] += 1
    print("Integer color cuts and central sites", count["color cuts"], count["central sites"])


def projections():
    # Folding a contact list with a repeated inside neighbor or a new power cycle.
    trials = failures = 0
    for g in nx.graph_atlas_g():
        if not 1 <= len(g) <= 6 or not nx.is_connected(g):
            continue
        if any(len(c) in (4,8) for c in nx.simple_cycles(g)):
            continue
        for _ in range(12):
            n = len(g)
            t = rng.randrange(2,6)
            f = g.copy()
            for x in range(n+1,n+t+1):
                f.add_edges_from((v,x) for v in
                                 rng.sample(list(g), rng.randint(1,min(2,n))))
            if any(len(c) in (4,8) for c in nx.simple_cycles(f)):
                continue
            q = nx.relabel_nodes(f, {v:n for v in f if v>n})
            bad = (f.number_of_edges()>q.number_of_edges() or
                   any(len(c) in (4,8) for c in nx.simple_cycles(q)))
            real = any(len(p)-1 in (2,4,8) for x,y in combinations(range(n+1,n+t+1),2)
                       for p in nx.all_simple_paths(f.subgraph([*g,x,y]),x,y))
            assert bad == real
            trials += 1
            failures += bad
    print("Fold comparisons, failed folds", trials, failures)


def bands():
    # Exact rational spacing between successive integer thresholds, scaled by 16.
    from fractions import Fraction as F
    stops = 0
    for d in (32,137,1223,10**17):
        for k in range(0,100):
            vals = [F(d,16),F(d,8)]
            vals += [F(rng.randrange(d)) for _ in range(k)]
            vals = sorted(v for v in vals if d <= 16*v <= 2*d)
            l,r = max(zip(vals, vals[1:]),key=lambda p:p[1]-p[0])
            assert (r-l)*(16*(k+1))>=d
            assert l - F(d,100) >= F(d,32*(k+1))
            assert F(d,4)-l >= F(d,32*(k+1))
            stops += 1
    print("Empty bands checked", stops)


if __name__ == "__main__":
    test_labels()
    projections()
    bands()
