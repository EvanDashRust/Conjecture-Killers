"""Finite cuts and edge-disjoint routing controls for rung_cut_profile."""
from itertools import combinations
from random import Random
from collections import Counter
import networkx as nx


def all_pairings(n):
    if not n:
        yield ()
        return
    x=n[0]
    for j in range(1,len(n)):
        for m in all_pairings(n[1:j]+n[j+1:]):
            yield ((x,n[j]),)+m


def pair_graph(n,rng):
    # Physical prism with selected active gaps. Exactly one closure on P.
    V=list(range(n))
    A=rng.sample(V,n)
    B=rng.sample(V,n)
    X=nx.Graph()
    for k,L in enumerate((A,B)):
        X.add_edges_from(((k,i),(k,j)) for i,j in zip(L,L[1:]))
    X.add_edge((0,A[0]),(0,A[-1]))
    X.add_edges_from(((0,i),(1,i)) for i in V)
    Z=nx.MultiGraph()
    for L in (A,B):Z.add_edges_from(zip(L,L[1:]))
    selected=set(rng.sample(V,rng.randrange(2,n+1,2)))
    pack=nx.Graph()
    pack.add_edges_from(((0,i),(1,i)) for i in selected)
    for k,L in enumerate((A,B)):
        idx=[j for j,v in enumerate(L) if v in selected]
        for i,j in zip(idx[::2],idx[1::2]):
            pack.add_edges_from(((k,L[r]),(k,L[r+1])) for r in range(i,j))
    assert all(d==2 for _,d in pack.degree())
    circles=list(nx.connected_components(pack))
    return X,Z,circles


def cut(X,U,V):
    s=object();t=object();G=nx.DiGraph()
    for x,y in X.edges():
        G.add_edge(x,y,capacity=1);G.add_edge(y,x,capacity=1)
    for x in U:G.add_edge(s,x,capacity=len(X)+1)
    for y in V:G.add_edge(y,t,capacity=len(X)+1)
    c,(A,B)=nx.minimum_cut(G,s,t)
    A.discard(s);B.discard(t)
    return c,A


def test(X,Z,circles,stats):
    k=len(circles)
    if k<2:return
    stats['families']+=1
    sizes=[sum((0,i) in U and (1,i) in U for i in Z)for U in circles]
    H=min(sizes)
    small=[i for i,r in enumerate(sizes)if r<3*H/2]
    total=0
    for i in small:
        U=circles[i]
        V=set.union(*(circles[j]for j in range(k)if j!=i))
        d,A=cut(X,U,V)
        total+=d
        B={i for i in Z if (0,i) in A and (1,i) in A}
        assert min(len(B),len(Z)-len(B))>=H
        assert nx.cut_size(Z,B)<=5*d
        stats['isolations']+=1
    best=0
    for mask in range(1,1<<len(small)):
        T={i for j,i in enumerate(small) if mask>>j&1}
        if len(T)==k:continue
        U=set.union(*(circles[i]for i in T))
        V=set.union(*(circles[i]for i in range(k)if i not in T))
        val,_=cut(X,U,V)
        best=max(best,val)
        stats['bipartitions']+=1
    assert total<=4*best
    stats['links certified']+=best


def main():
    rng=Random(33819)
    stats=Counter()
    for _ in range(600):
        X,Z,circles=pair_graph(rng.randrange(6,21),rng)
        test(X,Z,circles,stats)
    for s in sorted(stats):print(s,stats[s])
    print("The fractional dual proof, not the samples, supplies the general constant.")


if __name__=="__main__":main()
