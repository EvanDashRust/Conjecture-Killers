"""Check the omitted-contact and nested-reversal identities on actual paths."""
from collections import Counter
import random
import networkx as nx

rng=random.Random(80422)
C=Counter()


def outer():
    for _ in range(800):
        m=rng.randint(17,90)
        p=rng.randint(20,30)
        r=p+rng.randint(2,15)
        for side in [-1,1]:
            data=[]
            for v in sorted(rng.sample(range(1,m),2)):
                t=p-rng.randint(1,17) if side<0 else r+rng.randint(1,17)
                c=rng.randint(1,90)
                a=abs(t-p)-v-c
                b=abs(t-r)-(m-v)-c
                assert a-b==m-2*v+side*(r-p)
                data.append((v,a,b))
            (v,a,b),(u,d,e)=data
            assert a-b-d+e==2*(u-v)
            C["distinct exterior labels"]+=1


def nested():
    for _ in range(2700):
        m=rng.randint(9,80)
        l,h,t,j,k=sorted(rng.sample(range(m+1),5))
        if rng.randrange(5)==0:h=l
        if rng.randrange(5)==0:j=k
        if (l,k)==(h,j):continue
        G=nx.path_graph(m+1)
        z=m+1
        reach=[t]+[("w",i) for i in range(rng.randrange(7))]+[z]
        nx.add_path(G,reach)
        c=len(reach)-1
        rows=[]
        for n,(a,b) in enumerate([(l,k),(h,j)]):
            alternative=[a]+[(n,i) for i in range(rng.randint(1,20))]+[b]
            nx.add_path(G,alternative)
            paths=[
                list(range(a))+alternative+list(range(b+1,m+1)),
                list(range(a))+alternative+list(range(b-1,t-1,-1))+reach[1:],
                list(range(m,b,-1))+alternative[::-1]+list(range(a+1,t+1))+reach[1:],
            ]
            for path in paths:assert nx.is_simple_path(G,path)
            s,d,e=(len(path)-1 for path in paths)
            S=m-s
            plus=d-t-c; minus=e-(m-t)-c
            assert plus+S==2*(b-t)
            assert minus+S==2*(t-a)
            rows.append((S,plus,minus))
            C["physical reversal triples"]+=1
        (a,b,d),(x,y,w)=rows
        assert (b-y)-(x-a)==2*(k-j)
        assert (d-w)-(x-a)==2*(h-l)
        C["paired four-price identities"]+=1


def budgets():
    for m in [0,1,3,20,400,1010]:
        for d in range(1,50):
            nodes=10*m+33*d
            children=10*m+34*d
            pieces=4*nodes+4*children+d+6*m
            assert pieces<=100*m+300*d
            C["dirty selection charges"]+=1


if __name__=="__main__":
    outer()
    nested()
    budgets()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
