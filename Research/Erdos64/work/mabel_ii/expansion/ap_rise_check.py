"""Check laminar menu caps, distinct tips and expenditure on disjoint spans."""
from itertools import combinations, product
from random import Random
from collections import Counter

rng=Random(641261)
stats=Counter()


def choices(a,b,depth):
    if b-a<2 or not depth:return []
    i=rng.randrange(a,b-1)
    j=rng.randrange(i+2,b+1)
    k=rng.randrange(i+1,j+1)
    children=choices(i+1,k,depth-1)+choices(k,j,depth-1)
    return [(i,j,rng.randrange(1,17),children)]


def prices(data):
    a,b,p,child=data
    rest=b-a-sum(y-x for x,y,_,_ in child)
    menus=[prices(z) for z in child]
    A={rest+sum(r) for r in product(*(l[0] for l in menus))}
    new=p not in A
    B=A|{p}
    assert len(B)-1>=new+sum(len(r[0])-1 for r in menus)
    ma=max(B)
    assert ma==max(p,rest+sum(l[1] for l in menus))
    return B,ma,new+sum(l[2] for l in menus),max(p,sum(l[3] for l in menus))


def systems():
    for _ in range(2600):
        n=rng.randrange(20,200)
        div=sorted({0,n,*[rng.randrange(n+1) for i in range(5)]})
        forest=[u for i,j in zip(div,div[1:]) for u in choices(i,j,9)]
        W=sum(prices(u)[3] for u in forest)
        vals=[]
        def descend(u):
            vals.append(u)
            for v in u[3]:descend(v)
        for u in forest:descend(u)
        for a,b,p,ch in vals:
            stats["longer than span"]+=p>b-a
        H=64
        cap=[u for u in vals if prices(u)[1]>H]
        leaves=[u for u in cap if all(v not in cap for v in u[3])]
        assert len(leaves)*H<=n+W
        roots=[u for u in vals if u not in cap and
               not any(u in v[3] and v not in cap for v in vals)]
        assert sum(prices(u)[1] for u in roots)<=n+W
        for u in roots:
            A,M,count,w=prices(u)
            assert count<=len(A)-1
            if len(A)>1:
                gap=min(j-i for i,j in zip(sorted(A),sorted(A)[1:]))
                assert gap*count<=M
            stats["maximal small nodes"]+=1
        stats["large antichain leaves"]+=len(leaves)
        stats["laminar lists"]+=1


def versions():
    for a,b,c,d in combinations(range(15),4):
        for p,q in product([1,4,8,32],repeat=2):
            u=c-a-p
            v=d-b-q
            w=(b-a)+(d-c)-p-q
            assert w-v+u==2*(b-a-p)
            stats["reversal identities"]+=1
    for size in range(2,200):
        slots=list(range(size))
        rng.shuffle(slots)
        pairs=[(i,j) for i,j in enumerate(slots) if i!=j]
        residual=pairs[:]
        while residual:
            colors=[rng.randrange(2) for i in range(size)]
            users=[(i,j) for i,j in residual if colors[i] and not colors[j]]
            if 4*len(users)<len(residual):continue
            # Test a nonzero allowance at every step.
            paid={j for i,j in users[:(len(users)+1)//2]}
            old=len(residual)
            residual=[(i,j) for i,j in residual if j not in paid]
            assert 8*len(residual)<=7*old
            stats["coloring reductions"]+=1


if __name__=="__main__":
    systems()
    versions()
    for k in sorted(stats):print(k,stats[k])
