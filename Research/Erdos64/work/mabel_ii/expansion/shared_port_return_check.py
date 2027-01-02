"""Run python -B shared_port_return_check.py with NetworkX."""
from random import Random
from itertools import combinations
import networkx as nx
from shared_power_cut_check import bisection

rng = Random(202719)


def edge(a,b):
    return tuple(sorted((a,b)))


def check(X,K,S):
    T = max(1,bisection(X))
    s = 2*T+1
    U = set(X)-K
    R = X.subgraph(U)
    for part in nx.connected_components(X.subgraph(U-S)):
        assert len(K & set(nx.node_boundary(X,part))) <= 1
    H = X.subgraph(K).copy()
    d,path = nx.multi_source_dijkstra(X,K)
    A = {v for v in S if d[v]<=s}
    trees = nx.Graph()
    extra = set()
    if A:
        dist,paths = nx.multi_source_dijkstra(R,A)
        for a in K:
            for v in X[a]:
                if dist.get(v,s+1)>s:
                    continue
                H.add_edge(a,v)
                nx.add_path(H,paths[v])
                nx.add_path(trees,paths[v])
        assert not trees or nx.is_forest(trees)
    def put(route):
        nx.add_path(H,route)
        extra.update(edge(a,b) for a,b in zip(route,route[1:]))
    for v in A:
        put(path[v])
    for a,b in combinations(sorted(A),2):
        if nx.has_path(R,a,b):
            q = nx.shortest_path(R,a,b)
            if len(q)-1<=2*s:
                put(q)
    assert nx.is_connected(H)
    assert len(extra)<=s*len(S)**2
    assert bisection(H)<=2*(6*s+49*s*s)
    old = dict(nx.all_pairs_shortest_path_length(X))
    now = dict(nx.all_pairs_shortest_path_length(H))
    for x,y in combinations(H,2):
        if x in K and y in K:
            assert now[x][y]<=7*s*old[x][y]
            if old[x][y]<=s:
                assert now[x][y]<=7*old[x][y]
        if old[x][y]<=s:
            assert now[x][y]<=6*s+49*s*s
    cycles = 0
    for C in nx.simple_cycles(H):
        walk = list(zip(C,C[1:]+C[:1]))
        outside = sum(a not in K or b not in K for a,b in walk)
        crossed = sum((a in K)!=(b in K) for a,b in walk)
        assert crossed<=2*(len(S)+1)
        assert outside<=crossed+len(extra)+2*s*(crossed+len(extra)+1)
        cycles += 1
    return cycles,len(X)-len(H),len(extra)


def samples():
    for _ in range(120):
        k = rng.randrange(3,7)
        K = set(range(k))
        X = nx.cycle_graph(k)
        S = set(range(k,k+rng.randrange(4)))
        for a in S:
            X.add_edge(a,rng.randrange(k))
        nxt = k+len(S)
        for j in range(3):
            length = rng.randrange(1,4)
            new = list(range(nxt,nxt+length))
            nxt += length
            u = rng.randrange(k)
            nx.add_path(X,[u]+new)
            for w in new:
                if rng.randrange(3)==0:
                    X.add_edge(u,w)
                if S and rng.randrange(2):
                    X.add_edge(w,rng.choice(sorted(S)))
        yield check(X,K,S)


if __name__=="__main__":
    data = list(samples())
    print("Graph tests",len(data))
    print("Cycles, unretained vertices, extra edges",*(sum(t) for t in zip(*data)))
