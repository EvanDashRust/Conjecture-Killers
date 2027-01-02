"""Finite arithmetic and geometric controls for disjoint charges on metric motions."""
from fractions import Fraction as F
from random import Random
from collections import Counter
import networkx as nx

rng=Random(310784)
C=Counter()


def moves():
    for _ in range(750):
        groups=[(rng.randint(-200,200), rng.randrange(1,26)) for _ in range(18)]
        keep=[]
        owner={}
        for i in sorted(range(18),key=lambda i:-groups[i][1]):
            x,r=groups[i]
            for j in keep:
                y,t=groups[j]
                if abs(y-x)<=r+t:
                    owner[i]=j
                    break
            else:
                owner[i]=i
                keep.append(i)
        x=rng.randint(-200,200)
        x0=x
        visited=set()
        small=0
        for _ in range(35):
            L=[i for i,(a,r) in enumerate(groups) if abs(a-x)<=r]
            if not L:
                x+=rng.choice([-3,3])
                small+=3
            else:
                i=rng.choice(L)
                y,t=groups[owner[i]]
                visited.add(owner[i])
                a,r=groups[i]
                x=rng.randint(a-r,a+r)
                assert abs(x-y)<=3*t
            assert abs(x-x0)<=small+sum(6*groups[j][1] for j in visited)
            C['bisection prefixes']+=1
        for R in (10,50,150):
            events=Counter()
            for a,r in groups:
                w=min(20*r,R)
                events[a-2*R-3*r]+=w
                events[a+2*R+3*r+1]-=w
            h=0
            N=0
            last=min(events)
            for j in sorted(events):
                if h>=R:N+=j-last
                h+=events[j]
                last=j
            assert not h and N<=220*sum(r for _,r in groups)
            C['level lists']+=1

def next_time(A,j,D):
    # First root by exact interpolation, with either sign of height.
    for u in range(j,min(j+D,len(A)-1)):
        h=abs(A[u]-A[j])
        k=abs(A[u+1]-A[j])
        p,q=2*(u-j)+3*h, 2*(u-j+1)+3*k
        if p<=2*D<=q:
            d=F(2*D-p,q-p)
            return u+d,h+d*(k-h)
    raise AssertionError('no root')


def shifts():
    for _ in range(1600):
        n=rng.randint(8,400)
        A=[0]
        drift=rng.choice([-1,0,1])
        for i in range(n):
            A.append(A[-1]+rng.choice([-1,0,1,drift,drift]))
        near=sorted({0,n}|{i for i in range(n) if rng.randrange(10)<2})
        j=0
        used=set()
        hulls=[]
        while n-j>=4:
            D=1<<((n-j).bit_length()-1)
            y,b=next_time(A,j,D)
            assert y-j+3*b/2==D
            k=next(i for i in near if i>=y)
            assert 5*(n-k)<=4*(n-j)
            G=0
            if k!=y:
                G=k-max(x for x in near if x<y)
                assert k not in used
                used.add(k)
            U=max(b,G)
            assert abs(A[k]-A[j])<=2*U
            if U>0:hulls.append((A[k],6*U))
            assert abs(abs(A[k]-A[j])-b)<=G
            if b>1000*G:
                L=abs(A[k]-A[j])
                target=D-(k-j)-L
                assert 4*L<=10*target<=6*L
                C['exact shift margins']+=1
            j=k
            C['time steps']+=1
        keep=[]
        for x,r in sorted(hulls,key=lambda w:-w[1]):
            if all(abs(y-x)>r+t for y,t in keep):keep.append((x,r))
        for x,r in hulls:
            assert any(abs(y-x)+r<=3*t for y,t in keep)
        assert abs(A[-1]-A[0])<=3+sum(6*t for _,t in keep)
        C['height sweeps']+=1


def levels():
    # Compare extreme members of real annular components and their ascents.
    for s in range(5,18):
        X=nx.cycle_graph(6*s)
        X.add_edges_from((j,j+2) for j in range(0,6*s-2,8))
        d=dict(nx.all_pairs_shortest_path_length(X))
        for root in range(5):
            P=nx.single_source_shortest_path(X,root)
            for j in range(1,max(d[root].values())+1):
                top=X.subgraph(t for t in X if d[root][t]>=j)
                for B in nx.connected_components(top):
                    U=[x for x in B if d[root][x]==j]
                    for x in U:
                        for y in U:
                            R=(d[x][y]-1)//4
                            if R<1:continue
                            p=P[x][j-R]
                            assert min(d[p][z] for z in B|set(P[y]))>=R
                            C['actual high pairs']+=1


if __name__=='__main__':
    assert __debug__
    moves()
    shifts()
    levels()
    assert C['actual high pairs'] and C['exact shift margins']
    for k in sorted(C):print(k,C[k])
