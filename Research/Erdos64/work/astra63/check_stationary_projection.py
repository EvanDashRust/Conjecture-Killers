"""Finite controls for the stationary and unary projection notes.
All probabilities use exact rational arithmetic. Not a formal proof.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random


def good_table(records, word, rank):
    path = ["HIJ".index(w) for w in word]
    mass = Counter(t[path[0]] for t in records)
    state = {(v,v,-1):F(k,len(records)) for v,k in mass.items()}
    for i,(left,right) in enumerate(zip(path,path[1:])):
        adj = defaultdict(Counter)
        for row in records:
            adj[row[left]][row[right]] += 1
        new = defaultdict(F)
        for (start,cur,peak),p in state.items():
            if i:
                peak = max(peak, rank[left][cur])
            for dst,k in adj[cur].items():
                new[start,dst,peak] += p*F(k,adj[cur].total())
        state = new
    assert sum(state.values())==1
    good = defaultdict(F)
    for (a,b,h),p in state.items():
        if min(rank[path[0]][a],rank[path[-1]][b])>=h:
            good[a,b] += p
    keys = sorted(mass)
    out = {}
    for mask in range(1,1<<len(keys)):
        chosen = tuple(v for i,v in enumerate(keys) if mask>>i&1)
        s = F(sum(mass[x] for x in chosen),len(records))
        out[chosen] = s,sum(good[p] for p in product(chosen,repeat=2))
    return out


def walks(rng):
    cases = 0
    for deterministic in (False,True):
        for _ in range(100):
            n=rng.randint(2,5)
            r=[[rng.randint(1,20) for _ in range(n)] for _ in range(3)]
            if deterministic:
                parent=[rng.randrange(n) for _ in range(n)]
                pool=[(h,i,j) for h,i,j in product(range(n),repeat=3)
                      if h==parent[j] and r[0][h]>=max(r[1][i],r[2][j])]
                words={"HIH":(2,1),"HIJIH":(4,4),"HIHJIH":(4,4)}
            else:
                pool=[(h,i,j) for h,i,j in product(range(n),repeat=3)
                      if r[0][h]>=r[1][i]>=r[2][j]]
                words={"HIH":(2,1),"HJH":(2,1),"HJIJH":(4,4),"HIJH":(3,16)}
            if not pool:
                continue
            rows=rng.choices(pool,k=rng.randint(1,40))
            for word,(a,b) in words.items():
                f=good_table(rows,word,r)
                assert f==good_table(rows,word[::-1],r)
                for s,p in f.values():
                    assert p>=s**a/b,(word,s,p)
                    cases+=1
            word="HIHIJIH" if deterministic else "HIHJIJH"
            for s,p in good_table(rows,word,r).values():
                assert p>=s*(s/4)**6/128
                cases+=1
    return cases


def helpers():
    cases=0
    for c in range(1,60):
        for a,b in product(range(1,24),repeat=2):
            q=gcd(a,b,c)
            if q&(q-1):
                continue
            moves=(2*a,2*b,a+b+c)
            seen,last={0},{0}
            n=0
            while last:
                last={(v+w)%(2*c) for v in last for w in moves}-seen
                seen |= last
                n+=1
            assert n<=2*c and len(seen)==2*c//gcd(2*c,*moves)
            assert all((p+c-a-b)%(2*c) in seen for p in (2**10,2**33,2**70))
            cases+=1
    return cases


def orders():
    n=4
    cases=0
    for mask in range(1<<(n*(n-1))):
        rel={(i,i) for i in range(n)}
        i=0
        for a,b in product(range(n),repeat=2):
            if a!=b:
                if mask>>i&1:
                    rel.add((a,b))
                i+=1
        if any((a,b) in rel and (b,c) in rel and (a,c) not in rel
               for a,b,c in product(range(n),repeat=3)):
            continue
        comp=lambda a,b:(a,b) in rel or (b,a) in rel
        if any(sum(not comp(a,b) for a,b in combinations(z,2))>=2
               for z in combinations(range(n),3)):
            continue
        if any(all((a,b) in rel for b in range(n)) for a in range(n)):
            continue
        src=[a for a in range(n) if not any((b,a) in rel and (a,b) not in rel
                                            for b in range(n))]
        assert len(src)==2 and all((a,b) in rel for a in src for b in range(n)
                                   if b not in src)
        cases+=1
    return cases


def activation(rng):
    cases=0
    for c in range(1,65):
        for _ in range(7):
            sums={0}
            for _ in range(2*c):
                while True:
                    p=rng.sample(range(1,300),rng.randint(2,5))
                    if gcd(*(v-p[0] for v in p)) in (1,2):
                        break
                sums={(u+v-p[0])%(2*c) for v in p for u in sums}
            assert set(range(0,2*c,2)) <= sums
            cases+=1
    return cases


if __name__=="__main__":
    assert __debug__
    rng=Random(20261229)
    print("exact walk and subset tests",walks(rng))
    print("auxiliary-name residue tests",helpers())
    print("four-role nonsingle-source preorders",orders())
    print("activation-menu reserve tests",activation(rng))
