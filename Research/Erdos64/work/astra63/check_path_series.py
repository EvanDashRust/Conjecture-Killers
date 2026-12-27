"""Finite graph controls for path_series.md."""
from collections import Counter
from itertools import combinations, product
from random import Random

assert __debug__
stats=Counter()
rng=Random(120309)
# GF(4) with X^2 = X+1
mul=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))


def pow2(a):
    return a>0 and a&(a-1)==0


def series(f,n):
    a=f[1:]
    inv=[1]+[0]*(n+1)
    c=[0]*(n+1)
    for k in range(1,n+2):
        for j in range(1,k+1):
            term=mul[a[j]][inv[k-j]]
            inv[k]^=term
            if k<=n and j%2:
                c[k]^=term
    h=[0]+[inv[j+1] for j in range(1,n+1)]
    return c,h


def subsets(s):
    t=s
    while True:
        yield t
        if t==0:break
        t=(t-1)&s


def catalogue(n,edges):
    m=len(edges)
    full=(1<<m)-1
    odd=[0]*(full+1)
    tips=[[] for _ in edges]
    for s in range(1,full+1):
        d=[0]*n
        label=list(range(n))
        for j,(x,y) in enumerate(edges):
            if s>>j&1:
                d[x]+=1
                d[y]+=1
                a,b=label[x],label[y]
                label=[b if k==a else k for k in label]
        odd[s]=sum(1<<i for i,v in enumerate(d) if v&1)
        if max(d)>2 or len({label[i] for i,v in enumerate(d) if v})!=1:
            continue
        for j in range(m):
            if s>>j&1:
                tips[j].append((s,s.bit_count()))
    return full,odd,tips


def check(n, edges, exhaustive=True, labelled=False):
    F,odd,tips = catalogue(n,edges)
    N=F+1
    def run(f):
        c,h=series(f,n)
        left=[1]+[0]*F
        right=[1]+[0]*F
        for s in range(1,N):
            for P,k in tips[(s&-s).bit_length()-1]:
                if s&P!=P or odd[P]&odd[s^P]:
                    continue
                if odd[P]:
                    left[s]^=mul[f[k]][left[s^P]]
                    right[s]^=mul[h[k]][right[s^P]]
                else:
                    right[s]^=mul[c[k]][right[s^P]]
        for s in (range(N) if exhaustive else [F]):
            val=0
            for used in subsets(s):
                if not odd[used]&odd[s]:
                    val^=right[used]
            assert val==left[s],(n,edges,s,f,c,h,val,left[s])
            stats["series evaluations"]+=1
            if left[s]>1:
                stats["nonbinary values"]+=1

    run([0]+[int(pow2(i)) for i in range(1,n+3)])
    run([0]+[int(pow2(i+1) or pow2(i+2)) for i in range(1,n+3)])
    run([0]+[int(i<=3) for i in range(1,n+3)])
    if n<=4:
        for choice in product(range(4),repeat=n):
            run([0,1,1]+list(choice))
    else:
        for _ in range(6):
            run([0,1,1]+[rng.randrange(4) for j in range(n)])

    if labelled:
        assert odd[F].bit_count()>=n-1
        dy=[1]+[0]*F
        poly=[{()}]+[set() for _ in range(F)]
        for s in range(1,N):
            for p,k in tips[(s&-s).bit_length()-1]:
                if s&p!=p:continue
                if not odd[p]:
                    if pow2(k):dy[s]^=dy[s^p]
                    continue
                if odd[s^p]&odd[p]:continue
                for i in range((k+1)//2):
                    if not pow2(k-2*i):
                        continue
                    for monomial in poly[s^p]:
                        e=tuple(sorted(monomial+(i,)))
                        poly[s].symmetric_difference_update({e})
                        stats["monomial updates"]+=1
        parity=sum(dy)%2
        expected={(0,)*(odd[F].bit_count()//2)} if parity else set()
        assert poly[F]==expected
        print("polynomial host n, m, monomials",n,len(edges),sorted(poly[F]))


def main():
    for n in range(2,6):
        check(n,list(combinations(range(n),2)),True,n%2==0)
    check(6,[(i,j) for i in range(3) for j in range(3,6)],True,True)
    check(7,[(0,i) for i in range(1,7)]+[(1,2),(3,4),(5,6)],True,False)
    check(7,[(0,2),(2,3),(1,2),(3,4),(0,3),(1,6),(2,6),(4,5),
             (0,5),(1,5),(3,6),(0,1)],False,False)
    check(9,[(0,x) for x in range(1,9)]+[(1,2),(2,3),(3,4),(4,1)],False,True)
    check(10,[(0,1),(0,4),(0,7),(1,2),(1,6),(2,5),(2,8),(3,4),
               (3,6),(3,7),(4,9),(5,8),(5,9),(6,9),(7,8)],False,True)
    print(sorted(stats.items()))
    print("OK")


if __name__=="__main__":
    main()
