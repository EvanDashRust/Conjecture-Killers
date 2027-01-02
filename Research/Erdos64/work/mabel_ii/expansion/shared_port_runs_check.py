"""Run python -B shared_port_runs_check.py with NetworkX."""
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(772002)


def core_test(G):
    tested = 0
    for x,y in combinations(G,2):
        H = G.copy()
        if H.has_edge(x,y):
            H.remove_edge(x,y)
        U = set(H)-{x,y}
        if not H[x] or not H[y] or not nx.is_connected(H.subgraph(U)):
            continue
        paths = list(nx.all_simple_paths(H,x,y))
        Q = {v for path in paths for v in path[1:-1]}
        p = max(map(len,paths))-1
        J = H.subgraph(Q)
        assert nx.is_connected(J)
        assert nx.diameter(J)<=3*p
        parts = list(nx.connected_components(H.subgraph(U-Q)))
        for part in parts:
            assert len(set(nx.node_boundary(H,part))&Q)==1
            if nx.is_biconnected(G):
                assert set(nx.node_boundary(H,part)) & {x,y}
        tested += 1
    return tested


def circuit_test(m):
    adj = []
    for j in range(m):
        typ = rng.choice("STSBC")
        lo = rng.randrange(2,15)
        if typ=="C":
            lo = 1
        adj.append((typ,lo,rng.randrange(5)==0))
    cut = [j for j,(t,w,out) in enumerate(adj) if t in "SB" or out]
    if not cut:
        return 0
    L = max(w for t,w,out in adj)
    b = sum(w for t,w,out in adj)
    J = ordinary = P = 0
    for j,r in zip(cut,cut[1:]+[cut[0]+m]):
        t,w,out = adj[j]
        run = [adj[i%m] for i in range(j+1,r)]
        assert all(x in "TC" and not off for x,ww,off in run)
        q = sum(ww for x,ww,off in run)
        L = max(L,q)
        if t=="S":
            J += w+q
        elif t=="B":
            P += w+q
        else:
            ordinary += w+q
    assert ordinary<=2*L*sum(1 for t,w,out in adj if out)
    assert b==J+ordinary+P
    return 1


def packing_test():
    Y = set(range(6))
    names = set(range(6,10))
    G = nx.Graph()
    G.add_nodes_from(Y|names)
    for y in Y:
        for v in sorted(Y|names):
            if v>y and rng.randrange(4)==0:
                G.add_edge(v,y)
    R = max(1,max(G.degree(v) for v in names))
    D = rng.randint(1,4)
    paths = []
    for a,b in combinations(sorted(Y),2):
        for p in nx.all_simple_paths(G,a,b,cutoff=2*D):
            if len(set(p)&Y)==D+1:
                paths.append(set(p))
    rng.shuffle(paths)
    used,cut = set(),set()
    q = 0
    for p in paths:
        if p&used:
            continue
        q += 1
        used.update(p)
        cut |= p&Y
        for name in p&names:
            cut |= set(G[name])
    assert len(cut)<=q*(2*D+1)*R
    assert all(p&cut for p in paths)
    return len(paths),q


if __name__=="__main__":
    graphs = [G for G in nx.graph_atlas_g() if 3<=len(G)<=6 and nx.is_connected(G)]
    print("Open-core tests",sum(map(core_test,graphs)))
    print("Cyclic charges",sum(circuit_test(rng.randint(3,20)) for _ in range(5000)))
    data = [packing_test() for _ in range(150)]
    print("Admissible lists and disjoint packings",*map(sum,zip(*data)))
