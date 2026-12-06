"""Physical terminal spectra and a bounded-chordality, growing parity gap."""
import argparse
import gzip
import hashlib
import json
from collections import Counter, deque
from pathlib import Path

import networkx as nx


def rows_graph(path):
    lines = path.read_text().splitlines()
    size = int(lines[0].removeprefix("n"))
    graph = nx.Graph()
    for x, row in enumerate(lines[1:size+1]):
        for entry in row.rstrip(";.").split(","):
            graph.add_edge(x, int(entry))
    assert len(graph) == size and set(dict(graph.degree()).values()) == {3}
    return double_cover(graph)


def double_cover(graph):
    result = nx.Graph()
    for a, b in graph.edges():
        result.add_edge(2*a, 2*b+1)
        result.add_edge(2*b, 2*a+1)
    return result


def girth_beyond(graph, bound):
    # A BFS tree to radius floor(bound/2) sees a non-tree edge of any
    # shortest circuit of length at most bound when rooted on that circuit.
    for root in graph:
        parent = {root: None}
        dist = {root: 0}
        queue = deque([root])
        while queue:
            v = queue.popleft()
            for w in graph[v]:
                if w in dist:
                    if w != parent[v] and v != parent[w] and dist[v]+dist[w]+1 <= bound:
                        return False
                elif dist[v] < bound//2:
                    parent[w] = v
                    dist[w] = dist[v]+1
                    queue.append(w)
    return True


def build(base, steps):
    graph = nx.Graph()
    top = list(range(steps+1))
    bottom = list(range(steps+1, 2*steps+2))
    graph.add_nodes_from(top+bottom)
    graph.add_edges_from((top[i], bottom[i]) for i in range(1, steps))
    a, b = next(iter(base.edges()))
    punctured = base.copy()
    punctured.remove_edge(a, b)
    low = nx.shortest_path_length(punctured, a, b)+2
    x, y = sorted(base[a])[:2]
    fresh = len(graph)

    def add_copy(template, identify):
        nonlocal fresh
        mapping = dict(identify)
        for v in sorted(template):
            if v not in mapping:
                mapping[v] = fresh
                fresh += 1
        graph.add_edges_from((mapping[u], mapping[v]) for u, v in template.edges())
        return mapping

    near = add_copy(base, {})
    graph.add_edges_from([(top[0], near[x]), (bottom[0], near[y])])
    add_copy(base, {x: top[-1], y: bottom[-1]})
    for rail in (top, bottom):
        for s, t in zip(rail, rail[1:]):
            mapping = add_copy(punctured, {})
            graph.add_edges_from([(s, mapping[a]), (t, mapping[b])])
    return graph, top[0], bottom[0], low


def check(base, steps, bound, direct=False):
    assert nx.is_bipartite(base) and nx.is_biconnected(base)
    assert set(dict(base.degree()).values()) == {3}
    assert girth_beyond(base, bound)
    graph, s, t, unit = build(base, steps)
    assert nx.is_biconnected(graph) and nx.number_of_selfloops(graph) == 0
    degrees = dict(graph.degree())
    assert {v for v, d in degrees.items() if d == 2} == {s, t}
    assert min(degrees.values()) == 2 and max(degrees.values()) == 4
    assert girth_beyond(graph, bound)
    near_hi = len(base)+1
    far_lo = 2*steps*unit+2
    assert far_lo > near_hi
    data = dict(vertices=len(graph), edges=graph.number_of_edges(),
                degree_counts=dict(Counter(degrees.values())), ports=[s,t],
                excluded_cycle_lengths_through=bound, rail_min=unit,
                even_near_upper=near_hi, even_far_lower=far_lo,
                induced_cycle_upper=4*len(base)+6)
    if direct:
        spectrum = Counter(len(p)-1 for p in nx.all_simple_paths(graph,s,t))
        evens = sorted(n for n in spectrum if n%2 == 0)
        assert evens[0] <= near_hi and evens[-1] >= far_lo
        assert all(n <= near_hi or n >= far_lo for n in evens)
        data.update(exact_path_count=sum(spectrum.values()), exact_even_lengths=evens)
    return graph, data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    small = nx.complete_bipartite_graph(3,3)
    print("small direct", json.dumps(check(small, 2, 3, True)[1], sort_keys=True))
    base = rows_graph(here.parent/"reviewer"/"cage09.dr")
    graph, data = check(base, 12, 8)
    payload = "".join(f"{a} {b}\n" for a,b in sorted(tuple(sorted(e)) for e in graph.edges())).encode()
    data["edge_sha256"] = hashlib.sha256(payload).hexdigest()
    print("girth control",json.dumps(data,sort_keys=True))
    if args.save:
        (here/"terminal_gap_control.edges.gz").write_bytes(gzip.compress(payload,mtime=0))
