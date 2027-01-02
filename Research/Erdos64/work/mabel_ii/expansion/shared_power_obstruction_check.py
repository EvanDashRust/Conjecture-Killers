"""Run python -B shared_power_obstruction_check.py with NetworkX."""
from itertools import combinations
import networkx as nx


def graph_data(r):
    k = 3**r
    perm = [(4*i+1)%k for i in range(k)]
    x = 0
    seen = set()
    for _ in range(k):
        assert x not in seen
        seen.add(x)
        x = perm[x]
    assert x == 0
    h = [i*(2*k+1)+k for i in range(k)]
    m = k*(2*k+1)
    chords = [(j,h[perm[j//(2*k+1)]]) for j in range(m)]
    assert len(set(frozenset(e) for e in chords)) == m
    for j in range(k):
        a = j//4
        assert perm[a] == 4*a+1
        assert abs(perm[a]-j)<=2
    return k,m,h,perm,chords


def physical():
    for L in (2,4):
        k,m,h,perm,chords = graph_data(1)
        G = nx.Graph()
        for i,(u,v) in enumerate(chords + [(j,(j+1)%m) for j in range(m)]):
            l = 3 if i<m else 3*L
            nx.add_path(G, [u] + [(i,j) for j in range(1,l)] + [v])
        assert nx.is_biconnected(G)
        assert all(len(c)%3==0 for c in nx.cycle_basis(G))
        # Enumerate on the marks since each internal vertex has degree two.
        H = nx.Graph()
        for a,b in chords:
            H.add_edge(a,b,cost=3)
        for j in range(m):
            H.add_edge(j,(j+1)%m,cost=3*L)
        assert H.number_of_edges()==2*m
        costs = sorted({sum(H[a][b]["cost"] for a,b in zip(p,p[1:]))
                        for p in nx.all_simple_paths(H,0,m-1)})
        assert costs[-1] == 3*L*(m-1)
        assert costs[-1]-costs[-2] >= 3*(L-1)*k
        print("Physical",k,L,"diameter",nx.diameter(G),
              "distinct prices",len(costs),"two largest",costs[-2:])


def degrees():
    k,m,h,perm,chords = graph_data(1)
    states = 0
    # Exclude even a feasible terminal-degree pattern with few missing gaps.
    for s in range(1,k):
        for missed in combinations(range(m-1),s):
            for c in range(1,s+1):
                for used in combinations(chords,c):
                    degree = [1]+[2]*(m-2)+[1]
                    for j in missed:
                        degree[j] -= 1
                        degree[j+1] -= 1
                    for a,b in used:
                        degree[a] += 1
                        degree[b] += 1
                    assert degree[0]!=1 or degree[-1]!=1 or any(
                        v not in (0,2) for v in degree[1:-1])
                    states += 1
    print("Rejected short degree patterns",states)


def turns():
    tests = 0
    for r in (1,3,5):
        k,m,h,perm,chords = graph_data(r)
        for i,center in enumerate(h):
            for d in range(1,k):
                for t in (center-d,center+d):
                    assert 0<t<m-1
                    assert t//(2*k+1)==i
                    assert chords[t]==(t,h[perm[i]])
                    tests += 1
    print("Block turns",tests)


if __name__=="__main__":
    physical()
    degrees()
    turns()
