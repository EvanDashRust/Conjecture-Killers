"""Check sharp hull jumps and the true degree-deficient equality control."""
from collections import Counter
from itertools import combinations
import networkx as nx
out = Counter()


def threshold(g):
    paths = sorted(nx.all_simple_paths(g, 0, 1), key=len)
    for a in sorted({len(p)-1 for p in paths}):
        low = [p for p in paths if len(p) <= a+1]
        vertices = set().union(*low)
        high = [p for p in paths if len(p) > a+1 and set(p) <= vertices]
        out['hulls'] += 1
        if not high:
            continue
        gap = len(high[0])-1
        assert gap <= max(3, 3*a-4)
        out['nonclosed'] += 1
        for p in high:
            if len(p) != gap+1:
                break
            for q in low:
                if p[gap//2] not in q:
                    continue
                common = [(j, p.index(x)) for j, x in enumerate(q) if x in p]
                for (j, i), (k, r) in zip(common, common[1:]):
                    d, cost = abs(i-r), k-j
                    assert d <= cost or d >= gap-a+cost
                    out['steps'] += 1
                if gap == 3*a-4 and a >= 4:
                    assert len(q) == a+1 and p[2*a-3] == q[1] and p[a-1] == q[-2]
                    assert all(k-j == i-r for (j, i), (k, r) in
                               zip(common[1:-1], common[2:-1]))
                    out['forced_jumps'] += 1


for g in nx.graph_atlas_g():
    if not 3 <= len(g) <= 7 or g.size() > 10 or not nx.is_connected(g):
        continue
    for a, b in combinations(g, 2):
        if not g.has_edge(a, b):
            ids = [a, b]+sorted(set(g)-{a, b})
            threshold(nx.relabel_nodes(g, {u: i for i, u in enumerate(ids)}))

# Direct sharp examples, already in the two-label representation.
for a in range(4, 26):
    p = [0]+list(range(2, 3*a-3))+[1]
    assert len(p)-1 == 3*a-4
    g = nx.path_graph(p)
    g.add_edges_from([(0,p[2*a-3]), (1,p[a-1])])
    assert {len(q)-1 for q in nx.all_simple_paths(g, 0, 1)} == {a, 3*a-4}
    threshold(g)

# Exact physical positive-surplus cases. Here the very large exterior is
# counted by its articulation chain, not by enumerating 2**l paths.
for j in range(2, 34):
    t = 2**(4*j+1)
    a = (t+13)//5
    assert 5*a-13 == t
    l, u = 2*a-8, 4*a-14
    assert l-1 >= 2 and u == 2*l+2
    assert t//4 < 2*a-2 < 2*a < t//2
    assert t//2 < a+l and a+u == t-1
    assert 3*a-4+l == t+1 and 3*a-4+u < 2*t
    out['positive_surplus'] += 1
print(dict(sorted(out.items())))
