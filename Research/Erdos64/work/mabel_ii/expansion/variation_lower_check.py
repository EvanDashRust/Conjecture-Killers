"""Boundary and rate controls for variation_lower.md."""
from random import Random
from fractions import Fraction as F
from collections import Counter
import networkx as nx

cnt=Counter()
rng=Random(640052)


def supports():
    for _ in range(16):
        a=5
        G=nx.cycle_graph(a)
        lifts=[]
        x=a
        for i in range(a):
            j=(i+1)%a
            if rng.randrange(2):
                G.remove_edge(i,j)
                nx.add_path(G,[i,x,j])
                lifts.append([i,x,j])
                x+=1
            else:
                lifts.append([i,j])
        for i in range(2):
            mid=rng.randrange(a,x) if x>a else a
            x=max(x,mid+1)
            p=[i,mid,i+2]
            nx.add_path(G,p)
            lifts.append(p)
        L=max(Counter(v for p in lifts for v in p).values())
        d=max(map(len,lifts))-1
        V=set(G)
        for mask in range(1,1<<len(V)):
            S={i for i in V if mask>>i&1}
            if len(S)>len(V)//2:
                continue
            B=nx.node_boundary(G,S)
            R=min([S,V-S],key=lambda s:len(s&set(range(a))))
            names=R&set(range(a))
            assert len(names)<=16*L*len(B)
            assert all(any(v in p and (p[0] in names or p[-1] in names or set(p)&B)
                           for p in lifts) for v in R)
            assert len(S)<=len(R)<=(d+1)*(16*L**2+L)*len(B)
            cnt["smaller site side vs smaller terminal side"]+=1


def rates():
    for i in range(1,101):
        sigma=F(i,100)
        loss=sigma/10
        width=F(1)
        p=F(1)
        for _ in range(4):
            d=p-width+loss
            circumference=1-sigma+d
            if circumference<width-loss:
                break
            p=circumference
            width-=loss
        assert circumference<width-loss
        cnt["circumference drops"]+=1
    for i in range(100,200):
        k=F(i,100)
        a=(1-1/k+F(1,2))/2
        assert 1-a>F(1,2) and k*(1-a)<1
        cnt["lower exponents"]+=1


if __name__=='__main__':
    supports()
    rates()
    for k,v in sorted(cnt.items()):
        print(k,v)
