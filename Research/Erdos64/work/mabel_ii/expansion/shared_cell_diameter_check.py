"""Run python -B shared_cell_diameter_check.py with NetworkX."""
from itertools import combinations
from random import Random
import networkx as nx
from shared_power_cut_check import bisection

rng = Random(62862)


def small():
    tests = omissions = 0
    for _ in range(180):
        n = rng.randint(5,9)
        h = rng.randint(2,n-3)
        U = set(range(h))
        Y = set(range(h,n))
        X = nx.path_graph(h)
        X.add_nodes_from(Y)
        for y in Y:
            X.add_edge(y,rng.randrange(h))
        for u,v in combinations(range(n),2):
            if rng.randrange(4)==0:
                X.add_edge(u,v)
        T = max(1,bisection(X))
        s = max([3]+[len(c) for c in nx.cycle_basis(X)])
        H = X.subgraph(Y)
        parts = list(nx.connected_components(H))
        cheap = nx.Graph()
        cheap.add_nodes_from(Y)
        for x,y in combinations(Y,2):
            F = X.subgraph(U|{x,y}).copy()
            if F.has_edge(x,y):
                F.remove_edge(x,y)
            if nx.shortest_path_length(F,x,y)<=s:
                cheap.add_edge(x,y)
        for C in parts:
            for x,y in combinations(C,2):
                assert nx.has_path(cheap,x,y)
                K = X.subgraph(U|{x,y}).copy()
                K.add_edge(x,y)
                d = dict(nx.all_pairs_shortest_path_length(K))
                L = 1
                for B in parts:
                    sites = (B&{x,y}) | (set(nx.node_boundary(X,B))&U)
                    L = max([L]+[d[u][v] for u,v in combinations(sites,2)])
                t = 2
                for z in Y-{x,y}:
                    for u,v in combinations(set(X[z])&U,2):
                        t = max(t,d[u][v])
                        assert d[u][v]<=nx.shortest_path_length(X.subgraph(U|{x,y}),u,v)
                        omissions += 1
                assert L<=(len(Y)-1)*s+len(Y)*t+2
                assert bisection(K)<=3*(L*T+L)+L
                tests += 1
    print("Endpoint comparisons",tests,"omitted label turns",omissions)


def fixture():
    for m in (8,20,50):
        F = nx.Graph()
        pairs = [(i,i+1) for i in range(m)]
        pairs += [("x",0),("x",1),("y",2),("y",3),("z",0),("z",m)]
        for i,(a,b) in enumerate(pairs):
            nx.add_path(F,[a,(i,0),(i,1),b])
        assert nx.is_biconnected(F)
        U = set(F)-{"x","y","z"}
        assert nx.is_connected(F.subgraph(U))
        p = max(len(q)-1 for q in nx.all_simple_paths(F,"x","y"))
        H = F.subgraph(U|{"x","y"})
        t = max(len(q)-1 for q in nx.all_simple_paths(H,"x","y"))
        assert p>=3*m and t<=15
        print("Third label required, unrestricted and proper maxima",p,t)


if __name__=="__main__":
    small()
    fixture()
