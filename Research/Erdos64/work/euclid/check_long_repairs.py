"""All six-cycle augmentations, two-arm savings and disjoint spans."""
from collections import Counter
from itertools import combinations
from random import Random


def chords(cnt):
    ring={tuple(sorted((i,(i+1)%6))) for i in range(6)}
    possible=sorted(set(combinations(range(6),2))-ring)
    for word in range(1<<len(possible)):
        adj=[set() for _ in range(6)]
        E=ring|{e for i,e in enumerate(possible) if word>>i&1}
        for x,y in E:
            adj[x].add(y)
            adj[y].add(x)
        if any(len(a&b)>1 for a,b in combinations(adj,2)):
            cnt["four cycle"]+=1
        else:
            misses=sum(len(adj[i])==2 for i in (1,2,4,5))
            assert misses>=2
            cnt["still low "+str(misses)]+=1


def pack(cnt):
    rng=Random(6400921)
    for _ in range(2000):
        spans=[]
        for j in range(60):
            l=rng.randrange(1000)
            d=rng.randrange(1,20)
            x=rng.choice([1,2])
            y=rng.randrange(4)
            gap=4*d+y-x
            assert gap-1>=d and 2*(gap-1)>=d+1
            spans.append((d,l,gap-1))
        paid=allspots=set()
        jumps=[]
        for d,l,gain in sorted(spans,reverse=True):
            J=set(range(l,l+d+1))
            allspots=allspots | J
            if paid.isdisjoint(J):
                jumps.append(gain)
                paid=paid | J
        assert len(allspots)<=3*len(paid)<=6*sum(jumps)
        e=rng.randint(1,sum(jumps))
        a=0
        for t in jumps:
            a+=t
            if a>=e:
                break
        assert 0<=a-e<=max(jumps)
        cnt["covers"]+=1


if __name__=="__main__":
    cnt=Counter()
    chords(cnt)
    pack(cnt)
    print(sorted(cnt.items()))
