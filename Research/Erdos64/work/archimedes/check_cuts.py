"""Cut rank, local classes, crossing costs and laminar run controls, all integer."""
from collections import Counter, defaultdict
from itertools import combinations
import networkx as nx
from random import Random

rng = Random(640103)


def span(rows):
    piv = {}
    for v in rows:
        while v:
            z = v.bit_length()
            if z not in piv:
                piv[z] = v
                break
            v ^= piv[z]
    return len(piv)


def coords(g):
    basis = nx.cycle_basis(g)
    f = {frozenset(e): 0 for e in g.edges}
    for i, c in enumerate(basis):
        for u, v in zip(c, c[1:]+c[:1]):
            f[frozenset((u, v))] |= 1 << i
    return basis, f


def crossing(g, s):
    return {frozenset(e) for e in nx.edge_boundary(g, s)}


def runs(c, s):
    x = [v in s for v in c]
    if all(x) or not any(x):
        return
    for j, ok in enumerate(x):
        if ok and not x[j-1]:
            u = (j+1) % len(c)
            while x[u]:
                u = (u+1) % len(c)
            yield j, u


def checks(g):
    n = len(g)
    basis, f = coords(g)
    k = max(Counter(f.values()).values())
    assert 0 not in f
    nodes = sorted(g)
    root = nodes[0]
    seen = Counter()
    trip = []
    bonds = []
    for i in range(1, n):
        for sub in combinations(nodes[1:], i):
            s = set(sub)
            F = crossing(g, s)
            if len(F) == 3:
                trip.append(F)
            if not (nx.is_connected(g.subgraph(s)) and
                    nx.is_connected(g.subgraph(set(g)-s))):
                continue
            bonds.append((s, F))
            assert span([f[e] for e in F]) == len(F)-1
            h = nx.Graph()
            h.add_nodes_from(F)
            for c in basis:
                for j, u in runs(c, s):
                    e1, e2 = frozenset((c[j-1], c[j])), frozenset((c[u-1], c[u]))
                    h.add_edge(e1, e2)
            assert set(h) == F
            assert nx.is_connected(h)
            seen["token graphs"] += 1
            for L in set(map(len, basis)) | {0}:
                mask = sum(1 << j for j, c in enumerate(basis) if len(c) <= L)
                hot = {e for e in F if f[e] & ~mask}
                r = span(f[e] & mask for e in F)
                assert r >= min(len(F)-1, len(F)-len(hot))
                seen["rank thresholds"] += 1
            if len(F) not in (2, 3):
                continue
            # Find worst prescribed two-edge cost by shortest paths in the shores.
            ends = [next((u, v) for u, v in (tuple(e), tuple(e)[::-1])
                         if u in s) for e in F]
            a = g.subgraph(s)
            b = g.subgraph(set(g)-s)
            bound = max(2 + nx.shortest_path_length(a, u, x) +
                        nx.shortest_path_length(b, v, y)
                        for (u, v), (x, y) in combinations(ends, 2))
            seen["cost squared"] += bound**2
            seen["two or three bonds"] += 1
    assert seen.pop("cost squared", 0) <= (16*k*k+k)*sum(len(c)**3 for c in basis)
    fs = set(f.values())
    assert len(fs) <= 3*span(fs)
    ts = [(i, j, i^j) for i, j in combinations(sorted(fs), 2)
          if i^j in fs and i^j > j]
    assert len(ts) <= 4*span(fs)
    weights = Counter(f.values())
    assert len(trip) == sum(weights[i]*weights[j]*weights[z] for i, j, z in ts)
    es = list(f)
    for _ in range(20):
        t = set(rng.sample(es, rng.randint(0, len(es))))
        assert sum(len(b & t) >= 2 for b in trip) <= 4*k*k*len(t)
        seen["arbitrary T"] += 1
        sub = g.copy()
        sub.remove_edges_from([tuple(e) for e in t])
        for v in list(sub.nodes):
            if rng.randrange(11) == 0:
                sub.remove_node(v)
        z = sum(sub.degree(v) != g.degree(v) for v in sub)
        _, sf = coords(sub)
        size = Counter(x for x in sf.values() if x)
        assert sum(max(0, x-2*k) for x in size.values()) <= k*z
        for comp in nx.connected_components(sub):
            mark = sum(sub.degree(v) != g.degree(v) for v in comp)
            local = Counter(x for e, x in sf.items() if x and e <= comp)
            assert max(local.values(), default=0) <= k*max(1, mark)
        seen["arbitrary exposed subgraphs"] += 1
    for e in es:
        sub = g.copy()
        sub.remove_edge(*e)
        _, sf = coords(sub)
        classes = defaultdict(Counter)
        for i, x in sf.items():
            if x:
                classes[x][f[i]] += 1
        assert all(len(c) <= 2 for c in classes.values())
        cnt = sum(a*b for c in classes.values() if len(c) == 2
                  for a, b in [tuple(c.values())])
        assert cnt == sum(e in t for t in trip)
        seen["persistent-edge decompositions"] += 1
    for _ in range(4):
        # Binary laminar refinement with arbitrary cyclic shuffles.
        parts = [{u} for u in nodes if u != root]
        family = parts.copy()
        while len(parts) >= 2:
            x = parts.pop(rng.randrange(len(parts)))
            y = parts.pop(rng.randrange(len(parts)))
            parts.append(x | y)
            family.append(x | y)
        t = set(rng.sample(es, rng.randint(0, len(es))))
        r = span(f[e] for e in t)
        closed = {e for e in es if span([f[d] for d in t | {e}]) == r}
        assert len(closed) <= 3*k*r
        assert sum(len(crossing(g, s)-closed) <= 1
                   for s in family) <= 6*k*len(t)+2
        for c in basis:
            arcs = {pair for s in family for pair in runs(c, s)}
            opposite = {pair for s in family for pair in runs(c, set(g)-s)}
            assert len(arcs) < 2*len(c)
            assert len(opposite) <= len(c)*(1+2*len(c).bit_length())
            seen["laminar cycles"] += 1
    seen["graphs"] += 1
    return seen


if __name__ == "__main__":
    stats = Counter()
    for g in nx.graph_atlas_g():
        if len(g) > 2 and nx.is_connected(g) and not nx.has_bridges(g):
            stats.update(checks(g))
    for n in range(2, 6):
        g = nx.convert_node_labels_to_integers(nx.ladder_graph(n))
        g.add_edges_from([(2*n, 0), (2*n, n), (2*n+1, n-1),
                          (2*n+1, 2*n-1), (2*n, 2*n+1)])
        assert nx.edge_connectivity(g) == 3
        assert all(len(crossing(g, {2*n} | set(range(i)) |
                                set(range(n, n+i)))) == 3 for i in range(n+1))
        stats.update(checks(g))
    for key in sorted(stats):
        print(key, stats[key])
