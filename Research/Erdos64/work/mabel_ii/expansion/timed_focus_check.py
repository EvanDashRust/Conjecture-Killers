"""Finite interfaces for the colored trajectories of timed_focus.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from random import Random

rng=Random(640041)
counts=Counter()


def sample():
    # All possible transcripts and all outcomes on the label set.
    for _ in range(9):
        m=10
        arms=[[set(rng.sample(range(m),rng.randint(1,4))) for i in range(3)] for I in range(4)]
        subsets=set()
        for chosen in product([-1,0,1,2],repeat=4):
            S=set()
            for I,i in enumerate(chosen):
                if i>=0:
                    S.update(arms[I][i])
            if len(S)>=7:
                subsets.add(frozenset(S))
        total=sum(len(s) for row in arms for s in row)
        legal=0
        for E in product([0,1],repeat=m):
            if sum(sum(E[y] for y in s) for row in arms for s in row)>total:
                continue
            if any(4*sum(E[y] for y in s)<len(s) for s in subsets):
                continue
            legal+=1
        assert legal>0
        counts['uniform transcripts']+=4**4
        counts['uniformly good outcomes']+=legal


def greed():
    for _ in range(700):
        j,L,q=10,24,4
        f=[[rng.randrange(j) if rng.randrange(2) else -1 for x in range(L)]
           for i in range(j)]
        u=[[F(rng.randrange(9),8) for y in range(j)] for i in range(j)]
        x=[max(row) for row in u]
        # Competing old active, ordinary and free-through-y records.
        edges=[]
        for i,k in combinations(range(j),2):
            if rng.randrange(5)==0:
                edges.append((abs(x[i]-x[k]),i,k,-1))
            if rng.randrange(7)==0:
                edges.append((min(x[i],x[k]),i,k,-2))
        for y in range(j):
            occ=[(i,t) for i in range(j) for t in range(L) if f[i][t]==y]
            for (i,t),(k,t1) in combinations(occ,2):
                if i!=k or abs(t-t1)*(q-1)<=L:
                    edges.append((min(u[i][y],u[k][y]),i,k,y))
        taken={}
        weights=[]
        for a,i,k,y in sorted(edges,reverse=True):
            if i in taken or k in taken:
                continue
            taken[i]=taken[k]=a
            weights.append(a)
            if y>=0:
                assert min(u[i][y],u[k][y])>=a
                assert x[i]**2-(x[i]-a/2)**2>=a*a/4
            elif y==-1:
                xi=(3*x[i]+x[k])/4
                xk=(x[i]+3*x[k])/4
                assert x[i]**2+x[k]**2-xi**2-xk**2==3*a*a/8
        for k in range(1,9):
            t=F(k,8)
            left=Counter(y for i,row in enumerate(f) if taken.get(i,0)<t
                         for y in row if y>=0 and u[i][y]>=t)
            assert max(left.values(),default=0)<q
        assert sum(u[i][y] for i,row in enumerate(f) for y in row if y>=0)<=j*q+2*L*sum(weights)
        counts['free-mass tests']+=1

def idle():
    # A trajectory can share its initial segment with many later copies.
    for _ in range(150):
        a,c=0,F(0)
        T=10
        live=[(F(1),0)]
        for i in range(T):
            n=rng.randint(0,5)
            a+=F(n,2)*sum(m for m,z in live if z<8)
            new=[]
            for m,z in live:
                if z>=8:
                    new.append((m,z))
                else:
                    new += [(m/2,z+n),(m/2,z)]
            live=new
            assert sum(m for m,z in live)==1
        c=sum(m*z for m,z in live)
        assert a==c<=8+5
        counts['idle ledgers']+=1


def powers():
    B=10**6
    assert B*2>1 and B//2==500000
    assert 500020<600020<650000<2*B//3
    assert 600020<B
    assert 200*B+4<10**9
    assert 3*B<6*B and 200*B>180*B
    for x in range(1,100):
        eta=F(x,1000)
        xi=eta/10**11
        assert 10**9*xi<eta and 200*B*xi<1
        counts['scale checks']+=1


if __name__=="__main__":
    sample()
    greed()
    idle()
    powers()
    for k,v in sorted(counts.items()):
        print(k,v)
