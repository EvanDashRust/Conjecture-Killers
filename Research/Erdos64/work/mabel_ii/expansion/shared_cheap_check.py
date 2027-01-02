"""Finite path controls for the centroid, disjoint trees, and diagonal costs."""
from collections import Counter,defaultdict
from itertools import combinations,product
from fractions import Fraction as F
from random import Random

import networkx as nx


rng=Random(20270108)
counts=Counter()


def actual_rank(groups, positions, left, right):
    rail=list(range(left,right+1))
    H=nx.path_graph(rail)
    used=set(positions)
    for T,L in groups:
        pick=sorted(used&L)
        if len(pick)<2:
            continue
        for v in pick[1:]:
            nx.add_path(H,nx.shortest_path(T,pick[0],v))
    by_turn=defaultdict(set)
    if left==right:
        return 0,{0}
    for P in nx.all_simple_paths(H,left,right):
        turns=sum(isinstance(x,int) and not isinstance(y,int) for x,y in zip(P,P[1:]))
        by_turn[turns].add(len(P)-1-right+left)
        counts["actual forest paths"]+=1
    assert by_turn[0]=={0}
    U=set()
    r=-1
    for s in range(2+sum(map(len,by_turn.values()))):
        for k in (2*s-1,2*s):
            U |= by_turn[k]
        if len(U)<s+1:
            break
        r=s
    return r,by_turn[0]|by_turn[1]|by_turn[2]


