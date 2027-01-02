"""Finite controls for first-hit charging at distinct prices.
Only Python's standard library is needed.
"""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random

rng = Random(20270104)
stats = Counter()


def dyadic(n):
    return n >= 2 and not n & (n-1)


def hit_check(sites,M):
    certificates = []
    for i,A in sites.items():
        for x in A:
            possible = [x+y for y in A if dyadic(x+y)]
            if possible:
                certificates.append((i,x,rng.choice(possible)))
    hits = defaultdict(set)
    for i,j in combinations(sorted(sites),2):
        for x in sites[i]:
            for y in sites[j]:
                D=x+y+j-i
                if dyadic(D):
                    hits[D].add((i,j))
    T = defaultdict(list)
    for D,intervals in hits.items():
        for i,j in sorted(intervals,key=lambda p:p[::-1]):
            if not T[D] or T[D][-1]<i:
                T[D].append(j)
        assert all(any(i<=u<=j for u in T[D]) for i,j in intervals)
        stats["interval hits"] += len(intervals)
    S=1
    while S<=2*M:
        S*=2
    F,G={},{}
    paid=Counter()
    for sign,registry in ((1,F),(-1,G)):
        charged = set()
        for i,x,D in sorted(certificates,reverse=(sign==1)):
            image=i+sign*x+(S if sign<0 else 0)
            if image not in registry:
                registry[image]=(i,x)
                continue
            j,v=registry[image]
            assert (j-i)*sign>0 and D>=4
            assert D-x in sites[i] and D-x+v+abs(i-j)==D
            u=min((a for a in T[D] if sign*(a-i)>=0),key=lambda a:sign*a)
            assert sign*(j-u)>=0
            raw=i+sign*x
            assert 0<sign*(raw-u)<D
            key=(D,u,i==u,image)
            assert key not in charged
            charged.add(key)
            paid[sign,D,u]+=1
            stats["same-sign losses"]+=1
    for (sign,D,u),q in paid.items():
        assert q<2*D
    shared=F.keys() & G.keys()
    for image in shared:
        i,x=F[image]
        j,v=G[image]
        assert j<i and x+v+i-j==S
        u=next(a for a in T[S] if j<=a<=i)
        assert u<image<u+S
        stats["cross-sign losses"]+=1
    assert len(shared)<=len(T[S])*S
    area=max(sites)-min(sites)+1
    assert len(F.keys()|G.keys())<=area+S
    assert 2*len(certificates)<=area+S+len(T[S])*S+sum(paid.values())
    assert sum(paid.values())<=4*sum(D*len(h) for D,h in T.items() if D<=2*M)
    stats["signed lists"]+=1


for M in range(1,25):
    for _ in range(20):
        sites = {i:{j for j in range(1,M+1) if rng.random()<0.5}
                  for i in sorted(rng.sample(range(80),rng.randint(6,20)))}
        hit_check(sites,M)
for M in range(1,36):
    n=90
    A={1<<j for j in range(M.bit_length())}
    hit_check({i:A for i in range(n)},M)

for n in range(1,70):
    for D in [4,8,16,32,64]:
        l=D//4
        for _ in range(6):
            Y=set(rng.sample(range(n),rng.randint(0,n)))
            C=set(rng.sample(range(n),rng.randint(0,n)))
            groups=[]
            for i in range(n):
                if i in Y or i in C:
                    continue
                if not groups or i%(l+1)==0 or groups[-1][-1]!=i-1:
                    groups.append([])
                groups[-1].append(i)
            assert len(groups)<=(n+l)//(l+1)+len(Y)+len(C)
            assert all(g[-1]-g[0]<=l and D-1-l<=D-1-g[-1]+g[0]<=D-1
                       for g in groups)
            stats["prefix groupings"]+=1

for M in range(1,201):
    for y in range(1,101):
        assert 24*y*M+6*y*M.bit_length()<=30*y*M
        assert 2*sum(1<<j for j in range(1,(2*M).bit_length()))<=8*M
        stats["power and label costs"]+=1

for label in sorted(stats):
    print(label,stats[label])
