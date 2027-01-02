"""Regression tests for radial_angle_compact.md. Run python -B."""
from fractions import Fraction
from itertools import combinations
import random
import networkx as nx


def sparse(G, K):
    J = G.subgraph(K).copy()
    Z = G.subgraph(K).copy()
    comp = {}
    selected = {}
    for j, V in enumerate(nx.connected_components(G.subgraph(set(G)-K))):
        marker = (j,)
        seen = set()
        for v in V:
            comp[v] = marker
            for k in G[v]:
                if k in K:
                    seen.add(k)
                    J.add_edge(k, marker)
        for x, y in combinations(sorted(seen), 2):
            pair = x, y
            if selected.get(pair, 0) >= 3:
                continue
            selected[pair] = selected.get(pair, 0) + 1
            root = next(iter(set(G[x]) & V))
            tail = next(iter(set(G[y]) & V))
            path = [x]+nx.shortest_path(G.subgraph(V), root, tail)+[y]
            nx.add_path(Z, path)
    count = 0
    for k in range(3):
        for gone in combinations(G.nodes, k):
            rem = set(gone)
            projected = {comp.get(x, x) for x in gone}
            old = J.subgraph(set(J)-projected)
            new = Z.subgraph(set(Z)-rem)
            labels = {}
            for i, connected in enumerate(nx.connected_components(new)):
                for v in connected & K:
                    labels[v] = i
            for connected in nx.connected_components(old):
                assert len({labels[v] for v in connected & K}) <= 1
            count += 1
    return count


def test_linear():
    # In each small 3-connected torso, the edges in some proper
    # marker three-cut are a linear forest off the marker ends.
    count = 0
    for G in nx.graph_atlas_g():
        size = len(G)
        if size < 4 or min(dict(G.degree()).values()) < 3 or nx.node_connectivity(G) < 3:
            continue
        allv = set(G.nodes())
        cuts = []
        for k in range(2, size-1):
            for S in combinations(allv, k):
                if 0 not in S:
                    continue
                out = {frozenset(pair) for pair in nx.edge_boundary(G, S)}
                if len(out) == 3:
                    cuts.append(out)
        for a, b in G.edges():
            marker = frozenset((a, b))
            J = nx.Graph()
            J.add_nodes_from(allv-marker)
            J.add_edges_from(tuple(e) for group in cuts if marker in group
                             for e in group if not marker & e)
            assert max(dict(J.degree()).values()) <= 2
            assert nx.is_forest(J)
            count += 1
    return count


def main():
    rng = random.Random(202701021058)
    checks = 0
    for n in range(5, 16):
        for _ in range(8):
            G = nx.random_labeled_tree(n, seed=rng.randrange(1 << 30))
            for x, y in combinations(range(n), 2):
                if rng.randrange(8) == 0:
                    G.add_edge(x, y)
            K = set(list(nx.dfs_preorder_nodes(G))[:max(3, n//2)])
            checks += sparse(G, K)
    K = set(range(4))
    G = nx.path_graph(4)
    for v in range(4, 13):
        G.add_edges_from((v, k) for k in K)
    checks += sparse(G, K)
    scale = 0
    for a in range(1, 10):
        for b in range(1, 10):
            t = (400 + a*b - 1) // (a*b)
            theta = Fraction(1, 500*t)
            m = 1 - 8*t*theta
            s = m-5*theta
            assert m > Fraction(9, 10) and s-theta > m-8*theta
            assert 3*theta + s < m-theta
            scale += 1
    print("PASS  actual cuts after projected losses=%d" % checks)
    print("PASS  rooted three-cut linear forests=%d  scales=%d" % (test_linear(), scale))


if __name__ == "__main__":
    main()
