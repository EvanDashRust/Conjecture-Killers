"""Exact binary coefficient and support checks for rung_cube_identity.md."""
from itertools import combinations
from random import Random


def rank(rows):
    piv={}
    for x in rows:
        while x:
            b=x&-x
            if b in piv:x^=piv[b]
            else:
                piv[b]=x
                break
    return len(piv)


def all_checks(A,rng,counts):
    n=len(A)
    V=range(1<<n)
    image=[sum(((r&s).bit_count()&1)<<j for j,r in enumerate(A)) for s in V]
    cones=[]
    for s in V:
        w=image[s]&~s
        b=0;u=s
        while True:
            b|=1<<(w|u)
            if not u:break
            u=(u-1)&s
        cones.append(b)
    assert rank(cones)==1<<n
    def choices(s,t):
        return rank([(A[j]&s)^((image[s]^t)&(1<<j))
                     for j in range(n) if s>>j&1])==s.bit_count()
    for t in (V if n<=5 else [0,(1<<n)-1]+[rng.randrange(1<<n) for _ in range(3)]):
        family=[s for s in V if choices(s,t)]
        total=0
        for s in family:total^=cones[s]
        assert total==1<<t
        seen={0};q=[0]
        while q:
            x=q.pop()
            for s in family:
                if s not in seen and cones[x]&cones[s]:
                    seen.add(s)
                    q.append(s)
        assert set(family)==seen
        if t==(1<<n)-1:
            weights=[rng.randrange(9) for _ in range(n)]
            w=lambda s:sum(c for j,c in enumerate(weights) if s>>j&1)
            m=max(map(w,family))
            assert rank(s for s in V if w(s|image[s])<=2*m)==n
            counts[1]+=1
        counts[0]+=1


def prefix_check(P,Q):
    n=len(P)
    A=[sum((1<<j) for j in P if (P.index(j)-P.index(i))*(Q.index(j)-Q.index(i))<0)
       for i in P]
    sizes=list(range(1<<n))
    image=[sum(((r&s).bit_count()&1)<<j for j,r in enumerate(A)) for s in sizes]
    def coeff(s,t):
        return rank([(A[j]&s)^((image[s]^t)&(1<<j))
                     for j in P if s>>j&1])==s.bit_count()
    def before(order,i):
        return sum(1<<j for j in order[:order.index(i)])
    count=0
    for top,bot in ((P,Q),(Q,P)):
        for i in P:
            u,v=before(top,i),before(bot,i)
            for s in sizes:
                old,new=coeff(s,u),coeff(s,u^(1<<i))
                diff=(s>>i&1) and coeff(s^(1<<i),v)
                assert old^new==bool(diff)
                count+=1
    return count


def main():
    counts=[0,0]
    rng=Random(612391)
    for n in range(1,9):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)) if n<=5 else (rng.getrandbits(len(pairs)) for _ in range(50)):
            A=[0]*n
            for i,(u,v) in enumerate(pairs):
                if mask>>i&1:
                    A[u]|=1<<v
                    A[v]|=1<<u
            all_checks(A,rng,counts)
    print("All targets through order five, selected targets at orders six to eight")
    print("Subcube symmetric differences and connected supports tested",counts[0])
    print("Weighted span checks",counts[1])
    total=0
    for n in range(2,9):
        for _ in range(8):
            P=list(range(n))
            Q=P.copy()
            rng.shuffle(Q)
            total+=prefix_check(P,Q)
    print("Prefix recurrences in both directions",total)
    print("No asymptotic lower bound asserted")


if __name__=="__main__":main()
