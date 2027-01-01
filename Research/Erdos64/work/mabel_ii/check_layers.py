"""Controls for power_layers.md.

A weighted edge expands to its own private path of unit steps. P is also
subdivided into private edges. Hence no cycle is missed by the enumeration
on the small multigraph with vertex and edge IDs.
"""
from collections import Counter
from itertools import combinations,product
from math import gcd
from random import Random


def dyad(t):
    return t>=4 and t&(t-1)==0


def inputs(xs,F):
    n=len(xs)
    arcs=[[] for _ in xs]
    for k,(a,b,c) in enumerate([(j,j+1,y-x) for j,(x,y) in
                               enumerate(zip(xs,xs[1:]))]+F):
        arcs[a].append((b,k,c))
        arcs[b].append((a,k,c))
    K=set()
    for start in range(n-1):
        todo=[(start,0,1<<start,-1)]
        while todo:
            a,t,V,e=todo.pop()
            if not start and a==n-1:
                K.add(xs[-1]-xs[0]-t)
                if min(K)<0:
                    return
            for b,k,v in arcs[a]:
                if b==start and k!=e and dyad(t+v):
                    return
                if b>start and not (V>>b)&1:
                    todo.append((b,t+v,V|1<<b,k))
    return K


def cross(i,j):
    x,y=i[:2]
    a,b=j[:2]
    return x<a<y<b or a<x<b<y


def save(i):
    return i[1]-i[0]-i[2]


def arrow(i,j):
    return cross(i,j) and i[1]-i[0]<=2*save(j)


def verify(xs,F,c):
    K=inputs(xs,F)
    if not K:
        return
    E=[(xs[x],xs[y],p) for x,y,p in F]
    c["longest"]+=1
    c["ties"]+=int(len({e[1] for e in E})<len(F))
    c["arrows"]+=sum(arrow(i,j) for i,j in product(E,repeat=2))
    c["max_n_over_q"] = max(c["max_n_over_q"],len(E)/(len(K)-1))
    g=gcd(*K)
    g0=g//gcd(g,2)
    for i,j in combinations(E,2):
        if cross(i,j):
            z=min(i[1],j[1])-max(i[0],j[0])
            assert save(i)+save(j)-2*z in K
        if i[1]==j[1]:
            assert save(i)!=save(j)
    for i,j,k in combinations(E,3):
        if cross(i,j) and cross(j,k) and cross(i,k):
            assert j[2]%g0==0 and 2*j[2]<save(i)+save(k)
            c["triangles"]+=1
            if max(save(h)/h[2] for h in (i,j,k))<=1:
                assert arrow(j,i) or arrow(j,k)
                c["oriented_triangles"]+=1
    for m in range(1<<len(E)):
        H=[e for j,e in enumerate(E) if (m>>j)&1]
        if not any(cross(i,j) for i,j in combinations(H,2)):
            assert len(K)>len(H)
    pool={i for i in E if i[2]%g0==0}
    B=[]
    while pool:
        group=[min(pool)]
        pool.remove(group[0])
        for i in group:
            for j in sorted(pool):
                if cross(i,j) or i[1]==j[1]:
                    group.append(j)
                    pool.remove(j)
        ends=sorted({w for e in group for w in e[:2]})
        B.extend(i[0] for i in group if i[0] in ends[1:-1])
    assert all(abs(x-y)>=g0 for x,y in combinations(B,2))
    c["separated"]+=len(B)


def dfs():
    c=Counter()
    for L in [3,7,13]:
        xs=[i*L for i in range(6)]
        for left in combinations(range(6),4):
            Y=[i for i in range(6) if i not in left]
            for right in product(Y,repeat=4):
                if any(i>=j for i,j in zip(left,right)):
                    continue
                powers=[[p for p in (1,2,4,8) if p<L*(v-u)]
                        for u,v in zip(left,right)]
                for pp in product(*powers):
                    verify(xs,list(zip(left,right,pp)),c)
    rng=Random(6139239)
    for _ in range(24000):
        xs=sorted(rng.sample(range(100),10))
        left=sorted(rng.sample(range(9),5))
        Y=[i for i in range(10) if i not in left]
        right=[rng.choice([v for v in Y if xs[v]>xs[x]+1] or [-1]) for x in left]
        if min(right)<0:
            continue
        powers=[rng.choice([p for p in (1,2,4,8,16,32,64) if p<xs[v]-xs[u]])
                for u,v in zip(left,right)]
        verify(xs,list(zip(left,right,powers)),c)
    verify([0,1,2,97,986,7499],[(0,3,64),(1,4,512),(2,5,4096)],c)
    assert c["oriented_triangles"]>0
    print("Actual weighted graphs",dict(sorted(c.items())),flush=True)


def nested():
    # Stress arbitrary arrow depths without expanding astronomical weights.
    # Here B is every integer on the range, g=1. We check only the pair
    # inequalities and the geometric contraction hypotheses at large scales.
    rng=Random(23373940)
    c=Counter()
    for _ in range(2000):
        E=[]
        for j in range(rng.randint(3,18)):
            p=1<<(11*(j+1))
            s=rng.randint(p//512,p//256)
            t=rng.randint(0,min(4,s//2))
            # Every block of its own power may use repeated right tips.
            x=0 if not E else E[-1][0]+rng.randint(1,4)
            y=x+s+p
            for a in sorted(set([x,x+t,x+rng.randint(0,t)])):
                E.append((a,y,p))
        groups={p:[i for i in E if i[2]==p] for p in {i[2] for i in E}}
        by_price=sorted(groups)
        prev=[]
        for p in by_price:
            H=groups[p]
            j=max(H,key=save)
            s=save(j)
            assert s*128<=p and s*128<=j[1]-j[0]+1
            assert all(abs(i[0]-j[0])<=s and abs(i[1]-j[1])<=2*s for i in H)
            assert 2*(12*s+1)*128<=600*(j[1]-j[0]+1)
            for i in H:
                for h in prev:
                    assert cross(h,i) and arrow(h,i)
                    assert 2*(h[1]-i[0])<=save(h)+save(i)
                    assert j[0]-6*s<=h[0]<=h[1]<=j[0]+6*s
                    c["previous_inside"]+=1
            prev.extend(H)
            c["powers"]+=1
        c["depth"]=max(c["depth"],len(by_price))
    print("Endpoint contraction stress",dict(sorted(c.items())),flush=True)


if __name__=="__main__":
    assert __debug__
    dfs()
    nested()
