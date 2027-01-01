"""Check every correction on small physical clock lists and sparse midpoint bills."""
from collections import Counter
from itertools import combinations,product
from random import Random

cnt=Counter()
rng=Random(38912)


def possible(d):
    return d<4 or d&(d-1)


def test(prices,edges):
    # Each gap first pays 2. Optional extra even steps, or one of 1 and 3.
    n=len(prices)
    x=[0]
    b=[0]
    options=[]
    for e in edges:
        move=2+(3 if b[-1]%2==0 else 1) if e else 2
        x.append(x[-1]+move)
        b.append(b[-1]+e)
        options.append([3,5] if e else [2])
    for i,j in combinations(range(n),2):
        if not prices[i] or not prices[j]:
            continue
        choices={sum(w) for w in product(*options[i:j])}
        a,u=b[i],b[j]
        if (u-a)%2==0:
            assert set(range(x[j]-x[i]-u+a,x[j]-x[i]+u-a+1,2))<=choices
        if any(not possible(prices[i]+prices[j]+d) for d in choices):
            return
    cnt["eligible clocks"]+=1
    for step in (64,128):
        words=[(x[i]+p,b[i],1) for i,p in enumerate(prices) if p]
        words.extend((x[i]+step-p,b[i],-1) for i,p in enumerate(prices) if p)
        assert len(set(z for z,_,_ in words))==len(words)
        for parity in (0,1):
            w=sorted(a for a in words if a[0]%2==parity)
            for (y,i,s),(z,j,t) in combinations(w,2):
                assert z-y>=abs(i-j)+2
                cnt["ordered image pairs"]+=1
            for l in range(len(w)):
                d=holes=0
                for r in range(l+1,len(w)):
                    y,i,s=w[r-1]
                    z,j,t=w[r]
                    d+=abs(i-j)
                    holes+=(z-y)//2-1
                    assert d<=2*holes
                    if z-y==2:
                        assert i==j
                        cnt["consecutive pairs"]+=1
                    cnt["variation intervals"]+=1


def sparse():
    # For each A and selected pairs of halves, compute the least per-entry
    # bad-partner count. A target of minimum size uses only complete pairs.
    for n in (2,4,8,16):
        for bits in range(1,1<<n):
            if n==16 and rng.randrange(24):
                continue
            a=[i for i in range(n) if bits>>i&1]
            sums=[[((x+y)%n)//2 for y in a if (x+y)%2==0] for x in a]
            for m in range(1<<(n//2)):
                if n==16 and rng.randrange(5):
                    continue
                total=2*m.bit_count()
                if total==n:
                    continue
                r=max(sum(not(m>>s&1) for s in row) for row in sums)
                assert 10*total*(n-total)>=11*len(a)*(n-total)-1100*r*n
                cnt["sparse bounds"]+=1
    # A rational recurrence with subtraction of direct rungs. The backward
    # coefficient 21/20 lies strictly below the actual characteristic root.
    for _ in range(10000):
        u,v,w=[rng.randint(0,800) for _ in range(3)]
        a,b=rng.randint(0,v),rng.randint(0,w)
        k=50
        if 20*(u+k)>=11*(v+w-a-b):
            # lambda=21/20 and theta=11/21
            assert 20*(21*u+11*v)+21*(11*(a+b)+20*k)>=21*(21*v+11*w)
            cnt["weighted steps"]+=1


if __name__=="__main__":
    for n in range(2,6):
        for choices in product((0,4,8,16),repeat=n):
            for edges in product((0,1),repeat=n-1):
                test(choices,edges)
    sparse()
    for x,y in sorted(cnt.items()):
        print(x,y)
