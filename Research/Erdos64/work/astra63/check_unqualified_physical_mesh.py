"""Local geometry controls for the unqualified physical mesh proof."""
from itertools import combinations
from random import Random
from collections import Counter
import networkx as nx
rng = Random(319903)
C = Counter()


def bracket(m, x, y, orient, link1, link2, cross):
    P = list(range(m+1))
    lo, hi = (x, y) if x[0] < y[0] else (y, x)
    assert link1[0] < lo[0] and hi[1] < link1[1]
    a, b = sorted(link2)
    assert a < y[0] < y[1] < b and (x[1] < a or b < x[0])
    assert bool(orient) == (x[0] < y[0])
    H = nx.path_graph(P)
    nx.add_path(H, [link1[0], m+1, m+2, link1[1]])
    nx.add_path(H, [a, m+3, m+1 if cross else m+4, b])
    interior = list(range(x[0], x[1]+1))+list(range(y[0], y[1]+1))
    H.remove_nodes_from(interior)
    assert nx.has_path(H, x[0]-1, x[1]+1)
    assert nx.has_path(H, y[0]-1, y[1]+1)
    C["cross" if cross else "disjoint"] += 1


for _ in range(5000):
    i, j, a, b, k, c, d, u, v = sorted(rng.sample(list(range(100)), 9))
    for flag in (False, True):
        bracket(100,(a,b),(c,d),1,(i,v),(k,u),flag)
        bracket(100,(c,d),(a,b),0,(i,v),(j,k),flag)


def check_axis(G, P, r, a):
    m = len(P)-1
    D = dict(nx.all_pairs_shortest_path_length(G))
    assert all(D[P[i]][P[j]] >= min(j-i,r)
               for i,j in combinations(range(m+1),2))
    t = list(range(r, m-r+1, r))
    sets = []
    for i in t:
        K = set(nx.single_source_shortest_path_length(G,P[i],cutoff=a))
        assert K.intersection(P)==set(P[i-a:i+a+1])
        if nx.has_path(G.subgraph(set(G)-K), P[0], P[-1]):
            C['outside closure'] += 1
            return
        sets.append(K)
    for A,B in combinations(sets,2):
        assert min(D[x][y] for x in A for y in B) >= r-2*a
    assert D[P[0]][P[-1]] >= (len(sets)-1)*(r-2*a)
    C['separating rows'] += 1


for i in range(160):
    r = rng.randrange(8,18)
    m = rng.randrange(4*r,7*r)
    P = list(range(m+1))
    H = nx.path_graph(P)
    for _ in range(5):
        v = rng.randrange(m)
        gap = rng.randint(1, min(m-v,r+1))
        n = len(H)
        nx.add_path(H,[v]+list(range(n,n+gap-1))+[v+gap])
    if i%2:
        n = len(H)
        nx.add_path(H,[0]+list(range(n,n+r))+[m])
    check_axis(H,P,r,2)
for r in range(50,1000):
    q = r//12
    for u in range(r+1):
        if min(u,r-u)+q < r/3:
            C['one local walk'] += 1
        else:
            assert max(u,r-u)+q < r
            C['both final splices'] += 1
for k in sorted(C):
    print(k,C[k])
