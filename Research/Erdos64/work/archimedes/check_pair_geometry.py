"""Active pair geometry. Exact enumeration on real open graphs with repeated contacts."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(640109)
counts = Counter()


def parts(k, pairs):
    g = nx.Graph()
    g.add_nodes_from(range(k))
    g.add_edges_from(pairs)
    return list(nx.connected_components(g))


def chamber(g, k):
    # Negative indices are terminal labels, never used on open paths.
    feet = [set(rng.sample(list(g), rng.randint(1, min(3, len(g)))))
            for i in range(k)]
    if len(set().union(*feet)) == 1:
        feet[0].update(g)
    h = g.copy()
    for i, foot in enumerate(feet):
        h.add_edges_from((-1-i, v) for v in foot)
    h.add_node(-1-k)
    h.add_edges_from((-1-k,-1-i) for i in range(k))
    if not nx.is_biconnected(h):
        return None
    p = {}
    core = {}
    for i,j in combinations(range(k), 2):
        walks = [path for u in feet[i] for v in feet[j]
                 for path in nx.all_simple_paths(g, u, v)]
        p[i,j] = 1+max(map(len, walks))
        core[i,j] = set().union(*map(set, walks))
    for v in g:
        absent = {e for e in p if v not in core[e]}
        comp = parts(k, absent)
        assert len(comp) >= 2
        assert sum(len(c)*(len(c)-1)//2 for c in comp) == len(absent)
        counts["through-site partitions"] += 1
    # Check the exact block hull and ancestor-spine separation argument.
    t = nx.Graph()
    blocks = list(nx.biconnected_components(g))
    for j, b in enumerate(blocks):
        t.add_edges_from((x,-j-1) for x in b)
    assert nx.is_tree(t)
    def tree_hull(vertices):
        x = min(vertices)
        return {w for v in vertices for w in nx.shortest_path(t,x,v)}
    subtrees = {}
    for i,j in p:
        c = tree_hull(feet[i] | feet[j])
        c.update(w for u in list(c) if u < 0 for w in t[u])
        assert set(g) & c == core[i,j]
        assert nx.diameter(t.subgraph(c)) <= 4*p[i,j]+2
        subtrees[i,j] = c
    for cost in set(p.values()):
        paid = [e for e in p if p[e] <= cost]
        occupied = {i for e in paid for i in e}
        spine = tree_hull({min(feet[i]) for i in occupied})
        active = set().union(*(subtrees[e] for e in paid))
        marked = active & spine & set(g)
        assert len(active & spine) <= 40*(cost+2)*k
        for c in nx.connected_components(g.subgraph(set(g)-marked)):
            covered = c & active
            if not covered:
                continue
            assert nx.is_connected(g.subgraph(covered))
            for lost in nx.connected_components(g.subgraph(c-covered)):
                assert len(set(nx.node_boundary(g, lost)) & covered) == 1
            # Each connected active piece lies off the rest of the spine.
            assert not c & spine
            for x, y in combinations(covered, 2):
                r = nx.shortest_path(t,x,y)
                assert all(w in active for w in r)
                assert sum(w < 0 and w in spine for w in r) <= 1
        counts["price cap tests"] += 1
    w = {e:len(core[e]) for e in core}
    assert len(parts(k,{e for e in w if w[e]*(k-1) < len(g)})) >= 2
    counts["chambers"] += 1
    return w


def pair_tests():
    for k in range(2,8):
        batch = []
        for _ in range(100):
            n = rng.randint(2,8)
            g = nx.random_labeled_tree(n, seed=rng)
            for i in range(rng.randint(0, min(n, 5))):
                g.add_edge(*rng.sample(range(n),2))
            w = chamber(g, k)
            if w:
                batch.append((n,w))
        for (n,w), (m,u) in combinations(batch,2):
            assert any(w[e]*(k-1)>=n and u[e]*(k-1)>=m for e in w)
            counts["joint heavy pairs"] += 1


def minimization():
    for g in nx.graph_atlas_g():
        n=len(g)
        if n < 4 or not nx.is_biconnected(g):
            continue
        for size in range(2, n//2+1):
            valid = False
            for s in combinations(g,size):
                rem = list(nx.connected_components(g.subgraph(set(g)-set(s))))
                if max(map(len,rem)) > n/2:
                    continue
                valid = True
                assert all(sum(len(c) for c in rem if set(g[v]) & c) >= n//2
                           for v in s)
                if len(rem)<2:
                    continue
                a, b = sorted(rem,key=len,reverse=True)[:2]
                current=set(s)
                for v in s:
                    trial = g.subgraph(set(g)-(current-{v}))
                    if not nx.has_path(trial,min(a),min(b)):
                        current.remove(v)
                trial = g.subgraph(set(g)-current)
                for q in (a,b):
                    c = nx.node_connected_component(trial,min(q))
                    assert set(nx.node_boundary(g,c)) == current
                counts["minimal subseparators"] += 1
            if valid:
                break


if __name__ == "__main__":
    pair_tests()
    minimization()
    for k in sorted(counts):
        print(k, counts[k])
