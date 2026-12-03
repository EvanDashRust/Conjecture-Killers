"""Search affine hyperplane covers of a punctured binary cube over three prime fields."""
from pathlib import Path
from itertools import product
import sys

def masks(p,n):
    out={}
    for v in product(range(p),repeat=n):
        vals=[0]
        for a in v:vals.extend((x+a)%p for x in vals[:])
        val=sum(1<<(i-1) for i in range(1,1<<n) if vals[i]==p-1)
        if val:out.setdefault(val,v)
    return out

def solve(n,primes):
    fam=[masks(p,n) for p in primes]
    k=(1<<n)-1
    # Permutations of the variables allow sorting the first field's coefficients.
    first={sum(1<<(i-1) for i in range(1,1<<n) if
               (1+sum(s[j] for j in range(n) if (i>>j)&1))%primes[0]==0):s
        for v in fam[0].values() if (s:=tuple(sorted(v)))}
    z=list(fam[2])
    contains=[sum(1<<j for j,a in enumerate(z) if (a>>i)&1) for i in range(k)]
    allz=(1<<len(z))-1
    full=(1<<k)-1
    print('variables',n,'assignments',len(first),len(fam[1]),len(z),flush=True)
    for a,v in first.items():
        for b,y in fam[1].items():
            missing=full&~(a|b); avail=allz
            while missing and avail:
                low=missing&-missing;missing-=low
                avail&=contains[low.bit_length()-1]
            if avail:
                out=v,y,fam[2][z[(avail&-avail).bit_length()-1]]
                assert all(any((1+sum(vec[j] for j in range(n) if (s>>j)&1))%p==0
                               for p,vec in zip(primes,out)) for s in range(1,1<<n))
                return out
    return None

if __name__=='__main__':
    if '--three' in sys.argv:
        for primes in ((3,5,7),(3,7,7),(5,7,7),(7,7,7)):
            ans=solve(5,primes)
            assert ans is None
            print(primes,'no five-variable cover',flush=True)
        witnesses=[2*(1+13*j+71*k) for k in range(2) for j in range(4) if j+k]
        assert all(any(x%p==0 for p in (3,5,7)) for x in witnesses)
        print('Four-variable witness length set:',sorted(witnesses))
    else:
        for n in map(int,sys.argv[1:]):print(n,solve(n,(3,5,7)),flush=True)
