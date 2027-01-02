"""Real skipped pairs on a rail ladder including tip coincidences."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random
import networkx as nx

rng=Random(650877)
out=Counter()


def join(a,b):
    assert a[-1]==b[0]
    return a+b[1:]


def trial(n,seed):
    g=nx.Graph()
    rails=[[(-1,0)],[(-2,0)]]
    tips=[{},{}]
    for j in range(2):
        for i in range(n):
            if not i or i%2!=j or seed==0 or (seed>1 and rng.randrange(2)):
                for _ in range(1+rng.randrange(2)):
                    rails[j].append((-1-j,len(rails[j])))
            else:
                out["ties"]+=1
            tips[j][i]=rails[j][-1]
        nx.add_path(g,rails[j])
    def seg(j,a,b):
        i,k=tips[j][a][1],tips[j][b][1]
        assert i<=k
        return rails[j][i:k+1]
    q=[]
    for i in range(n):
        start=tips[i%2][i]
        end=tips[1-i%2][i]
        path=[start,*[(i,k) for k in range(1+rng.randrange(4))],end]
        other=[start,(i,8),(i,9),end]
        nx.add_path(g,path)
        nx.add_path(g,other)
        q.append([path,other])
    packets=[]
    active=[]
    for i in range(0,n-1,2):
        vals=[seg(0,i,i+1)]
        for a,b in product(q[i],q[i+1]):
            vals.append(join(join(a,seg(1,i,i+1)),b))
        packets.append(vals)
        active.append((i,8))
    def route(word):
        a=[tips[0][0]]
        for j,u in enumerate(word):
            if j:
                a=join(a,seg(0,2*j-1,2*j))
            a=join(a,packets[j][u])
        if n%2:
            a=join(join(a,seg(0,n-2,n-1)),q[-1][0])
        return a
    for word in product(range(5),repeat=len(packets)):
        p=route(word)
        assert nx.is_simple_path(g,p)
        assert len(p)-1==sum(len(packets[i][j])-1 for i,j in enumerate(word))+len(route([0]*len(word)))-1-sum(len(t[0])-1 for t in packets)
        out["simultaneous"]+=1
    if len(packets)<3:
        return
    x="apex"
    g.add_edges_from((v,x) for v in active)
    word=[3]*len(packets)
    p=route(word)
    pos=[p.index(v) for v in active]
    i,j=next((i,j) for i in range(len(pos)) for j in range(i+1,len(pos))
             if (pos[i]-pos[j])%2==0)
    for section in product(range(5),repeat=j-i-1):
        w=word.copy()
        w[i+1:j]=section
        q1=route(w)
        cut=q1[q1.index(active[i]):q1.index(active[j])+1]
        assert nx.is_simple_path(g,[x]+cut) and g.has_edge(cut[-1],x)
        if all(len(packets[i+1+t][u])%2==len(packets[i+1+t][3])%2
               for t,u in enumerate(section)):
            assert (1+len(cut))%2==0
            out["even_closures"]+=1
        out["closures"]+=1


for n in range(4,12):
    for seed in range(4):
        trial(n,seed)


# Check integer menu arithmetic at small scales independently.
for g in (1,2):
    for _ in range(160):
        H=rng.randint(3,10)
        menus=[]
        for j in range(rng.randint(48,70)):
            while True:
                w=rng.randint(2,H)
                A={0,w}|{i for i in range(1,w) if rng.randrange(3)}
                if gcd(*A)==1:
                    break
            menus.append(A)
        W=sum(max(a) for a in menus)
        K=sum(len(a)-1 for a in menus)
        bound=Fraction(12*H*W,K)
        current={0}
        for a in menus:
            current={v+x*g for v in current for x in a}
        target={x*g for x in range(W+1) if bound<=x<=W-bound}
        assert target<=current
        out["grid_checks"]+=len(target)
print(dict(sorted(out.items())))
