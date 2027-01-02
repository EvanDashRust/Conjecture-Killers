"""Finite interfaces of colored_savings.md."""
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(640039)
counts = Counter()


def physical():
    for x in range(1000):
        i,j,k,l=sorted(rng.sample(range(40),4))
        i,j,k,l=100*i,100*j,100*k,100*l
        a,b,c,d=[rng.randint(3,16) for _ in range(4)]
        def go(tip,hub,n):
            return [tip]+[(tip,t) for t in range(1,n)]+[hub]
        def check(a,b,c,d):
            r=go(i,"A",a)+go(k,"A",c)[::-1][1:]+list(range(k-1,j-1,-1))
            r+=go(j,"B",b)[1:]+go(l,"B",d)[::-1][1:]
            assert len(set(r))==len(r)
            s1=k-i-a-c
            s2=l-j-b-d
            sr=l-i+1-len(r)
            assert min(s1,s2,sr)>0 and s1+s2-sr==2*(k-j)
            return sr
        assert check(a,b,c,d)==1+check(a,b+1,c,d)
        counts["alternating trials"]+=1


def coverage():
    for m in range(2,61):
        for _ in range(12):
            S={x for x in range(m) if rng.randrange(5)}
            S.add(0)
            offers={0,1,rng.randrange(m),rng.randrange(m)}
            # At most two labels in an offer, with a light label used
            # on at most one earlier representative.
            fam={x:(rng.randrange(len(S)+4),rng.randrange(len(S)+4)) for x in sorted(offers)}
            fam[0]=()
            rep={x:i for i,x in enumerate(sorted(S))}
            U={(x+v)%m for x in S for v in offers if rep[x] not in fam[v]}
            assert S<=U
            dl={(x-y)%m for x in offers for y in offers}
            assert 1 in dl
            miss=lambda t: len(U-{(v+t)%m for v in U})
            assert max(map(miss,dl))<=len(U)-len(S)+4
            t3={sum(w)%m for w in product(dl,repeat=3)}
            assert max(map(miss,t3))<=3*max(map(miss,dl))
            d=0
            now={0}
            while len(now)<m:
                now={(v+t)%m for v in now for t in t3}
                d+=1
            assert d*len(t3)<=3*m
            assert sum(map(miss,range(m)))==len(U)*(m-len(U))
            assert max(map(miss,range(m)))<=d*max(map(miss,t3))
            counts["cyclic tests"]+=1

def integers():
    for W in range(2,24):
        for _ in range(20):
            S=set(range(0,2*W))
            for a in rng.sample(sorted(S),W-1):
                T=S-{a}
                if all(len({x%m for x in T})==m for m in range(1,W+1)):
                    S=T
            old=max(S)+1-len(S)
            for i in range(18):
                g=rng.randint(1,W)
                T=S|{x+g for x in S}
                assert len(T)>=len(S)+g
                assert max(T)+1-len(T)<=old
                S=T
                counts["binary increments"]+=1
    for mod in (False,True):
        for m in range(10,51):
            groups=[]
            for i in range(3):
                group={x:{(x+2*i)%(m+1), (x+3*i+6)%(m+1)}
                       for x in range(m) if rng.randrange(30)}
                groups.append(group)
            legal=total=0
            loss=Counter()
            for x,y in product(range(m),repeat=2):
                z=m-1-x-y
                if mod:
                    z%=m
                if not 0<=z<m:
                    continue
                total+=1
                if any(k not in g for k,g in zip((x,y,z),groups)):
                    loss["hole"]+=1
                    continue
                masks=[g[k] for k,g in zip((x,y,z),groups)]
                bad=0
                for a,b in combinations(range(3),2):
                    if masks[a]&masks[b]:
                        loss[a,b]+=1
                        bad=1
                legal+=1-bad
            assert total==(m*m if mod else m*(m+1)//2)
            assert legal>=total-sum(loss.values())
            for a,b in combinations(range(3),2):
                earlier=Counter(z for S in groups[a].values() for z in S)
                assert loss[a,b]<=sum(sum(earlier[z] for z in T) for T in groups[b].values())
            counts["integer triples" if not mod else "residue triples"]+=legal


if __name__=="__main__":
    physical()
    coverage()
    integers()
    for k,v in sorted(counts.items()):
        print(k,v)
