"""Exact certificate on cells. The large integer construction is in the note."""
from itertools import product
b64='1000101010011111100001110000111111001110000111101000011000001101'
h64='2400042042012134213031243121024024000420420121342130312431210240'
tr=(3,1,8,2,3,14,12,15)
assert len(b64)==len(h64)==64

def solve(n):
    s=n//64
    b=[];h=[]
    for i in range(n):
        u,r=divmod(i,s)
        j=(u-(tr[r] if s>1 else 0))%64
        b.append(int(b64[j]))
        h.append(s<<int(h64[j]))
    F={((i+h[i])%n,b[i]) for i in range(n)}
    G={((i-h[i])%n,b[i]) for i in range(n)}
    assert len(F)==len(G)==n and not F&G
    assert F|G==set(product(range(n),range(2)))
    P={i for i in range(n) if (i,0) in F and (i,1) in F}
    N={i for i in range(n) if (i,0) in G and (i,1) in G}
    tested=0
    for i in range(n):
        for t in range(1,n+1):
            j=(i+t)%n
            if b[i]!=b[j]:continue
            d=t+h[i]+h[j]
            tested+=1
            assert d&(d-1)
            assert d%n!=0
    c=[sum((r-i)%n in N for i in P) for r in range(n)]
    print('n,full,empty,tested,sums,min reps:',n,len(P),len(N),tested,sum(z>0 for z in c),min(c))
    if n==512:
        assert min(c)>=1
        # For every doubled center, one favorable reflected subinterval
        # of length at least half a cell, before parity or buffering.
        for u in range(2*n):
            assert any((u-v)%(2*n)//2 in N and v//2 in P for v in range(2*n))
    return b,h,F,G

if __name__=='__main__':
    solve(64)
    b,h,F,G=solve(512)
    # Extra real-cell placement controls at a small scale, no checksum.
    n=512
    for H in (16,32):
        J=n*H
        f={x for x in range(J) if (x//H,x%2) in F}
        g=set(range(J))-f
        assert all((x+h[x//H]*H)%J in f and (x-h[x//H]*H)%J in g
                   for x in range(J) if x%2==b[x//H])
        print('period,forward sizes,backward sizes:',J,len(f),len(g))
    print('PASS primary pattern and full cells only')