def forest_case(n):
    n0=rng.randint(1,min(4,n))
    labels=[rng.randrange(n0) for _ in range(n)]
    groups=[]
    owner={}
    for j in sorted(set(labels)):
        L={x for x,a in enumerate(labels) if a==j}
        C=rng.randint(2,6)
        T=nx.Graph()
        for x in range(1,C):
            T.add_edge((j,x),(j,rng.randrange(x)))
        for x in L:
            T.add_edge(x,(j,rng.randrange(C)))
            owner[x]=T
        groups.append((T,L))
    r,U=actual_rank(groups,range(n),0,n-1)
    assert n<=10**6*(r+1)*(r+len(groups))
    assert len(U)<=r+1
    for T,L in groups:
        assert len(L)<=56*r*r+2
        if len(L)<3:
            continue
        o=next(z for z in T if not isinstance(z,int) and all(
            len(L&set(C))<=len(L)//2 for C in nx.connected_components(T.subgraph(set(T)-{z}))))
        branch={w:j for j,C in enumerate(nx.connected_components(T.subgraph(set(T)-{o}))) for w in L&set(C)}
        d=nx.single_source_shortest_path_length(T,o)
        for i,j in combinations(sorted(L),2):
            if branch[i]==branch[j]:
                continue
            assert d[i]+d[j]+i-j in U
            counts["centroid signed changes"]+=1
    pivots=[(x,y) for T,L in groups for x,y in combinations(sorted(L),2)
                            if n<=5*(y-x+1)<=4*n]
    if pivots:
        b,c=rng.choice(pivots)
        A=nx.shortest_path_length(owner[b],b,c)-(c-b)
        part=set()
        for T,L in groups:
            if T==owner[b]:
                continue
            inside={x for x in L if b<x<c}
            outside=L-inside
            if not outside:
                part |= inside
            for x,y in product(inside,outside):
                B=nx.shortest_path_length(T,x,y)-abs(x-y)
                delta=(c-x) if y>c else (x-b)
                assert A+B+2*delta in U
                counts["physical reversals against fixed pivot"]+=1
        flank=(0,b-1) if b>n-c-1 else (c+1,n-1)
        left=part
        right=set(range(flank[0],flank[1]+1))
    else:
        left=set(range(2*n//5))
        right={x for x in range(n-2*n//5,n) if labels[x] not in {labels[y] for y in left}}
        assert len(right)>=n/5-2
    if not left or not right:
        return
    assert {labels[x] for x in left}.isdisjoint({labels[x] for x in right})
    assert max(left)<min(right) or max(right)<min(left)
    t1,_=actual_rank(groups,left,min(left),max(left))
    t2,_=actual_rank(groups,right,min(right),max(right))
    assert t1+t2<=r
    counts["simultaneous owner partitions"]+=1


def diagonal(m,p):
    X=[("X",j) for j in range(m+3)]
    Z=[("Z",j) for j in range(m+3)]
    H=nx.Graph()
    nx.add_path(H,X)
    nx.add_path(H,Z)
    wires=[]
    for i in range(1,m+1):
        j=m+1-i
        w=[X[i]]+[("e",i,t) for t in range(1,p)]+[Z[j]]
        nx.add_path(H,w)
        wires.append((i,j,w))
    for n in range(1,m+1,2):
        for tests in combinations(wires,n):
            Q=[X[0]]
            site=0
            for k,(i,j,w) in enumerate(tests):
                if not k%2:
                    Q+=X[site+1:i+1]+w[1:]
                    site=j
                else:
                    Q+=Z[j:site][::-1]+w[-2::-1]
                    site=i
            Q+=Z[:site][::-1]
            assert Q[-1]==Z[0] and nx.is_simple_path(H,Q)
            assert len(Q)-1==m+1+n*p
            counts["actual odd diagonal paths"]+=1


def single_span():
    n=70
    s=rng.randint(2,20)
    p=rng.choice([1,2,4,8,16])
    if s==p:
        return
    starts=sorted(rng.sample(range(n-s),rng.randint(5,25)))
    H=nx.path_graph(n)
    ropes={}
    for i in starts:
        ropes[i]=[i]+[("p",i,j) for j in range(1,p)]+[i+s]
        nx.add_path(H,ropes[i])
    bins=[]
    while starts:
        a=starts[0]
        group=[x for x in starts if x<=a+s]
        starts=starts[len(group):]
        inc={0,p-s}
        for x in group[1:]:
            Q=list(range(a))+ropes[a]+list(range(x,a+s))[::-1]+ropes[x][1:]+list(range(x+s+1,n))
            assert nx.is_simple_path(H,Q)
            assert len(Q)-n==2*p-2*(x-a)
            inc.add(len(Q)-n)
            counts["two-record equal-span switches"]+=1
        assert 3*(len(inc)-1)>=len(group)
        if len(bins)>=2:
            assert bins[-2]+2*s<a
        bins.append(a)


def powers():
    for z in range(1,101):
        t=F(z,301)
        for q in [F(2), F(11,5), F(7,3)]:
            h=max(5,int((q-1+t)/(1-3*t))+2)
            assert (1-t)+(h-1)*(1-3*t)>q
            assert (2-t)/(q+2-t)>1/(q+1)
            assert (2-t)/(q+2-t)>5/(3*q+5)
            assert 10**6*(h+1)**2>40*(h+1)+1+4*h+1
            counts["exact depth and exponent checks"]+=1
    for j in range(200,801):
        a=F(j,1000)-F(1,1000)
        b=F(1000-j,2000)
        c=F(21,20)**2
        assert 4*a*b>(c-a-b)**2
        counts["balanced split coefficients"]+=1


for n in range(4,11):
    for _ in range(100):
        forest_case(n)
for n in range(1,11):
    for p in (1,2,4,8):
        diagonal(n,p)
for _ in range(450):
    single_span()
powers()
for d in range(1,4):
    A=[sum(v*10**i for i,v in enumerate(V)) for V in product((0,1,3), repeat=d)]
    pairs={a-b:(a,b) for a,b in product(A,A)}
    assert len(pairs)==7**d
    assert len({a+b for a,b in product(A,A)})==6**d
    gains=set()
    for x,y in combinations(sorted(pairs),2):
        a,b=pairs[x]
        c,e=pairs[y]
        t=3*(a+b+1)+3*(c+e+1)
        gain=t-3*(y-x)
        cycle=t+3*(y-x)
        assert gain==6*(a+e+1)>0 and cycle==6*(c+b+1)
        assert cycle%3==0
        gains.add(gain)
        counts["sparse star comparisons"]+=1
    assert len(gains)<=6**d
for key in sorted(counts):
    print(key,counts[key])
