"""Boundary splitting, block inheritance and an explicit C4,C8 control."""
from fractions import Fraction
from itertools import combinations
from math import isqrt
from collections import Counter
import networkx as nx


def splits():
    # gamma=1/4, lambda=8. Check all relaxed splits with
    # 32*y*u < a*floor(phi(u)). No floating point operations.
    stats=Counter()
    for u in list(range(16,350))+[511,2049,4096,8192,16384,32768,65536]:
        floor=[isqrt(isqrt(x**3))//8 for x in range(u+1)]
        b=floor[u]
        if b<1:continue
        assert b**4*8**4<=u**3<(b+1)**4*8**4
        half=(u+b)//2
        stats['orders']+=1
        for y in range(1+(half*b-1)//(32*u)):
            for u1 in range(half+1):
                # y paid once to each side. Lower the other interior
                # size and permit all B labels outside the separator.
                u2=max(0,u-u1-y)
                if u2==u:continue # all-label A with no U neighbor
                b1min=max(0,(floor[u1]+1 if u1 else 0)-y)
                b2min=max(0,(floor[u2]+1 if u2 else 0)-y)
                b1max=min(b-b2min,half-u1)
                stats['tested']+=1
                if b1min<=b1max:
                    assert 32*y*u >= (u1+b1max)*b
                    stats['viable']+=1
    print("Exterior split",dict(sorted(stats.items())))


def expansion(G):
    best=None
    V=sorted(G)
    for j in range(1,len(G)//2+1):
        for A in combinations(V,j):
            d=len(set().union(*(G[x] for x in A))-set(A))
            if best is None or d*best.denominator<best.numerator*j:
                best=Fraction(d,j)
    return best


def blocks():
    stats=Counter()
    for G in nx.graph_atlas_g():
        if len(G)<2 or not nx.is_connected(G):continue
        stats['graphs']+=1
        a=expansion(G)
        joints=set(nx.articulation_points(G))
        pieces=sorted(nx.biconnected_components(G),key=lambda P:tuple(sorted(P)))
        marks={v for v in G if G.degree(v)<=2}
        for V in pieces:
            private=sorted(V-joints)
            if len(V&joints)<=1:
                marks.update(private[:2-len(V&joints)])
        excess=0
        for V in pieces:
            K=G.subgraph(V).copy()
            b=expansion(K)
            assert b*(1+a)>=a
            z=len(V&(marks|joints))
            assert z>=2
            excess+=z-2
            stats['blocks']+=1
            if len(V)>2:stats['nonbridge']+=1
        assert excess<=len(marks)
    print("Block inheritance",dict(sorted(stats.items())))


def triples():
    # GF(2)^d minus zero. Each pair determines its unique triple.
    stats=Counter()
    for d in range(4,12):
        b=2**d-1
        u=b*(b-1)//2
        for t in range(1,b):
            # At most j*(j-1)/2 vertices in full triangles on j labels,
            # and at most two for each boundary vertex outside the labels.
            s=max(t*(t-1)//2,2*t)
            assert b**4*s**3 < t**4*u**3
            stats['boundary sizes']+=1
        if u**3>=8**4*b**4:stats['lambda at least 8']+=1
        if d>5:continue
        G=nx.Graph()
        V=range(1,b+1)
        supports={}
        for i,j in combinations(V,2):
            k=i^j
            if k<=j:continue
            T=(i,j,k)
            nx.add_cycle(G,[(T,x) for x in T])
            G.add_edges_from((x,(T,x)) for x in T)
            for p in combinations(T,2):
                assert p not in supports
                supports[p]=T
        assert len(G)==u+b and len(supports)==u
        assert all(G.degree(x)==(b-1)//2 for x in V)
        assert nx.is_biconnected(G)
        assert all(min(G.degree(x),G.degree(y))==3 for x,y in G.edges())
        # Codes of the four labels select four distinct triples.
        L=[1,2,4,8]
        C=[]
        for i,j in zip(L,L[1:]+L[:1]):
            T=supports[tuple(sorted((i,j)))]
            C.extend([i,(T,i),(T,i^j),(T,j)])
        assert len(C)==16 and nx.is_simple_path(G,C) and G.has_edge(C[-1],C[0])
        assert all(len(c)==3 for c in nx.simple_cycles(G,length_bound=8))
        stats['graphs']+=1
        stats['disjoint triangles']+=u//3
    print("Disconnected sides",dict(sorted(stats.items())))


def budgets():
    stats=Counter()
    for old in range(1,76):
        for left in range(2*old+1):
            for new in range(left+1):
                # Old potential old + left. Pay all the new labels.
                next_q=Fraction(old,2)+left-new
                assert 6*(new+next_q)<=5*(old+left)
                stats['contractions']+=1
    print("Round budget",dict(sorted(stats.items())))


if __name__=='__main__':
    splits()
    blocks()
    triples()
    budgets()
