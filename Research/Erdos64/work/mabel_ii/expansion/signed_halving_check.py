"""Sumset translation growth, selected supports, and exact gcd certificates."""
from itertools import combinations
from math import ceil, gcd, log2
from random import Random
from collections import Counter

C=Counter()
rng=Random(64915)


def plus(A,B):
    return {a+b for a in A for b in B}


def delta(A):
    return {a-b for a in A for b in A}


def height(A,t):
    S={0}
    for _ in range(t):
        S=plus(S,A)
    return S


def exhaustive():
    for M in range(1,14):
        for mask in range(1<<(M-1)):
            A={0,M}|{j for j in range(1,M) if (mask>>(j-1))&1}
            d=gcd(*A)
            bound=2+ceil(6*M/(len(A)-1))
            E=delta(A)
            S={0}
            for j in range(bound):
                S=plus(S,E)
                if d in S:
                    break
            assert d in S
            C['gcd reached by differences']+=1
            if M>9:
                continue
            for t in range(1,5):
                V=height(E,t)
                for g in range(1,4):
                    if not set(range(1,g+1))&V:
                        continue
                    for j in range(g+1,10):
                        S={j*x for x in range(7)}
                        assert min(x for x in delta(S) if x>0)>g
                        assert t*(len(plus(S,A))-len(S))>=len(S)
                        C['translation inequalities']+=1


def contacts():
    for _ in range(1000):
        n=rng.randint(5,24)
        g=rng.randint(1,4)
        t=rng.randint(2,12)
        menus=[]
        for _ in range(n):
            u=rng.choice([g+1,2*(g+1),rng.randint(1,30)])
            menus.append({u*a for a in rng.sample(range(8),3)})
        conflict={(a,b) for a,b in combinations(range(n),2) if rng.randrange(9)==0}
        N=ceil(20*t*log2(2+t*max(map(max,menus))))
        selected=[]
        ways={0:()}
        compatible=lambda i,j:tuple(sorted([i,j])) not in conflict
        while True:
            S=set(ways)
            if any(x<=g and x>0 for x in delta(S)):
                x,y=next((x,y) for x in sorted(S) for y in sorted(S) if 0<x-y<=g)
                for z in (x,y):
                    assert len(ways[z])==len(selected)
                    assert sum(ways[z])==z
                    assert all(v in menus[i] for i,v in zip(selected,ways[z]))
                C['small step on one compatible list']+=1
                break
            free=[i for i in range(n) if i not in selected and all(compatible(i,j) for j in selected)]
            nxt=next((i for i in free if t*len(plus(S,menus[i]))>=(t+1)*len(S)),None)
            if nxt is None:
                E=set().union(*(delta(menus[i]) for i in free))
                if E:
                    assert not height(E,t)&set(range(1,g+1))
                    C['stopped unions, allowing conflicts and repeats']+=1
                break
            selected.append(nxt)
            assert len(selected)<N
            assert all(compatible(i,j) for i,j in combinations(selected,2))
            ways={x+y:w+(y,) for x,w in ways.items() for y in menus[nxt]}


if __name__=='__main__':
    exhaustive()
    contacts()
    assert C['stopped unions, allowing conflicts and repeats']>30
    for k in sorted(C):
        print(k,C[k])
