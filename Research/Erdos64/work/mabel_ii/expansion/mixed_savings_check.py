"""Middle occurrences, label ownership and strict rates in mixed_savings.md."""
from collections import Counter,defaultdict
from random import Random
from itertools import product
import networkx as nx

rng=Random(640040)
counts=Counter()


def hierarchy(colors,d,k,roots):
    n=len(colors)
    size=n//roots
    panel=[list(range(start,start+size)) for start in range(0,n,size)]
    for _ in range(d):
        new=[]
        for p in panel:
            # The coordinates in a child belong to that geometric panel even
            # after removal. Empty slots are never compacted.
            w=len(p)//k
            occupied=defaultdict(set)
            for x,i in enumerate(p):
                if i>=0:
                    occupied[colors[i]].add(x//w)
            for x,i in enumerate(p):
                if i>=0:
                    z=occupied[colors[i]]
                    if min(z)<x//w<max(z):
                        p[x]=-1
                        counts['dropped middle tips']+=1
            new.extend([p[t*w:(t+1)*w] for t in range(k)])
        panel=new
    hit=defaultdict(Counter)
    for j,part in enumerate(panel):
        for i in part:
            if i>=0:
                hit[colors[i]][j]+=1
    m=0
    for C in hit.values():
        assert len(C)<=roots*2**d
        m+=max(C.values())
    assert roots*2**d*m>=sum(sum(v.values()) for v in hit.values())
    counts['hierarchies']+=1


def panels():
    for cols in product(range(3),repeat=9):
        hierarchy(cols,2,3,1)
    for _ in range(75):
        c=rng.randint(3,20)
        hierarchy([rng.randrange(c) for _ in range(2*4**4*3)],4,4,2)
    for _ in range(50):
        G=nx.path_graph(90)
        h=91
        used=set()
        turns={}
        for j in range(8):
            x=j*10+6
            y=rng.randrange(3)+h
            v=(x,y)
            G.add_edges_from([(x,v),(v,y)])
            used.add(y)
            turns[y]=turns.get(y,0)+1
        for p in nx.all_simple_paths(G,0,89):
            t=sum(x in used for x in p)
            assert len(p)-1<=89-t*6
            counts['spaced routes']+=1


def rates():
    for t in range(100000):
        u=t+1000
        assert 100<u-50<110000
        assert u-4>u-50+13
        assert 300000-10**9<-u-7
        counts['panel exponent levels']+=1
    B=10**6
    for a in (50,3000,10*B):
        ins=3*a+1
        assert 3*a+3<10**10-2
        assert ins-180*B+2<0
        assert ins-10**9+2<-4
    assert 180*B-7*B-2>10*B
    assert 101000-9001>4 and 101000-1007>3000>1007
    assert 9+1<13 and 2*110012+1<230000


if __name__=="__main__":
    panels()
    rates()
    for k,v in sorted(counts.items()):
        print(k,v)
