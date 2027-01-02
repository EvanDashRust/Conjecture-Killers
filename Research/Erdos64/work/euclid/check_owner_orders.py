"""Independent reconnection and two-row tests for OwnerOrders."""
from itertools import combinations,permutations,product


def permitted(order):
    mate={}
    for role in (0,1):
        for i,j in combinations(range(4),2):
            if order[i][role]==order[j][role]:
                mate[2*i+role]=2*j+role
                mate[2*j+role]=2*i+role
    assert len(mate)==8
    at=0
    reached=set()
    while at not in reached:
        reached.add(at)
        w=mate[at]
        reached.add(w)
        at=(w+1 if w%2 else w-1)%8
    return len(reached)<8


if __name__=="__main__":
    rows=range(2)
    A=list(product(rows,range(2)))
    ok=["".join(str(A.index(a)) for a in p) for p in permutations(A) if permitted(p)]
    nested=[s for s in ok if s.index("0")<s.index("1") and s.index("2")<s.index("3")]
    assert nested==["0231","2013"]
    n=0
    for order in permutations(product(rows,range(3))):
        if all(permitted([e for e in order if e[1]!=k]) for k in range(3)):
            a,b=([x for v,x in order if v==i] for i in rows)
            assert a!=b
            n+=1
    assert len(ok)==8 and n==36
    print(ok,nested,n)
    for p in [2,3,5,7,11,17]:
        lines=[{(x,(a*x+b)%p) for x in range(p)} for a,b in product(range(p),repeat=2)]
        assert all(len(L&M)<=1 for L,M in combinations(lines,2))
        print(p,2*p*p,sum(map(len,lines)))
