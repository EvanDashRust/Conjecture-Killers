"""Finite controls for square_ears.md and parallel_ears.md.
No assertion of minimum degree or dyadic exclusion is made in these fixtures.
"""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random
import networkx as nx

S=Counter()
rng=Random(202701018)


def norm(a,b):
    return tuple(sorted((a,b)))


def count(P,marked,closed=False):
    return sum(norm(a,b) in marked for a,b in zip(P,P[1:]+P[:int(closed)]))


def rail_control(pi):
    n=len(pi)
    top=list(range(n))
    bot=list(range(n,2*n))
    X=nx.Graph()
    nx.add_path(X,top)
    nx.add_path(X,bot)
    rungs={norm(i+n,pi[i]) for i in range(n)}
    X.add_edges_from(rungs)
    anchor=max(count(P,rungs) for P in nx.all_simple_paths(X,0,n-1))
    # Close only the top path. The bottom ends are now bivalent.
    Y=X.copy()
    Y.add_edge(0,n-1)
    for v in [n,2*n-1]:
        a,b=Y[v]
        assert a!=b and not Y.has_edge(a,b)
        Y.remove_node(v)
        Y.add_edge(a,b)
    for a,b in combinations(Y,2):
        remain=set(Y)-{a,b}
        seen=set()
        q=[next(iter(remain))]
        while q:
            v=q.pop()
            if v in seen:continue
            seen.add(v)
            q.extend((set(Y[v])&remain)-seen)
        assert seen==remain
        S["two-loss tests"]+=1
    # Work back on the actual graph before suppressions.
    Z=X.copy()
    Z.add_edge(0,n-1)
    mx=0
    for C in nx.simple_cycles(Z):
        val=count(C,rungs,True)
        mx=max(mx,val)
        if not val:continue
        if norm(0,n-1) in {norm(u,v) for u,v in zip(C,C[1:]+C[:1])}:
            h=C.index(0)
            W=C[h:]+C[:h]
            if W[1]==n-1:W=[0]+W[:0:-1]
            assert W[-1]==n-1
        else:
            lo=min(C)
            hi=max(v for v in C if v<n)
            assert lo<hi
            h=C.index(lo)
            L=C[h:]+C[:h]
            i=L.index(hi)
            paths=[L[:i+1],[lo]+L[:i-1:-1]]
            W=top[:lo]+max(paths,key=lambda p:count(p,rungs))+top[hi+1:]
        assert W[0]==0 and W[-1]==n-1 and nx.is_simple_path(X,W)
        assert val<=2*count(W,rungs)<=2*anchor
        S["opened circuits"]+=1
    assert anchor<=n and mx>=anchor
    S["permutations"]+=1
    S["least anchored uses at "+str(n)]=min(S.get("least anchored uses at "+str(n),n),anchor)
    if tuple(pi)==tuple(range(n)):
        # A true cycle of the unclosed ladder cannot use more than two rungs.
        assert max(count(C,rungs,True) for C in nx.simple_cycles(X))==2
        S["ladder controls"]+=1


def path_edges(G,V):
    nx.add_path(G,V)
    return V


def selected_lift(reps,doubled):
    # Four bins on each of two disjoint actual cycles, with separate connector
    # sites. Residual central incidences can coincide or be parallel.
    n=4
    G=nx.Graph()
    seq=0
    rails=[[],[]]
    extra=[]
    variables={}
    def node():
        nonlocal seq
        seq+=1
        return seq
    sites={}
    for g in range(2):
        for i in range(n):
            left=node()
            right=node()
            sites[g,i]=[node() for j in range(n)]
            pre=[node(),node(),left]
            post=[right,node(),node()]
            rails[g]+=pre+sites[g,i]+post
        path_edges(G,rails[g])
        extra.append(path_edges(G,[rails[g][-1],node(),rails[g][0]]))
    candidates=[]
    for i,j in product(range(n),repeat=2):
        a=sites[0,i][j]
        b=sites[1,j][i]
        for _ in range(reps):
            vs=[a,node(),b]
            vs2=[a]+[node() for t in range(2 if not doubled else 3)]+[b]
            path_edges(G,vs)
            path_edges(G,vs2)
            candidates.append((a,b,vs,vs2))
    rng.shuffle(candidates)
    used=set()
    pairs=[]
    for a,b,vs,vs2 in candidates:
        if {a,b}&used:continue
        used.update((a,b))
        pairs.append((a,b))
        variables[norm(a,b)]=[vs,vs2]
    assert len(pairs)==n*n and len(candidates)<=2*reps*len(pairs)
    # Any selected submatching may be used, after deleting spares.
    rng.shuffle(pairs)
    pairs=pairs[:7]
    X=nx.Graph()
    for v in rails:path_edges(X,v)
    X.add_edges_from(pairs)
    P=max(nx.all_simple_paths(X,rails[0][0],rails[0][-1]),key=lambda p:count(p,variables))
    k=count(P,variables)
    assert k>=2
    vals=set()
    for word in product([0,1],repeat=k):
        real=[P[0]]
        offset=0
        for a,b in zip(P,P[1:]):
            if norm(a,b) in variables:
                v=variables[norm(a,b)][word[offset]]
                if v[0]!=a:v=v[::-1]
                offset+=1
                real+=v[1:]
            else:
                real+=[b]
        real+=extra[0][1:]
        assert real[0]==real[-1]
        assert nx.is_simple_path(G,real[:-1]) and G.has_edge(real[-2],real[-1])
        vals.add(len(real)-1)
        S["actual adjustable cycles"]+=1
    assert sorted(vals)==list(range(min(vals),max(vals)+1,1+int(doubled)))
    assert len(vals)==k+1
    S["paired circuits"]+=1


def incidence_check():
    # Disjoint left and right requests can have the same B-neighbors.
    for _ in range(400):
        m=rng.randint(2,10)
        b=10*m
        A=range(2*m)
        B=range(2*m,2*m+b)
        G=nx.Graph()
        for x in A:G.add_node(x)
        for y in B:G.add_node(y)
        for x in A:
            for y in B:
                if rng.random()<.32:G.add_edge(x,y,weight=rng.randint(1,3))
        if min(G.degree(x,weight="weight") for x in A)<=max(G.degree(y,weight="weight") for y in B):
            continue
        M=nx.bipartite.maximum_matching(G,top_nodes=A)
        assert all(x in M for x in A) and len({M[x] for x in A})==2*m
        S["weighted Hall systems"]+=1
        S["shared target neighbors"]+=sum(len(set(G[2*i])&set(G[2*i+1])) for i in range(m))
        cap=max(G.degree(x,weight="weight") for x in A)
        deg=min(G.degree(y,weight="weight") for y in B)
        for j in range(6):
            X=set(rng.sample(list(B),rng.randint(1,b)))
            N=set().union(*(G[x] for x in X))-X
            assert len(N)*cap>=deg*len(X)
            S["weighted subset tests"]+=1


def main():
    for n in (5,6):
        for pi in permutations(range(n)):rail_control(pi)
    for i in range(30):selected_lift(i%5+1,i%2)
    incidence_check()
    for k,x in sorted(S.items()):print(k,x)
    print("PASS")


if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    main()
