"""Physical and signed controls for three_bank_width.md.
No graph package is required. Use Python 3.10 or later with assertions on.
"""
from collections import Counter
from itertools import combinations,product
from fractions import Fraction
from check_three_bank_margin import simple, paths, prices, short_graphs, cycles


def connected(g,missing=-1):
    remaining=set(range(len(g)))-{missing}
    todo=[min(remaining)]
    for v in todo:
        todo.extend((remaining&g[v])-set(todo))
    return len(todo)==len(remaining)


def signed_controls(n,edges):
    # A small graph with every turn marked by choosing one preferred edge
    # at each vertex. For each possible deletion set, cache the graph
    # and ALL the paths for every two-cut and each restoration.
    full=simple(n,edges)
    assert all(len(a)==3 for a in full)
    masks=[{v for v in range(n) if bits>>v&1} for bits in range(1,(1<<n)-1)]
    boundaries=[[i for i,(u,v) in enumerate(edges) if (u in s)!=(v in s)] for s in masks]
    assert min(map(len,boundaries))>=2
    cache={}
    def prepare(removed):
        if removed in cache:return cache[removed]
        cuts=[[i for i in cut if i not in removed] for cut in boundaries]
        if min(map(len,cuts))<2:
            cache[removed]=None
            return None
        g=simple(n,[e for i,e in enumerate(edges) if i not in removed])
        def mark(P,x,y):
            Q=(x,)+tuple(P)+(y,)
            order=[]
            for a,b,c in zip(Q,Q[1:],Q[2:]):
                other=full[b]-{a,c}
                assert len(other)==1
                order.append((b,min(other)))
            return order
        shore=[]
        for S,cut in zip(masks,cuts):
            if len(cut)!=2:continue
            (x,a),(y,b)=[e if e[0] in S else e[::-1] for e in (edges[i] for i in cut)]
            shore.append([mark(P,a,b) for P in paths(g,x,y) if set(P)<=S])
        restored=[]
        for i in sorted(removed):
            x,y=edges[i]
            restored.append([mark(P,y,x) for P in paths(g,x,y)])
        cache[removed]=(shore,restored)
        return cache[removed]

    count=Counter()
    for preferred in product(*(sorted(s) for s in full)):
        M=frozenset()
        used=set()
        for i,(x,y) in enumerate(edges):
            if x in used or y in used or preferred[x]==y or preferred[y]==x:continue
            if prepare(M|{i}) is not None:
                M=M|{i};used|={x,y}
        shore,restored=prepare(M)
        def score(p):
            return sum(-1 if preferred[v]==b else 1 for v,b in p)
        assert all(any(score(p)>=1 for p in options) for options in shore)
        assert all(any(score(p)>=0 for p in options) for options in restored)
        count['assignments']+=1
        count['two-cut sides']+=len(shore)
        count['restorations']+=len(restored)
        count['removed',len(M)]+=1
    print('order',n,'minimum edge cut',min(map(len,boundaries)),'assignments',count['assignments'],'two-cut sides',count['two-cut sides'],
          'restorations',count['restorations'],'deletion counts',
          [count['removed',j] for j in range(n//2+1)])


def physical():
    # Use two odd rings of nine critical seven-site pieces. At each
    # site the preferred incidence is the edge between the rings.
    k=next(h for h in short_graphs() if len(h)==7 and
           sorted(min(prices(h,a,b)) for a,b in combinations([v for v in range(7) if len(h[v])==2],2))
           ==[2,2,3])
    ports=[v for v in range(7) if len(k[v])==2]
    x,y=next((u,v) for u,v in combinations(ports,2) if min(prices(k,u,v))==3)
    z,=set(ports)-{x,y}
    assert prices(k,x,y)==set(range(3,7))
    for p in (x,y):assert prices(k,z,p)==set(range(2,7))
    G={}
    for r,i in product(range(2),range(9)):
        for v in range(7):G[r,i,v]={(r,i,w) for w in k[v]}
    def link(a,b):
        assert b not in G[a] and a not in G[b]
        G[a].add(b);G[b].add(a)
    for r,i in product(range(2),range(9)):
        link((r,i,y),(r,(i+1)%9,x))
    for i in range(9):link((0,i,z),(1,i,z))
    assert len(G)==126 and all(len(N)==3 for N in G.values())
    A={0}
    for _ in range(9):A={p+q+1 for p,q in product(A,prices(k,x,y))}
    assert A==set(range(36,64)) and all(x&(x-1) for x in A)
    cycle=[]
    for r,i,s,t in [(0,0,z,y),(0,1,x,z),(1,1,z,x),(1,0,y,z)]:
        path=next(p for p in paths(k,s,t) if len(p)==4)
        cycle.extend((r,i,v) for v in path)
    assert len(set(cycle))==len(cycle)==16
    assert all(v in G[u] for u,v in zip(cycle,cycle[1:]+cycle[:1]))
    print('prism, bad horizontal prices 36..63, different simple physical cycle 16')


def comparisons():
    # The two direct substitutions use the critical type only as a donor.
    tri,B,A,X=short_graphs()
    six=simple(6,[(i,(i+1)%6) for i in range(6)]+[(0,2)])
    assert not cycles(six)&{4,8}
    for i,j in combinations((1,3,5),2):
        assert prices(six,i,j)<=set(range(2,7))
    assert [i for i,N in enumerate(six) if len(N)==2]==[1,3,4,5]
    ports=[v for v in range(7) if len(A[v])==2]
    x,y=next((i,j) for i,j in combinations(ports,2) if min(prices(A,i,j))==3)
    z,=set(ports)-{x,y}
    G=[set(s) for s in A]+[{v+7 for v in s} for s in A]
    G[z].add(7+z);G[7+z].add(z)
    assert not cycles(G)&{4,8}
    new=(x,y,7+x)
    assert [v for v,nb in enumerate(G) if len(nb)==2 and v not in new]==[7+y]
    old=[v for v,a in enumerate(X) if len(a)==2]
    u,v=next((i,j) for i,j in combinations(old,2) if min(prices(X,i,j))==5)
    w,=set(old)-{u,v}
    for (i,j),(a,b) in zip(combinations(new,2),combinations((u,w,v),2)):
        assert prices(G,i,j)<=prices(X,a,b)
    print('same-price smaller caps for order 7 with equal distances and for order 15')


if __name__=='__main__':
    assert __debug__
    for n,E in [(4,list(combinations(range(4),2))),
                (6,list(product(range(3),range(3,6)))),
                (8,[(x,x^b) for x in range(8) for b in (1,2,4) if x<x^b])]:
        signed_controls(n,E)
    diamond=[(0,2),(0,3),(1,2),(1,3),(2,3)]
    signed_controls(8,diamond+[(u+4,v+4) for u,v in diamond]+[(0,4),(1,5)])
    physical()
    comparisons()
    print('PASS. Finite controls only.')
