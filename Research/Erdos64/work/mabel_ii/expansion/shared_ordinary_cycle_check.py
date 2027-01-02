"""Run python -B shared_ordinary_cycle_check.py with NetworkX."""

from collections import defaultdict
from itertools import combinations
import networkx as nx


def tree_decompose(g):
    vertices = {}
    parts = {}
    serial = 0

    def node(V, arcs):
        i = len(parts)
        vertices[i] = set(V)
        parts[i] = dict(arcs)

    def divide(V, arcs):
        nonlocal serial
        for a, b in combinations(sorted(V), 2):
            projected = nx.Graph()
            projected.add_nodes_from(V)
            projected.add_edges_from(arcs.values())
            blocks = list(nx.connected_components(projected.subgraph(V - {a, b})))
            if len(blocks) < 2:
                continue
            L = blocks[0]
            E1 = {i: e for i, e in arcs.items() if L & set(e)}
            extras = [i for i, edge in arcs.items() if set(edge) == {a,b}]
            if len(extras) >= 2:
                E1[extras[0]] = arcs[extras[0]]
            E2 = {i: e for i, e in arcs.items() if i not in E1}
            serial -= 1
            E1[serial] = E2[serial] = (a, b)
            divide(L | {a, b}, E1)
            divide(V - L, E2)
            return
        parallel = defaultdict(dict)
        for i, (a, b) in arcs.items():
            parallel[tuple(sorted((a, b)))][i] = (a, b)
        final = {}
        for edge, group in parallel.items():
            if len(group) == 1:
                final.update(group)
                continue
            serial -= 1
            group[serial] = edge
            node(edge, group)
            final[serial] = edge
        node(V, final)

    edges = dict(enumerate(g.edges))
    divide(set(g), edges)

    def create_tree():
        T = nx.Graph()
        T.add_nodes_from(parts)
        ends = {}
        for t, arcs in parts.items():
            for i in arcs:
                if i >= 0:
                    continue
                if i in ends:
                    T.add_edge(t, ends[i], label=i)
                else:
                    ends[i] = t
        assert nx.is_tree(T)
        return T

    tree = create_tree()
    merged = 0
    while True:
        pair = next(((i, j) for i, j in tree.edges
                     if len(vertices[i]) == len(vertices[j]) == 2), None)
        if pair is None:
            break
        i, j = pair
        f = tree[i][j]["label"]
        parts[i].update(parts.pop(j))
        del parts[i][f], vertices[j]
        merged += 1
        tree = create_tree()
    return vertices, parts, edges, tree, merged


def validate(g):
    vertices, parts, edges, tree, merged = tree_decompose(g)
    n = len(g)
    count = 0
    names = {x: {t for t, V in vertices.items() if x in V} for x in g}
    assert all(nx.is_connected(tree.subgraph(owner)) for owner in names.values())
    weights = {t: sum(min(owner) == t for owner in names.values()) for t in tree}
    root = None
    for t in tree:
        components = list(nx.connected_components(tree.subgraph(set(tree) - {t})))
        if all(2*sum(weights[j] for j in U) <= n for U in components):
            root = t
            break
    assert root is not None
    depth = nx.single_source_shortest_path_length(tree, root)
    cycles = []
    lookup = {frozenset(edge): i for i, edge in edges.items()}
    for cyc in nx.cycle_basis(g, root=min(g)):
        cycles.append([lookup[frozenset((u, v))] for u, v in zip(cyc, cyc[1:]+cyc[:1])])

    channels = 0
    for t, local in parts.items():
        graph = nx.MultiGraph()
        graph.add_edges_from(local.values())
        assert set(graph) == vertices[t]
        if len(graph) == 2:
            assert graph.number_of_edges() >= 3
        else:
            assert len(nx.Graph(graph).edges) == len(local)
            if len(graph) > 3:
                assert nx.node_connectivity(nx.Graph(graph)) >= 3
        preimage = {f: f for f in local if f >= 0}
        for j in tree[t]:
            f = tree[t][j]["label"]
            a, b = local[f]
            assert vertices[t] & vertices[j] == {a, b}
            branch = nx.node_connected_component(tree.subgraph(set(tree)-{t}), j)
            used = {i for v in branch for i in parts[v] if i >= 0}
            side = nx.Graph()
            side.add_edges_from(edges[i] for i in used)
            assert nx.has_path(side, a, b)
            assert set(side) & vertices[t] == {a, b}
            for x in set(side) - {a, b}:
                assert side.degree(x) == g.degree(x)
            if depth[j] > depth[t]:
                assert len(side) <= n/2+2
                if depth[j] >= 7:
                    assert len(side) < n/2
                    channels += 1
            for i in used:
                assert i not in preimage
                preimage[i] = f
        assert set(preimage) == set(edges)
        for path in cycles:
            order = [preimage[f] for f in path]
            visits = [x for i, x in enumerate(order) if x != order[i-1]]
            if not visits:
                continue
            assert len(set(visits)) == len(visits)
            closed = nx.MultiGraph()
            closed.add_edges_from(local[x] for x in visits)
            assert nx.is_connected(closed)
            assert all(d == 2 for _, d in closed.degree())
            count += 1
    return len(parts), merged, count, channels

if __name__ == "__main__":
    samples = [g for g in nx.graph_atlas_g()[::7] if len(g) >= 3 and nx.is_biconnected(g)]
    samples.extend(nx.ladder_graph(t) for t in (8, 12, 18))
    samples.extend(nx.complete_bipartite_graph(2, t) for t in (4, 8, 12))
    samples.extend(nx.cycle_graph(t) for t in (23, 40))
    for t in (11, 17, 28):
        g = nx.path_graph(t)
        g.add_edges_from((i, i+2) for i in range(t-2))
        samples.append(g)
    data = list(map(validate, samples))
    print("Biconnected graphs", len(samples))
    totals = tuple(map(sum, zip(*data)))
    print("Final nodes, merged dipoles, projected circuits, deep sides", totals)
    assert totals[1] and totals[3]
