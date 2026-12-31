"""Finite routing controls for three_contact_vertices and large_three_socket_descent.
Uses NetworkX to supply the graph atlas, no external graph data.
"""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

stats=Counter()
rng=Random(641221)


def conn(N,V):
    S=set(V)
    if not S:
        return False
    stack=[S.pop()]
    while stack:
        u=stack.pop()
        for v in N[u]&S:
            S.remove(v)
            stack.append(v)
    return not S


def tri(N):
    V=set(N)
    return len(N)>3 and all(len(N[i])>=3 for i in V) and all(
            conn(N,V-{a,b}) for a,b in combinations(V,2))


def walks(N,base,x,y,forbidden=()):
    stack=[(x,(x,))]
    while stack:
        u,T=stack.pop()
        for v in N[u]&base:
            if v in T or frozenset((u,v)) in forbidden:
                continue
            if v==y:
                yield T+(v,)
            else:
                stack.append((v,T+(v,)))


def test(N,U,contacts,sharp=False):
    for z in contacts:
        x,y=sorted(set(contacts)-{z})
        d=len(N[z]&U)
        if d>=len(U):
            continue
        potential={s for s in combinations(sorted(U),d+1)}
        old=len(potential)
        for P in walks(N,U|{x,y},x,y):
            if len(P)<3:
                continue
            potential={s for s in potential if len(set(P)&set(s))<2}
            if sharp and z==6:
                assert not (2 in P and 3 in P)
            if not potential and not sharp:
                break
        assert not potential,(N,U,x,y,z,d,potential)
        stats["marked subsets tested"]+=old
        stats[f"prescribed pairs with omitted multiplicity {d}"]+=1


def key(P):
    return tuple(frozenset((a,b)) for a,b in zip(P,P[1:]))


def linkage_test(N,U,B,e,g):
    V=set(N)
    K={frozenset((a,b)):rng.randrange(1,10) for a in V for b in N[a] if a<b}
    x,y=sorted(e)
    paths=[P for P in walks(N,V,x,y,[e]) if g in key(P)]
    assert paths
    score=lambda P:sum(K[f] for f in key(P))
    weight=lambda P:sum(K[f] for f in key(P) if set(f)<=U)
    P=max(paths,key=lambda T:(weight(T),score(T)))
    stats["lexicographic maximizers"]+=1
    if max(map(score,paths))>score(P):
        stats["strictly smaller than maximum total score"]+=1
    for i,j in combinations(range(len(P)),2):
        T=P[i:j+1]
        if g in key(T):
            continue
        if set(T)<=U:
            side=U
        elif set(T)<=(V-U-B):
            side=V-U-B
        else:
            continue
        allowed=side-(set(P)-set(T))
        for W in walks(N,allowed,T[0],T[-1],[e,g]):
            assert score(W)<=score(T)
            stats["confined substitutions"]+=1


def atlas():
    for F in nx.graph_atlas_g():
        N={v:set(F[v]) for v in F}
        if not tri(N):
            continue
        stats["3-connected atlas graphs"]+=1
        V=set(N)
        for i in range(2,len(V)-2):
            for data in combinations(sorted(N),i):
                U=set(data)
                if not conn(N,U):
                    continue
                B=set().union(*(N[a] for a in U))-U
                if len(B)!=3:
                    continue
                test(N,U,B)
                stats["atlas open regions"]+=1
                if sum(len(N[a]&U) for a in B)>4:
                    continue
                candidates=[frozenset({a,b}) for a,b in combinations(sorted(V-U),2) if a in N[b]]
                marks=[frozenset({a,b}) for a,b in combinations(sorted(U),2) if a in N[b]]
                if candidates and marks:
                    linkage_test(N,U,B,rng.choice(candidates),rng.choice(marks))


def examples():
    # Contact sites 4,5,6. 2 and 3 cannot both be used via 4 and 5.
    edges=[(0,1),(0,2),(0,3),(1,2),(1,3),(0,4),(1,5),(2,6),(3,6),
           (4,5),(5,6),(4,6)]
    F=nx.Graph(edges)
    N={v:set(F[v]) for v in F}
    assert tri(N)
    test(N,{0,1,2,3},{4,5,6},True)
    stats["sharp examples"]+=1
    for k in range(5,16):
        F=nx.wheel_graph(k)
        x,y,z=k,k+1,k+2
        F.add_edges_from([(x,y),(x,z),(y,z),(0,x),(1,y),(3,z)])
        N={v:set(F[v]) for v in F}
        assert tri(N)
        test(N,set(range(k)),{x,y,z})
        stats["high-entry wheel tests"]+=1
    for k in range(5,16):
        h,p=k,k+1
        x,y,z=k+2,k+3,k+4
        F=nx.path_graph(k)
        F.add_edges_from([(i,h) for i in range(k)])
        F.add_edges_from([(h,p),(x,p),(z,p),(x,k-1),(y,0),(x,y),(x,z),(y,z)])
        N={v:set(F[v]) for v in F}
        assert tri(N)
        test(N,set(range(k+2)),{x,y,z})
        stats["high-cut examples"]+=1


if __name__=="__main__":
    atlas()
    examples()
    print("All finite geometry checks passed. No assertions about physical realizability.")
    for k,v in sorted(stats.items()):
        print(k,v)
