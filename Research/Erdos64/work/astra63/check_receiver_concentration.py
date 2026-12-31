"""The three displaced-rank layouts with repetitions."""
from random import Random
from itertools import product


def exercise(counts, price, rng):
    n=sum(counts)
    P=[("P",i) for i in range(n+2)]
    Q=[("Q",j) for j in range(len(counts)+2)]
    Y=[list(range(sum(counts[:j])+1,sum(counts[:j+1])+1))
       for j in range(len(counts))]
    weights={}
    def edge(a,b,w):
        weights[frozenset((a,b))]=w
    for path in (P,Q):
        for u,v in zip(path,path[1:]):
            edge(u,v,rng.randrange(1,5))
    for j,group in enumerate(Y):
        for i in group:
            edge(P[i],Q[j+1],price)
    def bill(a,b):
        together=a+b
        assert len(set(together))==len(together)
        assert a[0]==P[0] and b[0]==Q[0]
        assert {a[-1],b[-1]}=={P[-1],Q[-1]}
        return sum(weights[frozenset((u,v))] for c in (a,b)
                   for u,v in zip(c,c[1:]))
    edge(Q[0],Q[-1],rng.randrange(1,40))
    totals=set()
    choices=[u[1:]+[None] for u in Y]
    for alt in product(*choices):
        walk,k=[],0
        for j,i in enumerate(alt):
            if i is not None:
                walk+=P[k:Y[j][0]+1]+[Q[j+1]]
                k=i
        walk+=P[k:]
        totals.add(bill(walk,[Q[0],Q[-1]]))
    assert len(totals)>=1+sum(max(0,s-2) for s in counts)
    visits=0
    for swap in (False,True):
        top=[P[0],Q[-1] if swap else P[-1]]
        edge(*top,rng.randrange(1,40))
        q=len(Y)-int(swap)
        weight=1
        choices=[]
        for j in range(0,q-1,2):
            left,right=Y[j:j+2]
            if len(left)>=len(right):
                choices.append([(i,right[0]) for i in left])
            else:
                choices.append([(left[0],i) for i in right])
            weight+=len(choices[-1])-1
        sums=set()
        for alt in product(*choices):
            walk=[]
            for j,(a,b) in enumerate(alt):
                walk+=[Q[2*j],Q[2*j+1]]+P[a:b+1]
            walk+=Q[2*len(alt):q+1]
            walk+=([Q[q+1]]+P[Y[-1][0]:]) if swap else Q[q+1:]
            s=bill(top,walk)
            assert s==sum(weights[frozenset(e)] for path in (top[::-1],walk[::-1])
                          for e in zip(path,path[1:]))
            sums.add(s)
            visits+=1
        assert len(sums)>=weight
    return visits


def ranks(rng):
    for i in range(1000):
        sizes=[rng.randrange(1,30) for _ in range(256)]
        x=0
        n=sum(sizes)
        left,right=n//3,2*n//3
        m=0
        for s in sizes:
            if x+1>=left and x+s<=right:
                m+=s
            x+=s
        assert m>=right-left-2*max(sizes)
    print("central whole-group bounds",1000)


if __name__=='__main__':
    rng=Random(626362)
    total=0
    for i in range(1000):
        vals=[rng.randrange(1,5) for j in range(rng.randrange(2,7))]
        total+=exercise(vals,rng.randrange(1,30),rng)
    print("ordered groups",1000,"paired layouts",total)
    ranks(rng)
