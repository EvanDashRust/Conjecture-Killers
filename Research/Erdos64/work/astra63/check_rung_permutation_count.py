"""Small controls for the common-ranking encoding and numerical inequalities."""
from itertools import permutations,combinations
from collections import Counter
from math import factorial,comb
from random import Random


def encode(rows,p):
    edges=sorted(set(tuple(sorted((u,v))) for row in rows for u,v in combinations(row,2)))
    signatures={}
    words=set()
    for order in permutations(range(p)):
        r={v:i for i,v in enumerate(order)}
        orientation=tuple(r[u]<r[v] for u,v in edges)
        degrees=[0]*p
        for (u,v),forward in zip(edges,orientation):
            degrees[v if forward else u]+=1
        key=tuple(degrees)
        assert key not in signatures or signatures[key]==orientation
        signatures[key]=orientation
        words.add(tuple(tuple(sorted(row,key=lambda t:r[t])) for row in rows))
    assert len(signatures)==len(words)
    B=max(max((len(s) for s in rows),default=0),max((sum(a in row for row in rows) for a in range(p)),default=0))
    assert len(words)<=(1+B*B)**p
    return len(words)


def main():
    rng=Random(7438)
    tests=0;cases=0
    for p in range(2,8):
        for _ in range(12):
            rows=[rng.sample(range(p),rng.randrange(0,p+1)) for _ in range(p)]
            tests+=encode(rows,p)
            cases+=1
    print("Simultaneous column graphs",cases,"orientations",tests)
    for d in range(1,9):
        assert sum(all(c[j-1]<c[j] for j in range(1,c.index(d-1)+1)) and
                   all(c[j-1]>c[j] for j in range(c.index(d-1)+1,d))
                   for c in permutations(range(d)))==2**(d-1)
    print("Single-row shapes checked through eight positions")
    cases=0
    for n in range(4,151):
        for m in range(1,n//4+1):
            B=n//(2*m)
            p=(n+B-1)//B
            assert p<=5*m and p*B<=2*n
            g=n-B*m
            assert 2*g>=n
            assert (2*p*B)**g*p**g*(1+B*B)**p<=(2**16*m)**g*factorial(g)
            cases+=1
    print("Numerical block estimates",cases)
    print("No probabilities about a prescribed individual order inferred")


if __name__=="__main__":main()
