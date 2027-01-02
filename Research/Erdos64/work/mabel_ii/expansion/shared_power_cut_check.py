"""Run python -B shared_power_cut_check.py with NetworkX."""
from itertools import combinations, product
from random import Random
import networkx as nx

rng = Random(901224)


def bisection(G):
    # A path missing the open t-ball exists exactly when its ends
    # remain connected after removing the smaller distances.
    d = dict(nx.all_pairs_shortest_path_length(G))
    best = 0
    for x,y in combinations(G,2):
        for z in G:
            if d[x][z]+d[z][y] != d[x][y]:
                continue
            for t in range(best+1,1+min(d[x][z],d[y][z])):
                alive = [v for v in G if d[z][v] >= t]
                if nx.has_path(G.subgraph(alive),x,y):
                    best = t
                else:
                    break
    return best


def cuts():
    counts = [0,0]
    moves = 0
    for G in nx.graph_atlas_g():
        if not 3<=len(G)<=5 or not nx.is_connected(G):
            continue
        T = max(1,bisection(G))
        for m in range(1,len(G)-1):
            for values in combinations(G,m):
                U = set(values)
                if not nx.is_connected(G.subgraph(U)):
                    continue
                Y = set(nx.node_boundary(G,U))
                if len(Y)<2:
                    continue
                H = G.subgraph(set(G)-U)
                for j in range(1,len(Y)):
                    for zero in combinations(sorted(Y),j):
                        A = set(zero)
                        B = Y-A
                        if min(Y) not in A:
                            continue
                        if not all(group <= nx.node_connected_component(H,min(group))
                                   for group in (A,B)):
                            continue
                        closed = nx.is_connected(H)
                        F = G.subgraph(U).copy()
                        F.add_nodes_from(["L","R"])
                        if closed:
                            F.add_edge("L","R")
                        for name,group in (("L",A),("R",B)):
                            for u in U:
                                if set(G[u]) & group:
                                    F.add_edge(name,u)
                        assert bisection(F) <= 3*(T+int(closed))+1
                        counts[int(closed)] += 1
                        actual = [p for x,y in product(A,B)
                                  for p in nx.all_simple_paths(G,x,y)
                                  if len(p)>2 and set(p[1:-1]) <= U]
                        formal = [p for p in nx.all_simple_paths(F,"L","R")
                                  if len(p)>2]
                        assert {len(p) for p in actual} == {len(p) for p in formal}
                        for p in actual:
                            for q in formal:
                                x = p[0] if q[1]==p[1] else min(A & set(G[q[1]]))
                                y = p[-1] if q[-2]==p[-2] else min(B & set(G[q[-2]]))
                                real = [x]+q[1:-1]+[y]
                                assert nx.is_simple_path(G,real)
                                def links(w):
                                    return {frozenset(e) for e in zip(w,w[1:])}
                                assert len(links(p)-links(real)) == len(
                                    links(["L"]+p[1:-1]+["R"])-links(q))
                                moves += 1
    print("Separated and connected color tests",counts,"old-edge comparisons",moves)


def retract():
    tested = shortest = 0
    for _ in range(300):
        X = nx.Graph()
        G = nx.Graph()
        F = {}
        L = 1
        for e in range(3):
            t = rng.randint(2,6)
            path = [e]+[(e, i) for i in range(1,t)]+[(e+1)%3]
            H = nx.path_graph(path)
            H.add_edge((e,1),(e,"off"))
            for a,b in combinations(list(H),2):
                if rng.randrange(12)==0:
                    H.add_edge(a,b)
            dist = dict(nx.all_pairs_shortest_path_length(H))
            A = 1+t-dist[path[0]][path[-1]]
            L = max(L,A)
            for v in H:
                f = min(t,min(i+A*dist[v][w] for i,w in enumerate(path)))
                if v in path:
                    assert path[f] == v
                F[v] = path[f]
            X.add_edges_from(H.edges)
            nx.add_path(G,path)
        residual = dict(nx.all_pairs_shortest_path_length(G))
        assert all(residual[F[x]][F[y]]<=L for x,y in X.edges)
        if L==1:
            ambient = dict(nx.all_pairs_shortest_path_length(X))
            assert all(residual[x][y] == ambient[x][y] for x,y in combinations(G,2))
            shortest += 1
        tested += 1
    print("Selected-path retractions",tested,"isometric choices",shortest)


if __name__=="__main__":
    cuts()
    retract()
