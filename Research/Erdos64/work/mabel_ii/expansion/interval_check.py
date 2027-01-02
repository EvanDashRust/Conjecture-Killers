"""Finite projection, path-union and simultaneous-replacement regressions."""
from collections import Counter
from itertools import combinations, product
import random
import networkx as nx


rng = random.Random(640812)
counts = Counter()


def key(v, w):
    return (min(v, w), max(v, w))


def edges(path):
    return {key(v, w) for v, w in zip(path, path[1:])}


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def atlas_controls():
    for G in nx.graph_atlas_g():
        if len(G) < 3 or not nx.is_biconnected(G) or len(G.edges) > 11:
            continue
        es = sorted(edges for edges in (key(v,w) for v,w in G.edges))
        basis = [edges(p+[p[0]]) for p in nx.cycle_basis(G)]
        for _ in range(25):
            E = {e for e in es if rng.randrange(2)}
            if not E:
                continue
            J = nx.Graph(list(E))
            k = nx.number_connected_components(J)
            B = [v for v in J if len(J[v]) < len(G[v])]
            chosen = rng.sample(B, rng.randrange(len(B)+1))
            rows = []
            for c in basis:
                row = sum(((sum(v in e for e in c & E)) % 2) << i
                          for i, v in enumerate(chosen))
                rows.append(row)
            assert 2*(binary_rank(rows)+k) >= len(chosen)
            counts["selected incidence projections"] += 1
        for x, y in combinations(G, 2):
            paths = list(nx.all_simple_paths(G, x, y))
            paths.sort(key=len)
            for a in sorted(set(len(p)-1 for p in paths)):
                F = nx.Graph()
                for p in paths:
                    if len(p)-1 <= a:
                        F.add_edges_from(zip(p, p[1:]))
                extra = [len(p)-1 for p in paths
                         if len(p)-1>a and all(F.has_edge(i,j) for i,j in zip(p,p[1:]))]
                if extra:
                    assert min(extra)<3*a+2
                    counts["recombinations above cap"] += 1
                counts["unions at terminal caps"] += 1
            d = len(paths[0])-1
            best = [p for p in paths if len(p)-1==d]
            for P in best[:3]:
                if d<2:
                    continue
                for j in range(1,d):
                    D = dict(nx.all_pairs_shortest_path_length(G))
                    def both(u, v):
                        return [p for p in nx.all_simple_paths(G,u,v)
                                if all(max(D[w][u],D[w][v])<D[u][v] for w in p[1:-1])]
                    for a, b in product(both(x,P[j]),both(P[j], y)):
                        total = a+b[1:]
                        assert len(total)==len(set(total))
                        assert all(D[x][v]<d and D[y][v]<d for v in total[1:-1])
                        counts["adjacent protected choices"] += 1


def collars():
    # Layered random graphs, induced horizontal fibers of small diameter.
    # Use edge monotonicity only. Dyadic avoidance is not needed for the splice.
    for _ in range(200):
        n = 60
        G = nx.Graph()
        layers = [[(i,j) for j in range(3 if 0<i<n else 1)] for i in range(n+1)]
        for L in layers:
            G.add_nodes_from(L)
            G.add_edges_from(combinations(L,2))
        for A,B in zip(layers,layers[1:]):
            for a in A:
                G.add_edge(a,rng.choice(B))
            for b in B:
                G.add_edge(rng.choice(A),b)
        u,v=layers[0][0],layers[n][0]
        P = nx.shortest_path(G,u,v)
        i = rng.randrange(18,42)
        for x in layers[i]:
            Q=nx.shortest_path(G,u,x)
            tail=P[:4]+([] if P[3]==Q[3] else [Q[3]])+Q[4:6]
            assert len(tail)==len(set(tail)) and len(tail)-1 in (5,6)
            route = tail+Q[6:]
            assert nx.is_simple_path(G,route)
            assert all(w[0]<=5 for w in tail)
            assert all(0<w[0]<i for w in route[1:-1])
            counts["short collar joins"] += 1

    # The first opposite-ball invariant already fails with two roads.
    G = nx.path_graph(101)
    left = [0]+list(range(101,141))
    detour = [left[-1]]+list(range(141,150))+[44]
    nx.add_path(G,left)
    nx.add_path(G,detour)
    u,v,x,y=0,100,left[-1],44
    # Connect the two open parts without shortening the detour.
    nx.add_path(G,[42]+list(range(151,170))+[145])
    f = dict(nx.single_source_shortest_path_length(G,u))
    g = dict(nx.single_source_shortest_path_length(G,v))
    W=G.subgraph([w for w in G if f[w]>40 and g[w]>56])
    assert f[x]==40 and g[y]==56 and all(w in W for w in detour[1:-1])
    assert nx.has_path(W,42,145) and g[x]>60 and g[left[1]]>=100
    assert nx.is_simple_path(G,left+detour[1:]+list(range(45,101)))
    counts["opposite ball regression"] += 1


def arithmetic():
    from fractions import Fraction as F
    from math import ceil
    c0 = F(1,10**7)
    rho = c0/100
    for _ in range(3000):
        eps = F(rng.randint(1,9999),50000)
        xi = min(eps/20,c0/200)
        a=1+xi
        L=2+F(rng.randrange(51),100)-xi
        b=1+c0+F(rng.randrange(1000),1000)*(L-eps-1-c0)
        H=rng.randint(1,999)
        d=ceil(1000*(H+1)/(eps*rho))
        m=int(rho*d)
        t=5*H
        assert a*(d-m-2*t)+10*m+2*t+2*H+2 <= (1+c0)*d
        assert b*(d-m-2*t)+L*m+2*t-2 >= (b+rho*(L-b)/4)*d
        counts["collar arithmetic"]+=1


if __name__=="__main__":
    atlas_controls()
    collars()
    arithmetic()
    for name,n in sorted(counts.items()):
        print(name,n)
    print("PASS. Rank, costs, path lengths and joins only.")
