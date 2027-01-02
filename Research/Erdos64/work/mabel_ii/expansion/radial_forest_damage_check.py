"""Exact two-forest minimization and the inter-tree separation controls."""
from collections import Counter
from itertools import combinations
import random
import networkx as nx

rng=random.Random(333819)
C=Counter()


def key(a,b):return (min(a,b),max(a,b))


def optimum(n,edges,pairs,free=frozenset()):
    edges=list(edges-free)
    for k in range(len(edges)+1):
        for ss in combinations(edges,k):
            p=list(range(n))
            def find(i):
                while i!=p[i]:
                    p[i]=p[p[i]]
                    i=p[i]
                return i
            for a,b in [*free,*ss]:
                p[find(a)]=find(b)
            C["subsets checked for exact optima"]+=1
            if all(find(a)==find(b) for a,b in pairs):
                return set(ss)
    raise ValueError("unconnected requests")


def arcs(G,B):
    used=set()
    for x in B:
        for y in G[x]:
            if key(x,y) in used:continue
            used.add(key(x,y))
            path=[x,y]
            while path[-1] not in B:
                a,b=path[-2:]
                assert G.degree[b]==2
                c=next(t for t in G[b] if t!=a)
                used.add(key(b,c));path.append(c)
            yield path
    assert len(used)==G.number_of_edges()


def verify(G,H,Q,F,pairs,Y):
    bodies=G|F
    g=nx.Graph(list(G))
    f=nx.Graph(list(F))
    h=nx.Graph(list(H))
    q=nx.Graph(list(Q))
    g0edges={e for e in G if not set(e)&Y}
    work=nx.Graph(list(g0edges|F))
    cycles=nx.Graph(list(bodies))
    assert nx.is_forest(g) and nx.is_forest(work)
    T={u for p in pairs for u in p}
    cuts={key(*e) for e in nx.bridges(cycles)}
    assert not F&cuts
    C["paid edges on cycles"]+=len(F)
    for A,M,D in [
        (g,q,T|Y|set(f)),
        (f,h,set(g)),
    ]:
        B=(D&set(A))|{v for v in A if A.degree[v]!=2}
        for path in arcs(A,B):
            assert nx.shortest_path_length(M,path[0],path[-1])==len(path)-1
            E={key(*p) for p in zip(path,path[1:])}
            assert not (E&cuts) or E<=cuts
            C["whole segment checks"]+=1
    # Check the binary averaging exactly on this small union graph.
    basis=nx.cycle_basis(cycles)
    rows=[]
    for cycle in basis:
        rows.append({key(*e) for e in zip(cycle,cycle[1:]+cycle[:1])})
    counts=Counter()
    for bits in range(1<<len(rows)):
        cur=set()
        for i,row in enumerate(rows):
            if bits>>i&1:cur^=row
        counts.update(cur)
    assert all(2*counts[e]==(1<<len(rows)) for e in bodies-cuts)
    C["simultaneous old and repaired forests"]+=1


def tests():
    n=9
    for _ in range(360):
        Q=set(rng.sample(list(combinations(range(n),2)),rng.randint(9,13)))
        Y=set(rng.sample(range(n),rng.randint(1,3)))
        H={e for e in Q if not set(e)&Y}
        options=[p for comp in nx.connected_components(nx.Graph(list(H))) for p in combinations(sorted(comp),2)]
        if len(options)<2:continue
        pairs=rng.sample(options,rng.randint(2,min(len(options),4)))
        G=optimum(n,Q,pairs)
        g0={e for e in G if not set(e)&Y}
        F=optimum(n,H,pairs,g0)
        verify(G,H,Q,F,pairs,Y)
        if F:C["positive repairs"]+=1
        if nx.number_connected_components(nx.Graph(list(H)))>1:C["disconnected survivors"]+=1


def arrows():
    # A short cycle between trees makes a complete segment deletable.
    for g in range(3,21):
        T=nx.Graph()
        b=3*g
        for j in range(g):
            nx.add_path(T,[(j,t) for t in range(4*b+1)])
        G=T.copy()
        for j in range(g):
            G.add_edge((j,3*b),((j+1)%g,b))
        for source in range(g):
            H=G.copy()
            for p in range(b,2*b):
                H.remove_edge((source,p),(source,p+1))
            assert all(nx.has_path(H,(j,0),(j,4*b)) for j in range(g))
            assert H.number_of_edges()<T.number_of_edges()
            C["profitable inter-tree exchanges"]+=1


if __name__=="__main__":
    tests()
    arrows()
    for k in sorted(C):print(k,C[k])
    print("All checks passed")
