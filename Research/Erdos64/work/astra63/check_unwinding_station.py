"""Unit checks for the nested-prefix and paired-power argument."""
from itertools import combinations, product

def cost(B,chain):
    x=0
    direction=1
    t=0
    for left,right in chain:
        y=right if direction==1 else left
        assert (y-x)*direction>0
        t+=abs(y-x)
        direction*=-1
        x=y
    return t+abs(B-x)

def gain_controls():
    n=0
    for b in range(1,9):
        for m in range(1,min(b+1,6)):
            for a in combinations(range(b),m):
                for c in combinations(range(b+1,13),m):
                    chain=list(zip(a,reversed(c)))
                    gains=[2*(chain[j][1]-chain[j+1][0]) for j in range(0,m-1,2)]
                    assert all(u>v>0 for u,v in zip(gains,gains[1:]))
                    original=cost(b,chain)
                    assert original==b+sum(gains)+(m%2)*2*(chain[-1][1]-b)
                    for bits in product((0,1),repeat=len(gains)):
                        new=[p for i,p in enumerate(chain) if i//2==len(gains) or not bits[i//2]]
                        assert original-cost(b,new)==sum(v*w for v,w in zip(gains,bits))
                        n+=1
    return n

def correction():
    n=0
    for J in range(1,34):
        Q=1<<(3*J+14)
        for j in range(1,J+1):
            u=j
            while u%2==0:u//=2
            r=1
            while (2**r-1)%u:r+=1
            assert r<=J
            P=2*Q//(1<<r)
            limit=Q//(1<<(J+4))
            for d in (j,2*j,limit//j*j):
                S=2*Q+d-P
                a=(S//2)//j*j
                b=S-a
                assert a%j==b%j==0
                assert min(a,b)>=Q//(1<<(J+6))
                assert max(a,b)<=Q-Q//(1<<(J+6))
                assert 2*Q-a-b+d==P and P&(P-1)==0
                n+=1
    return n

if __name__=="__main__":
    print("nested prefix deletions:",gain_controls())
    print("paired power and congruence tests:",correction())
