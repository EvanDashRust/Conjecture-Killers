"""Small order/geometry controls. No test here proves asymptotic claims."""
from itertools import product,combinations
from collections import Counter
from random import Random

rng=Random(688)
assert __debug__


def sign(a,b):
    k=(a[0]-b[0])*(a[1]-b[1])
    return (k>0)-(k<0)


def square_or_star(U):
    for a in U:
        if any(abs(a[0]-b[0])+abs(a[1]-b[1])==2 for b in U if a!=b):
            return True
        s={sign(a,b) for b in U}
        if 1 in s and -1 in s:return True
    return False


def rectangles():
    hist=Counter()
    for p in range(1,5):
        for q in range(1,5):
            grid=list(product(range(p),range(q)))
            for c in range(1<<len(grid)):
                U={e for j,e in enumerate(grid) if (c>>j)&1}
                if not (set(range(1,p-1))<={x for x,y in U} and
                        set(range(1,q-1))<={y for x,y in U}):
                    continue
                if square_or_star(U):continue
                ordered=not any(sign(a,b)<0 for a,b in combinations(U,2))
                if ordered:
                    chain=sorted(U)
                    for a,b,c in zip(chain,chain[1:],chain[2:]):
                        assert c[0]-a[0]+c[1]-a[1]>=3
                hist[p+q,ordered]+=1
    return sorted(hist.items())


def minimal_cover(points):
    graph=set(points)
    for a,b in list(graph):
        if (any(x==a and y!=b for x,y in graph) and
                any(y==b and x!=a for x,y in graph)):
            graph.remove((a,b))
    return graph


def ordinary_anchor():
    total=0
    for _ in range(3000):
        n=rng.randrange(3,15)
        Q=sorted(minimal_cover([(i,rng.randrange(n)) for i in range(n)]+
                               [(rng.randrange(n),i) for i in range(n)]))
        for a in Q:
            assert min(sum(x==a[0] for x,y in Q),sum(y==a[1] for x,y in Q))==1
        V=[a for a in Q if all(sign(a,b)>=0 for b in Q)]
        U=[a for a in Q if a not in V]
        for (x,y),(s,t) in zip(V,V[1:]):
            assert x<=s and y<=t
            for j in range(x+1,s):
                assert any(u==j and y<=v<=t for u,v in U)
            for j in range(y+1,t):
                assert any(v==j and x<=u<=s for u,v in U)
            total+=1
    return total



def sign_transitions():
    total=0
    for _ in range(5000):
        n=rng.randrange(3,25)
        P=iter(sorted(rng.choices(range(17),k=n)))
        Q=iter(sorted(rng.choices(range(17),k=n),reverse=True))
        S=[rng.choice([1,-1]) for _ in range(n)]
        y=[next(P) if e==1 else next(Q) for e in S]
        for off in (0,1):
            gaps=[];ties=[]
            for j in range(off,n-1,2):
                if S[j]==S[j+1]:continue
                a,b=y[j:j+2] if S[j]==1 else y[j:j+2][::-1]
                if a==b:ties.append(a)
                else:gaps.append((a,b))
            assert len(set(ties))<=1
            for z in (1,-1):
                take=[sorted([a,b]) for a,b in gaps if (b-a)*z>0]
                assert not take or max(a for a,b in take)<min(b for a,b in take)
            total+=len(gaps)
    return total


def diagonal():
    # Positive broken orientation if repeated witnesses were artificially
    # required to have disjoint target tips, even in separate tests.
    E=[(0,0),(1,1),(2,0)]
    assert sign(E[1],E[0])==1 and sign(E[1],E[2])==-1
    assert E[0][1]==E[2][1]
    # Opposing pair whose own contacts are distinct, with sharing only in unused order.
    for a,b in [(0,1),(1,2)]: assert E[a][0]!=E[b][0] and E[a][1]!=E[b][1]
    print("common-target witnesses in separate uses OK")


if __name__=="__main__":
    print("unit rectangles through 4x4 by order and weak positive order")
    print(rectangles())
    print("ordinary anchor gaps",ordinary_anchor())
    print("strict opposite-sign transitions",sign_transitions())
    diagonal()
    print("OK. No asymptotic assertion checked computationally.")
