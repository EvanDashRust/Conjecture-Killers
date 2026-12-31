"""Tests of the two-rail extraction. Identity rungs are implicit away from changes."""
from collections import Counter
from itertools import combinations
from random import Random
from fractions import Fraction as F

R=Random(337419)
C=Counter()
Q=2


def inflate(I,r):
    a,b=I[:2]
    return a-r*(b-a), b+r*(b-a)


def meet(I,J):
    return max(I[0],J[0])<=min(I[1],J[1])


def length(S):
    end=0
    total=0
    for a,b in sorted(I[:2] for I in S):
        total+=max(0,b-max(a,end))
        end=max(b,end)
    return total


def ordercheck(ops):
    for rail in range(2):
        old=0
        for op in ops:
            ranks=[t for piece in op for name,t in piece[:2] if name==rail]
            if ranks:
                assert len(set(ranks))==2 and old<min(ranks)
                old=max(ranks)
    # Compress all retained rail pieces. A chord here can be a path through a hub.
    for mask in range(1<<len(ops)):
        head=[0,1]
        for i,op in enumerate(ops):
            if mask>>i&1 and len(op)==2:
                head.reverse()
        # Independently follow the two routes on the ordered port graph.
        edges={}
        last=[(0,0),(1,0)]
        for i,op in enumerate(ops):
            if not mask>>i&1:
                continue
            for u,v,_ in op:
                if u[1]>v[1] and u[0]==v[0]:
                    u,v=v,u
                if u[0]!=v[0]:
                    def earlier(t):
                        return t[1]==min(p[1] for o in op for p in o[:2] if p[0]==t[0])
                    if not earlier(u):
                        u,v=v,u
                    assert earlier(u) and not earlier(v)
                edges[u]=v
            for rail in range(2):
                tips=sorted(p for o in op for p in o[:2] if p[0]==rail)
                if tips:
                    edges[last[rail]]=tips[0]
                    last[rail]=tips[1]
        for i in range(2):
            edges[last[i]]=(i,None)
        seen=set()
        for i in range(2):
            p=i,0
            while p in edges:
                assert p not in seen
                seen.add(p)
                p=edges[p]
            assert p==(head[i],None)
        assert len(seen)==len(edges)
        C["routings"]+=1


def trial(t):
    # X and Y tips have every integer rank, with one retained matching.
    # The only nontrivial open components are stars. Include every proper path.
    paths=[]
    perm={}
    centers=R.randint(1,5)
    for z in range(1,centers+1):
        base=z*3000000
        w=R.randint(900,14000)
        tips=R.sample(range(base,base+w),R.randint(8,20))
        mode=(t+z)%5
        if mode==0:
            a,b=base,base+w
            paths.append(((0,b),(1,a),None))
        if mode==1:
            paths.append(((0,base),(0,base+w),None))
        if mode==2:
            # One eligible inversion may cross at an actual off-rail vertex.
            mid=base+w//2
            U=[(0,base+w),(1,base),(0,mid),(1,mid)]
            perm[mid]=(mid,z)
            paths.extend((u,v,z) for u,v in combinations(U,2))
        if mode>=3:
            for a,b in zip(tips[:3],tips[3:6]):
                perm[a]=(b,None)
                perm[b]=(a,None)
            for i in range(4):
                U=[(R.randrange(2),j) for j in R.sample(tips[6:]+[base,base+w],4)]
                paths.extend((u,v,100*z+i) for u,v in combinations(U,2))
    paths += [((0,a),(1,b),hub) for a,(b,hub) in perm.items() if hub is None]
    candidates=[]
    for x,y,h in paths:
        if x[1]<y[1]:
            x,y=y,x
        b,a=x[1],y[1]
        if b-a >= 100*(1+(h is not None)+Q):
            candidates.append((a,b,x,y,h))
    good=[I for I in candidates if not any(
        J[1]-J[0]>4*(I[1]-I[0]) and meet(J,inflate(I,6)) for J in candidates)]
    chosen=[]
    for I in sorted(good,key=lambda x:x[0]-x[1]):
        if all(not meet(inflate(I,20),inflate(J,20)) for J in chosen):
            chosen.append(I)
    assert sum(b-a for a,b,*_ in chosen)*101>=length(candidates)
    seen=set()
    ops=[]
    for a,b,x,y,h in sorted(chosen):
        d=b-a
        assert d>=300
        if x[0]==y[0]:
            op=[(x,y,h)]
            C["returns"]+=1
        else:
            # Choose the closest eligible matching pair to the middle,
            # except in a sample where a displaced mate is preferred.
            pick=None
            order=[(a+b)//2+u for u in range(-20,21)]
            order.insert(0,(a+b)//2)
            if mode%2:
                order=list(perm)+order
            for i in order:
                j,h2=perm.get(i,(i,None))
                if 4*(b-i)>=d and 4*(j-a)>=d:
                    pick=(i,j,h2)
                    break
            assert pick
            i,j,h2=pick
            assert abs(i-j)<=4*d
            if h is not None and h==h2:
                op=[(x,(x[0],i),h)]
                C["meetings"]+=1
            else:
                op=[(x,y,h),((x[0],i),(y[0],j),h2)]
                C["swaps"]+=1
        cost=0
        for u,v,key in op:
            cost+=1+(key is not None)
            if key is not None:
                assert key not in seen
                seen.add(key)
            assert all(a-4*d<=tip[1]<=b+4*d for tip in (u,v))
        assert d//4-cost>=d/5
        ops.append(op)
    ordercheck(ops)
    C["chosen"]+=len(chosen)
    C["candidates"]+=len(candidates)
    C["nongood"]+=len(candidates)-len(good)


for t in range(1000):
    trial(t)
assert C["meetings"] and C["swaps"] and C["nongood"]
for scale in range(1,501):
    beta=F(scale,20000)
    q=beta/12
    p=1-beta/24
    r=1-3*beta
    m=1-beta/100
    assert max(q+1-beta/6,1-q)<p
    assert r+2*beta<p
    assert 1-beta/72<m
    assert beta/7+r < p-2*beta
    C["exponents"]+=1
for k,n in sorted(C.items()):
    print(k,n)
