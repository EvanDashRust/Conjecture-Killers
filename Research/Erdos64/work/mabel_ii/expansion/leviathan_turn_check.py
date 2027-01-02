"""Incidence fans and the two-contact fallback, using actual simple paths."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random
import networkx as nx


rng=Random(6487201)
C=Counter()


def fan_test(G,U,Y):
    feet={y:set(G[y])&U for y in Y}
    if min(map(len,feet.values()))==0:
        return
    actual={i:y for y in Y for i in feet[y]}
    if len(actual)!=sum(map(len,feet.values())):
        return
    U0=G.subgraph(U)
    def routes(u,y):
        L=list(nx.all_simple_paths(G.subgraph(U|{y}),u,y))
        return sorted(L,key=len)
    for v,x in actual.items():
        if G.degree(v)<3:
            continue
        R={y:routes(v,y) for y in sorted(Y-{x})}
        found=False
        for y,z in combinations(sorted(R),2):
            for P in R[y]:
                Q=next((q for q in R[z] if not set(P[1:])&set(q[1:])),None)
                if Q:
                    joined=P[::-1]+Q[1:]
                    assert nx.is_simple_path(G,joined)
                    assert len(P)+len(Q)-(len(joined)-1)==2
                    C["three-label price identities"]+=1
                    found=True
                    break
            if found:
                break
        if found:
            continue
        if len(Y)>2:
            w=next(a for a in U-{v}
                   if all(a in p for ps in R.values() for p in ps))
            D=set(nx.node_connected_component(G.subgraph(U-{w}),v))
        else:
            w=next(iter(Y-{x}))
            D=U
        assert set(nx.node_boundary(G,D))=={x,w}
        K=G.subgraph(D|{x,w}).copy()
        if K.has_edge(x,w):
            K.remove_edge(x,w)
        K.add_edge(x,w)
        assert nx.is_biconnected(K)
        K.remove_edge(x,w)
        assert any(len(B)>=3 for B in nx.biconnected_components(K))
        C["nonbridge fallbacks"]+=1
        C["ordinary separators"]+=int(w in U)


def random_hosts():
    for _ in range(340):
        n=rng.randrange(5,10)
        k=rng.randrange(2,min(6,n))
        U=set(range(n))
        Y=set(range(n,n+k))
        G=nx.Graph()
        G.add_edges_from((i,rng.randrange(i)) for i in range(1,n))
        G.add_edges_from((i,j) for i,j in combinations(range(n),2) if rng.randrange(10)==0)
        # A connected artificial exterior is used solely to assure 2-connectivity.
        G.add_edges_from(combinations(sorted(Y),2))
        leaves=[v for v in U if G.degree(v)==1]
        for i,x in enumerate(leaves):
            G.add_edge(x,n+i%k)
        spare=[v for v in U if v not in leaves]
        for i,w in enumerate(spare):
            G.add_edge(w,n+(i+len(leaves))%k)
        if not nx.is_biconnected(G):
            continue
        fan_test(G,U,Y)
        # Every ordinary edge occurs on a crossing of every partition of labels.
        for mask in range(1,2**(k-1)):
            A={n+i for i in range(k) if (mask>>i)&1}
            got=set()
            needed={tuple(sorted(e)) for e in G.subgraph(U).edges()}
            for x in sorted(A):
                for y in sorted(Y-A):
                    F=G.subgraph(U|{x,y})
                    for P in nx.all_simple_paths(F,x,y):
                        if len(P)<=2:
                            continue
                        got.update(tuple(sorted(e)) for e in zip(P[1:-1],P[2:-1]))
                        if got==needed:
                            break
                    if got==needed:
                        break
                if got==needed:
                    break
            assert got==needed
            C["simultaneous cut tests"]+=1
            C["covered actual edges"]+=len(needed)


def genuine_fixtures():
    # No assumption that these fixtures are globally minimal.
    for k in range(3,11):
        G=nx.star_graph(k)
        G.add_edges_from((x,k+1) for x in (1,2))
        for j in range(3,k+1):
            G.add_edge(j,k+j-1)
        U=set(range(k+1))
        Y=set(G)-U
        G.add_edges_from(combinations(sorted(Y),2))
        fan_test(G,U,Y)
    for k in range(3,17):
        # Each triangle between one leaf-label, its two feet, and the center
        # is a branch attached to the center by both feet.
        G=nx.Graph()
        U={0}
        Y=set()
        for j in range(k):
            a,b,x=3*j+1,3*j+2,3*j+3
            U.update((a,b))
            Y.add(x)
            G.add_edges_from([(0,a),(0,b),(a,b),(a,x),(b,x)])
        G.add_edges_from(combinations(sorted(Y),2))
        fan_test(G,U,Y)


if __name__=="__main__":
    random_hosts()
    genuine_fixtures()
    assert all(C[k] for k in ("nonbridge fallbacks","three-label price identities","ordinary separators"))
    for k,n in sorted(C.items()):
        print(k,n)
    print("PASS. Geometry only. No cycle-exclusion or comparison claim for the fixtures.")
