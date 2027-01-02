"""Run python -B shared_cell_portals_check.py with NetworkX."""
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(70123)


def arbitrary_subgraphs():
    tests = 0
    for _ in range(250):
        n = rng.randrange(4,12)
        G = nx.path_graph(n)
        F = G.copy()
        for u,v in combinations(range(n),2):
            if rng.randrange(4)==0:
                G.add_edge(u,v)
                if rng.randrange(3)==0:
                    F.add_edge(u,v)
        s = max([3]+[len(c) for c in nx.cycle_basis(G)])
        H = nx.difference(G,F)
        b = sum(1 for v in H if H.degree(v))
        for part in nx.connected_components(H):
            for x,y in combinations(part,2):
                assert nx.shortest_path_length(F,x,y)<=s*(b-1)
                tests += 1
    print("Omitted-edge exterior pairs",tests)


def cut(H,A,P):
    for size in range(len(H)+1):
        for nodes in combinations(H,size):
            Z = set(nodes)
            if (A & set(P))-Z:
                continue
            components = list(nx.connected_components(H.subgraph(set(H)-Z)))
            if any(C&A and C&set(P) for C in components):
                continue
            keep = set(P)
            for C in components:
                if C&set(P):
                    keep |= C | set(nx.node_boundary(H,C))
            F = H.subgraph(keep)
            assert nx.is_connected(F) and nx.is_simple_path(F,P)
            assert all(v not in A and F.degree(v)==H.degree(v) for v in keep-Z)
            return len(Z)
    raise AssertionError


def projected():
    tests = expensive = 0
    for _ in range(130):
        n = rng.randrange(3,8)
        U = set(range(n))
        G = nx.path_graph(n)
        for x,y in combinations(U,2):
            if rng.randrange(7)==0:
                G.add_edge(x,y)
        Y = list(range(n,n+rng.randint(2,4)))
        feet = {v:set(rng.sample(sorted(U),rng.randint(1,n))) for v in Y}
        for v in Y:
            G.add_edges_from((v,u) for u in feet[v])
        G.add_edges_from(combinations(Y,2))
        core = G.subgraph(U)
        spread = {v:max([0]+[len(p)-1 for a,b in combinations(feet[v],2)
                              for p in nx.all_simple_paths(core,a,b)])
                  for v in Y}
        d = sum(G.degree(v)<3 for v in U)
        s = max([3]+[len(c) for c in nx.cycle_basis(G)])
        L = nx.Graph()
        L.add_nodes_from(Y)
        for x,y in combinations(Y,2):
            K = G.subgraph(U|{x,y}).copy()
            K.remove_edge(x,y)
            P = max(nx.all_simple_paths(K,x,y),key=len)
            A = {v for v in K if G.degree(v)<3 or K.degree(v)!=G.degree(v)}
            rho = cut(K,A|{x,y},P)
            assert rho<=2+d+sum(min(len(feet[z]),spread[z]+1)
                                for z in set(Y)-{x,y})
            assert max(spread[x],spread[y])<=2*(len(P)-1)
            D = nx.shortest_path_length(K,x,y)
            assert D<=s*(rho-1)
            if D<=s:
                L.add_edge(x,y)
            expensive += int(rho<len(A|{x,y}))
            tests += 1
        assert nx.is_connected(L)
    print("Maximum proper passages",tests,"strict reductions in low count",expensive)


def selections():
    tests = 0
    # Long paths with a label at every site and local labels attached
    # near the two ends. The shared label can be one of the endpoints.
    for b in range(3,12):
        H = 100
        epsilon = 1/2
        m = 100*b*H*9**(b+1)
        assert m>8*b*H*(1+4/epsilon)**(b+1)
        for mask in range(1,2**(b-1)):
            matched = [i for i in range(b-1) if mask>>i & 1]
            for i in matched:
                foot = i*m//(b-2)
                d = 2
                p = max(foot,m-foot)+2
                assert p>=H and d<=epsilon*p
            tests += 1
    print("Long and cheap fixed pairs across cuts",tests)


if __name__ == "__main__":
    arbitrary_subgraphs()
    projected()
    selections()
