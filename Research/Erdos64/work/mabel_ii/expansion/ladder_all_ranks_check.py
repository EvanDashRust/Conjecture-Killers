"""Two-order checks and the displacement estimate in ladder_all_ranks.md."""
from collections import Counter
from itertools import permutations
from fractions import Fraction as F
from random import Random

cnt=Counter()
rng=Random(640049)


def displacement():
    for perm in permutations(range(8)):
        for i,j in enumerate(perm):
            if i==j:
                continue
            if i<j:
                A=[k for k in range(i+1,len(perm)) if perm[k]<j]
            else:
                A=[k for k in range(i) if perm[k]>j]
            assert len(A)>=abs(i-j)
            cnt["displaced tips"]+=1


def gaps():
    n=2700
    for u in range(30):
        d=rng.randint(3,12)
        perm=list(range(n))
        for j in range(0,n,d):
            p=perm[j:j+d]
            rng.shuffle(p)
            perm[j:j+d]=p
        for _ in range(200):
            i=rng.randrange(n-100*d-3)
            j=rng.randint(i+100*d+1,n-1)
            cross=i+4*d
            for side in (0,1):
                p=rng.randint(i-d-1,i+d+1)
                q=rng.randint(j-d-1,j+d+1)
                # Sufficient strict inequalities for both donor sides.
                assert max(p,perm[cross],cross)<i+7*d
                assert all(a>perm[cross] and a<q for a in perm[i+8*d:j-4*d])
                cnt["long jumps and opposite exits"]+=1


def exponents():
    for t in range(501,600):
        d=F(t,1000)
        v=d+(3-5*d)/8
        assert d+v<F(6,5)
        for _ in range(120):
            if v<F(1,2):
                break
            rho=d+v
            b=(1-1/rho+F(1,6))/2
            a=(F(1,6)-b)/2
            k=F(1,2)-a-b
            assert k>F(1,3) and rho*(1-b)<1
            assert k-b>0 and k>1-2*k
            nxt=4*rho/3-1+(3-5*d)/8
            assert nxt<v
            v=nxt
            cnt["decreasing diameter tests"]+=1
        assert v<F(1,2)


if __name__=="__main__":
    displacement()
    gaps()
    exponents()
    for k,v in sorted(cnt.items()):
        print(k,v)
