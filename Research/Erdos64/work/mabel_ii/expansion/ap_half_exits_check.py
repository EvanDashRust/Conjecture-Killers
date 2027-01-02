"""Check image signs, mixed collisions, covers and disjointness."""
from itertools import combinations,product
from functools import lru_cache
from random import Random
import networkx as nx

rng=Random(640084)


def powers():
    collisions=divs=targets=0
    for kp in range(8):
        K=1<<kp
        for dp in range(kp+1,kp+9):
            D=1<<dp
            for ep in range(kp+1):
                E=1<<ep
                assert E<=K<D
                for S in (2*D,4*D,8*D,32*D):
                    j=S-D-E
                    assert j>0 and j+D+E==S
                    # Same-sign order, opposite-sign order and reflection
                    if S==2*D:
                        assert D==j+E and -j-E==-D
                    else:
                        assert E==S-j-D and D==S-j-E
                    collisions+=1
                    B=16*S
                    for h in range(ep+2):
                        d=1<<h
                        assert 2*E%d==0 and 2*D%d==0 and B%d==0
                        divs+=1
                        for t in (32,40,75,100):
                            P=1024
                            for step in (P-t,P-t//2):
                                for a,b in ((0,0),(0,B-d),(B-d,0)):
                                    c=B*P-(B*step+b-a+2*D)
                                    assert c%d==0 and 0<=c<=d*2*B*t
                                    targets+=1
    return collisions,divs,targets


def overlaps():
    tests=0
    for n in range(1,7):
        for a,b,c in product(range(n),repeat=3):
            if a in (b,c):
                continue
            kept=sum(((u>>a)&1) and not (u>>b)&1 and not (u>>c)&1 for u in range(1<<n))
            assert kept*8>=1<<n
            tests+=1
    return tests


def pack_hit(U,paths):
    @lru_cache(None)
    def search(free):
        return max([0]+[1+search(free^p) for p in paths if free&p==p])
    nu=search(U)
    tau=min(s.bit_count() for s in range(U+1) if all(s&p for p in paths))
    return nu,tau


def forest():
    count=large=0
    for G in nx.graph_atlas_g():
        n=len(G)
        if not 3<=n<=6 or not nx.is_connected(G):
            continue
        routes=[]
        for x,y in combinations(G,2):
            for l in nx.all_simple_paths(G,x,y):
                tips=(1<<x)|(1<<y)
                routes.append((tips,sum(1<<i for i in l[1:-1])))
        U=(1<<n)-1
        for _ in range(50):
            Q=rng.randrange(1,U+1)
            S=rng.randrange(1,U+1)&Q
            if Q.bit_count()<2 or not S:
                continue
            cross=set()
            same=set()
            for t,b in routes:
                if not (t&S) or t&Q!=t or b&Q:
                    continue
                (same if t&S==t else cross).add(t|b)
            p,q=pack_hit(U,same)
            r,s=pack_hit(U,cross)
            allp,allq=pack_hit(U,same|cross)
            assert p<=q<=4*p and s==r
            assert allp<=allq<=s+q<=5*allp
            count+=1
            large+=allq>allp
    assert large
    return count,large


if __name__=="__main__":
    print("image collisions, step divisors, corrections",*powers())
    print("label exclusion cases",overlaps())
    print("packing and hitting, strict differences",*forest())
