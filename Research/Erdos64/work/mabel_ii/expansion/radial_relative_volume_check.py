"""Graph-level controls of relative volume histories, not tests of a cutoff."""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx

counts = Counter()


def descendants(graph, part, S, x, q, r):
    h = graph.subgraph(part).copy()
    distances = nx.single_source_shortest_path_length(h, x)
    rows = []
    for block in nx.biconnected_components(h):
        entrance = min(block, key=distances.get)
        side = h.copy()
        side.remove_node(entrance)
        interior = nx.node_connected_component(side, next(iter(block - {entrance})))
        heavy = sum(1 for u in interior for v in graph[u] if v in S) >= 3
        cycle = max(nx.simple_cycles(h.subgraph(block)), key=len, default=[])
        rows.append((block, entrance, interior, heavy, cycle))
    for heavy in (False, True):
        selected = [row for row in rows if row[3] == heavy and len(row[4]) < (q if heavy else r)]
        all_gates = {row[1] for row in selected}
        without = h.copy()
        without.remove_nodes_from(all_gates)
        for comp in nx.connected_components(without):
            assert sum(bool(row[0] & comp) for row in selected) <= 1
            counts["separated blocks"] += 1
    candidates = [row for row in rows if len(row[4]) >= (q if row[3] else r)]
    winners = [row for row in candidates if not any(row[2] < other[2] for other in candidates)]
    for v, w in combinations(winners, 2):
        assert not (v[2] & w[2])
        assert v[1] not in w[2] and w[1] not in v[2]
    return [(x, h, row) for row in winners]


def fan(block, u, cycle):
    sites = set(cycle)
    answer = nx.Graph()
    nx.add_cycle(answer, cycle)
    if u not in sites:
        # Orient two paths to distinct first hits, keeping only the first hits.
        b = block.copy()
        b.add_edges_from([(-1, v) for v in cycle])
        routes = list(nx.node_disjoint_paths(b, u, -1, cutoff=2))
        assert len(routes) == 2
        for path in routes:
            at = next(i for i,v in enumerate(path) if v in sites)
            nx.add_path(answer, path[:at+1])
    return answer

def history(graph, S, active, q=3, r=4):
    winners = []
    for part, path in active:
        assert nx.is_simple_path(graph, path)
        assert set(path[:-1]) <= S
        assert set(path) & part == {path[-1]}
        for x, h, row in descendants(graph, part, S, path[-1], q, r):
            winners.append((path, x, h, row))
    charged = set.union(*(part for part, _ in active))
    for heavy in (False, True):
        cut = S.copy()
        details = []
        for old, x, h, (block, u, interior, status, cycle) in winners:
            if status != heavy:
                continue
            tail = nx.shortest_path(h, x, u)
            assert not (set(tail) & interior)
            f = fan(h.subgraph(block), u, cycle)
            cut.update(tail)
            cut.update(f)
            details.append((old + tail[1:], interior, f))
            counts["heavy choices" if heavy else "light choices"] += 1
        if len(details) > 1:
            counts["shared cuts"] += 1
        remainder = graph.subgraph(set(graph)-cut)
        nxt = []
        for tail, sites, f in details:
            assert (sites & cut) == (set(f)-{tail[-1]})
            for remaining in nx.connected_components(graph.subgraph(sites-cut)):
                assert remaining == nx.node_connected_component(remainder, next(iter(remaining)))
                x, y = next((a,b) for a in f if a != tail[-1] for b in graph[a] if b in remaining)
                inside = max(nx.all_simple_paths(f,tail[-1],x), key=len)
                assert 2*(len(inside)-1) >= (q if heavy else r)
                path = tail + inside[1:] + [y]
                assert nx.is_simple_path(graph, path)
                assert remaining <= charged
                charged -= remaining
                nxt.append((remaining, path))
                counts["paid extensions"] += 1
        if nxt:
            history(graph, cut, nxt, q, r)
    counts["charged vertices"] += len(charged)


def run(g, S):
    old = counts["charged vertices"]
    active = [(part, [min(part)]) for part in nx.connected_components(g.subgraph(set(g)-S))]
    if active:
        history(g, S, active)
    assert counts["charged vertices"]-old == len(g)-len(S)
    counts["graphs and cuts"] += 1

if __name__ == "__main__":
    rng = Random(63965)
    for graph in nx.graph_atlas_g():
        if 3 <= len(graph) <= 7 and nx.is_connected(graph):
            run(graph, {rng.choice(list(graph))})
    for _ in range(125):
        graph = nx.Graph()
        graph.add_node(0)
        for i in range(12):
            start = len(graph)
            root = rng.choice(list(graph))
            k = rng.randrange(2, 6)
            nx.add_cycle(graph, [root, *range(start, start+k)])
        cut = {-2, -3}
        for i in graph.copy():
            if rng.randrange(3) == 0:
                graph.add_edge(i, rng.choice(sorted(cut)))
        run(graph, cut)
    for key in sorted(counts):
        print(key, counts[key])
