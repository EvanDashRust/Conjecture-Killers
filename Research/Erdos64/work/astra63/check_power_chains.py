"""Local arithmetic controls for the two sign pairings and monotone chains."""
from itertools import product, combinations
from collections import Counter
from random import Random

def cells():
    triples = peaks = too_close = 0
    ps = [2**i for i in range(2, 13)]
    for x, a, b, c in product(range(8), ps, ps, ps):
        sig = 1 - 2*(x%2)
        u = x+a-b+sig
        v = x-a+c+sig
        assert ((u+b)//2, (v-c)//2) == ((x+a)//2, (x-a)//2)
        assert (u-x)%2 and (v-x)%2
        if min(abs(x-u), abs(x-v), abs(u-v)) < 2:
            too_close += 1
            continue
        triples += 1
        assert b != a != c
        if a > b and a > c:
            peaks += 1
            assert u > v and u-v+b+c == 2*a
    return triples, peaks, too_close

def rows():
    # Exhaust only small orders. Interruption spans need not be physical.
    count = links = two = 0
    for gaps in product((2,3,5), repeat=4):
        pos=[0]
        for g in gaps:
            pos.append(pos[-1]+g)
        for prices in product((4,8,16), repeat=5):
            if any((t:=prices[i]+prices[j]+pos[j]-pos[i]) & (t-1) == 0
                   for i,j in combinations(range(5), 2)):
                continue
            count += 1
            adj=[[] for _ in prices]
            for s in (-1,1):
                by={}
                for i,(x,p) in enumerate(zip(pos,prices)):
                    y=x+s*p
                    assert y not in by
                    if y^1 in by:
                        j=by[y^1]
                        assert prices[j]!=p and j not in adj[i]
                        adj[i].append(j)
                        adj[j].append(i)
                        links+=1
                    by[y]=i
            two += sum(len(a)==2 for a in adj)
            assert all(sum(prices[j]<prices[i] for j in a)<=1 for i,a in enumerate(adj))
    return count,links,two

def chains():
    rng=Random(508)
    cases=pairs=0
    for _ in range(10000):
        powers = [1<<i for i in sorted(rng.sample(range(2,29),rng.randrange(3,16)),reverse=True)]
        side = rng.choice((-1,1))
        pos = [rng.randrange(100)]
        for i,(p,q) in enumerate(zip(powers,powers[1:])):
            t = pos[i]+side*p
            pos.append((t^1)-side*q)
            assert (pos[-1]-pos[-2])%2 == 1
            assert abs(pos[-1]-pos[-2])<=p-q+1
            assert len(set(pos))==len(pos)
            side = -side
            pairs+=1
        for j,p in enumerate(powers):
            assert sum(abs(pos[i+1]-pos[i]) for i in range(j,len(pos)-1)) <= 2*p
        for i,j in combinations(range(len(pos)),2):
            if (j-i)%2==0:
                t=abs(pos[i]-pos[j])+powers[i]+powers[j]
                assert powers[i]<t<2*powers[i]
        cases+=1
    return cases,pairs

if __name__=="__main__":
    print("paired origins, forbidden maxima, excluded coincidences", cells())
    print("valid rows, sign links, doubly linked sites", rows())
    print("descending chains and links", chains())
    print("PASS finite local identities only")
