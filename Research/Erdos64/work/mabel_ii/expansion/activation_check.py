"""Simplex, coarse checkpoint and endpoint assignment regression tests."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'astra63'))
from check_gap_parity import trails

rng=Random(641110)
C=Counter()


def grid(N,colors):
    nodes=[(i,j,N-i-j) for i in range(N+1) for j in range(N-i+1)]
    dist={x:rng.randrange(3) for x in nodes}
    for x in nodes:
        i=dist[x]
        while not x[i]:i=(i+1)%3
        dist[x]=i
    face=0
    for i in range(N):
        for j in range(N-i):
            tri=[(i,j),(i+1,j),(i,j+1)]
            cells=[tri]
            if i+j+1<N:cells.append([tri[1],tri[2],(i+1,j+1)])
            for W in cells:
                Y={dist[s,t,N-s-t] for s,t in W}
                face+=len(Y)==colors
                C['little simplices']+=1
    assert face%2
    C['full color triangles']+=face


def collars():
    for _ in range(2500):
        g=rng.randrange(2,11)
        m=20000
        L=30
        H=sorted([0,m]+rng.sample(range(1,m),g-1))
        u=[0]*(2*g)
        for j in range(30):u[rng.randrange(2*g)]+=10
        active=[H[0]]
        lost=0
        for i,(a,b) in enumerate(zip(H,H[1:])):
            x,y=u[2*i:2*i+2]
            if x+y>b-a-L:
                C['merged gaps']+=1
                lost+=b-a
            else:
                assert a+x+L<=b-y
                active.append(b)
        assert len(active)>=2 and lost<=sum(u)+g*L
        C['root systems']+=1

def show(a,b):
    step=1 if a<=b else -1
    return list(range(a,b+step,step))


def lift(Q,left,right,depth,extra):
    last=200*(len(depth)-1)
    def land(q):
        return max(0,min(last,q*200+rng.randrange(-5,6)))
    def branch(i,j,origin,target):
        long=extra and depth[target]<=depth[origin]
        return [('new',i,j,0)]+([('new',i,j,1)] if long else [])
    W=[0]
    for i,a,b,orient in Q:
        lo,hi=200*i,200*i+200
        Z=show(lo+30,hi-30)
        if a:
            Z=[land(left[i])]+branch(i,0,i,left[i])+Z
        else:Z=show(lo+10,lo+29)+Z
        if b:
            Z+=branch(i,1,i+1,right[i])+[land(right[i])]
        else:Z+=show(hi-29,hi-10)
        if orient<0:Z.reverse()
        assert abs(W[-1]-Z[0])<=20
        W+=show(W[-1],Z[0])[1:]+Z[1:]
    W+=show(W[-1],last)[1:]
    assert len(set(W))==len(W)
    assert 0.6*last<=len(W)-1<=last+10
    return len(W)


def paths():
    for n in range(2,7):
        for _ in range(130):
            depth=[0]+[rng.randrange(0,4) for _ in range(n-1)]+[0]
            root=[i for i,z in enumerate(depth) if z==0]
            def pick(i):
                nxt=[j for j,x in enumerate(depth) if x>depth[i]]
                return rng.choice(nxt if nxt and rng.randrange(4) else [j for j in root if i!=j])
            left=[pick(i) for i in range(n)]
            right=[pick(i) for i in range(1,n+1)]
            system=list(trails(left,right))
            assert len(system)>=2 and not len(system)%2
            for Q in system:
                links=[(i,left[i]) for i,a,b,e in Q if a]+[(i+1,right[i]) for i,a,b,e in Q if b]
                if not links:continue
                assert Counter(x for x,y in links)==Counter(y for x,y in links)
                active=sum(depth[y]==0 for x,y in links)
                assert active>=1
                C['passive and active lifts']+=active<len(links)
                C['nonidentity assignments']+=1
                # Same arrival choices, change the active arcs only.
                state=rng.getstate()
                lo=lift(Q,left,right,depth,False)
                rng.setstate(state)
                hi=lift(Q,left,right,depth,True)
                assert hi-lo==active
            C['endpoint data']+=1


def tuples():
    for K in range(1,17):
        F=100*(K+4)**3
        assert F>2*(K+4)*K+2
        for _ in range(125):
            t=[rng.randrange(5000) for _ in range(K+1)]
            a=2
            for j in range((K+2)**2+1):
                if all(not (a<abs(x-y)<=3*a) for x,y in combinations(t,2)):break
                a*=3
            assert j<=(K+2)**2
            i=0
            kept=[]
            while i<=K:
                p=max(s for s in range(i,K+1) if abs(t[i]-t[s])<=a)
                assert abs(t[i]-t[p])<=a
                kept.append(t[p])
                i=p+1
            assert all(abs(x-y)>3*a for x,y in combinations(kept,2))
            C['tuple thinnings']+=1

def pruning():
    for _ in range(120):
        n=2000
        d=rng.randrange(110,301)
        t=rng.randrange(4,15)
        X=set(rng.sample(range(n),rng.randrange(500,1500)))
        A=sorted(X)
        lost=0
        for i,x in enumerate(A):
            if i<t or i+t>=len(A) or A[i+t]-x>d or x-A[i-t]>d:
                lost+=1
        assert lost<=2*t*((n+d-1)//d)
        C['pruning order bounds']+=1


if __name__=='__main__':
    if not __debug__:raise ValueError('Enable assertions')
    for n in range(2,26):
        for j in range(10):grid(n,3)
    collars()
    paths()
    tuples()
    pruning()
    assert C['passive and active lifts'] and C['merged gaps']
    for k in sorted(C):print(k,C[k])
