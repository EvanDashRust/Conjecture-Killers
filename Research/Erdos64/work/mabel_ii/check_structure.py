"""Small finite checks of the separator and lifting arguments.
Uses the independent path enumerator below, not the cycle generator for the LP.
"""
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path

import networkx as nx


def terminal_paths(g, w, s, start):
    # Distinct terminals, no internal terminal, nonempty interior.
    def dfs(v, path):
        for u in g[v]:
            if u in w and u not in path:
                yield from dfs(u, path+[u])
            elif u in s and u != start:
                yield path+[u]
    for a in g[start]:
        if a in w:
            yield from dfs(a, [start, a])


def terminal_test():
    tested = forced = triangles = four_only = exits = routecount = graphs = 0
    for g in nx.graph_atlas_g():
        if len(g) < 4 or min(dict(g.degree()).values()) < 3 or nx.node_connectivity(g) < 3:
            continue
        graphs += 1
        for size in range(3, len(g)-1):
            for subset in combinations(g, size):
                s = set(subset)
                for w in nx.connected_components(g.subgraph(set(g)-s)):
                    # Also include potential single-joint systems by calling
                    # one of the outside sites the joint, the rest the cut.
                    labels = {z for v in w for z in g[v] if z in s}
                    assert len(labels) >= 3
                    tested += 1
                    pairs = {tuple(sorted((u, v))): set() for u, v in g.edges()
                             if {u, v} & w}
                    for a in labels:
                        for path in terminal_paths(g, w, s, a):
                            b = path[-1]
                            if a < b:
                                assert len(path) == len(set(path))
                                routecount += 1
                                for u, v in zip(path, path[1:]):
                                    pairs[tuple(sorted((u, v)))].add((a, b))
                    for (u, v), ps in pairs.items():
                        for h in labels:
                            if {u, v} <= w | {h}:
                                ys = {a+b-h for a, b in ps if h in (a, b)}
                                assert len(ys) >= 2
                                exits += 1
                        if {u, v} <= w:
                            forced += 1
                            hs = nx.Graph()
                            hs.add_nodes_from(labels)
                            hs.add_edges_from(ps)
                            comp = nx.complement(hs)
                            parts = list(nx.connected_components(comp))
                            for p in parts:
                                assert comp.subgraph(p).number_of_edges() == len(p)*(len(p)-1)//2
                            assert len(parts) >= 2
                            if len(parts) == 2:
                                assert min(map(len, parts)) >= 2
                                four_only += 1
                            else:
                                triangles += 1
    print("3-connected atlas graphs", graphs, "component tests", tested)
    print("simple terminal paths", routecount, "internal edge pair systems", forced)
    print("containing triangle", triangles, "complete bipartite with four-cycle", four_only)
    print("joint, witness edge, at least two exit labels", exits)


def verify_lp():
    for name, d in sorted(json.loads(Path(__file__).with_name("lp_witnesses.json")
                                      .read_text(encoding="utf8")).items()):
        es = [tuple(e) for e in d["edges"]]
        g = nx.Graph()
        g.add_edges_from(es)
        f = d["F"]
        x = {int(c): Fraction(v) for c, v in d["pack"].items()}
        y = {int(i): Fraction(v) for i, v in d["dual"].items()}
        assert all(v > 0 for v in [*x.values(), *y.values()])
        all_cycles = set()
        edge_ids = {frozenset(e): i for i, e in enumerate(es)}
        for path in nx.simple_cycles(g):
            mask = sum(1 << edge_ids[frozenset((a, b))]
                       for a, b in zip(path, path[1:]+path[:1]))
            if (mask & f).bit_count() < 3:
                continue
            all_cycles.add(mask)
            assert sum(v for i, v in y.items() if mask >> i & 1) >= (mask & f).bit_count()
        assert set(x) <= all_cycles
        assert all(sum(v for c, v in x.items() if c >> i & 1) <= 1 for i in range(len(es)))
        assert sum(v*(c & f).bit_count() for c, v in x.items()) == sum(y.values()) == Fraction(d["opt"])
        print(name, "qualifying columns", len(all_cycles), "exact duality", d["opt"])


def replicated_triangles():
    # Three outside vertices, a disjoint triangle per W with a perfect
    # matching to them. Mark one internal edge per copy. Every cycle uses
    # at most three components. This shows why an arbitrary target 4 fails.
    for r in range(3, 9):
        g = nx.Graph()
        f = set()
        for j in range(1, r+1):
            nodes = [3*j+i for i in range(3)]
            nx.add_cycle(g, nodes)
            g.add_edges_from(zip(range(3), nodes))
            f.add(frozenset(nodes[:2]))
        assert nx.node_connectivity(g) == 3
        hits = [sum(frozenset((a, b)) in f for a, b in zip(c, c[1:]+c[:1]))
                for c in nx.simple_cycles(g)]
        assert max(hits) == 3
    print("three-boundary triangle copies r=3..8, maximum matching hits = 3")


if __name__ == "__main__":
    assert __debug__
    verify_lp()
    replicated_triangles()
    terminal_test()
