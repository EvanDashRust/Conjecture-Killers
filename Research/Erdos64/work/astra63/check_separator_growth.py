"""Low-contact charges and small strict separators."""
from itertools import product, combinations
from collections import Counter


def charge():
    counts=Counter()
    for t in range(4):
        for mult in product(range(1,5),repeat=t):
            for other in range(5):
                d=sum(mult)+other
                if d<2:continue
                a=sum(max(1,max(0,3-d+i)-max(0,3-d)) for i in mult)
                assert a<=3
                counts[t]+=1
    print("Charges by touched components",sorted(counts.items()))


def make(k):
    r=k-1 if k%2 else k-2
    if r==4:
        edges=list(combinations(range(4),2))
    else:
        q=r//2
        edges=[(a+i,a+(i+1)%q) for a in [0,q] for i in range(q)]
        edges.extend((i,i+q) for i in range(q))
    if k%2==0:
        i,j=edges.pop()
        edges.extend([(i,r),(r,j)])
    graph=[]
    omitted={0} if k%2==0 else {0,len(edges)-1}
    for v,(i,j) in enumerate(edges):
        graph.extend([(i,k+v),(j,k+v)])
        if v not in omitted:graph.append((k-1,k+v))
    return graph


def verify(edges,k):
    n=1+max(max(e) for e in edges)
    N=[0]*n
    for i,j in edges:
        assert i!=j and not N[i]>>j&1
        N[i]|=1<<j;N[j]|=1<<i
    debt=[max(0,3-x.bit_count()) for x in N]
    assert max(debt)==1 and sum(debt)==2
    full=(1<<n)-1
    for x in range(1,full):
        cost=0;bits=x
        while bits and cost<3:
            y=bits&-bits;bits-=y
            cost+=max(0,3-(N[y.bit_length()-1]&x).bit_count())
        assert cost>=3,(k,x)
    rest=full^((1<<k)-1)
    p=0
    while rest:
        q=rest&-rest
        while True:
            r=q
            for j in range(n):
                if q>>j&1:r|=N[j]&rest
            if q==r:break
            q=r
        rest^=q;p+=1
    assert p==(3*k-3)//2
    print("k n parts subsets",k,n,p,full-1)


def expand(edges,w):
    # Use a triangle as a small three-port test, regardless of dyadics.
    x=1+max(max(e) for e in edges)
    verts=[w,x,x+1]
    cut=[i+j-w for i,j in edges if w in (i,j)]
    assert len(cut) in (2,3)
    return [(a,b) for a,b in edges if w not in (a,b)]+list(combinations(verts,2))+list(zip(verts,cut))


if __name__=="__main__":
    charge()
    for k in range(5,10):
        verify(make(k),k)
    for k in (5,6):
        e=make(k)
        for i in (k,k+1):e=expand(e,i)
        verify(e,k)
