"""Weighted small-cut test for radial_light_cuts.md."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(202701021139)
counts = Counter()


def edges_on(path):
    return {frozenset(e) for e in zip(path, path[1:])}


def check(T):
    for x,y in T.edges:
        T[x][y]["weight"] = rng.randrange(1, 7)
    pairs = list(T.edges)
    for _ in range(4):
        omit = rng.sample(pairs,1+rng.randrange(min(4, len(pairs))))
        H = T.copy()
        H.remove_edges_from(omit)
        if not nx.is_connected(H):
            continue
        counts["graphs"] += 1
        dist = dict(nx.all_pairs_dijkstra_path_length(H,weight="weight"))
        D = max(max(d.values()) for d in dist.values())
        L = max(H[u][v]["weight"] for u,v in H.edges)
        U = set()
        for u,v in omit:
            U |= edges_on(nx.shortest_path(H,u,v,weight="weight"))
        assert len(U)<=len(omit)*D
        covered = U.copy()
        for f in U:
            G = H.copy()
            G.remove_edge(*f)
            covered.update(map(frozenset,nx.bridges(G)))
        for u,v in H.edges:
            e = frozenset((u,v))
            G = H.copy()
            G.remove_edge(u,v)
            if not nx.has_path(G,u,v):
                assert e in U
                counts["bridges"] += 1
                continue
            path = nx.shortest_path(G,u,v,weight="weight")
            fset = set()
            backup = nx.Graph()
            nx.add_path(backup,path)
            for f in edges_on(path):
                F = G.copy()
                F.remove_edge(*f)
                if not nx.has_path(F,u,v):
                    fset.add(f)
                    assert f in U or e in U
                else:
                    q = nx.shortest_path(F,u,v,weight="weight")
                    assert nx.path_weight(F,q,"weight")<=6*D+2*L
                    nx.add_path(backup,q)
            if fset:
                assert e in covered
                counts["small_cuts"] += 1
            else:
                assert nx.edge_connectivity(backup,u,v)>=2
                counts["surviving_pairs"] += 1


for T in nx.graph_atlas_g():
    if len(T)<4 or min(dict(T.degree()).values())<3 or nx.node_connectivity(T)<3:
        continue
    check(T)
print("PASS  common paths, one or two edge losses and retained alternatives")
print("  ".join("%s=%d"%x for x in counts.items()))
