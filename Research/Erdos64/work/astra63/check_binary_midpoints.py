"""Standalone finite arithmetic checks for binary_midpoints.md.

Tests do not invoke asymptotic inputs or infer any tree from a graph.
"""
from cmath import exp, pi
from random import Random

def triples(pos, n):
    cnt=[sum(1 for a in pos if (2*z-a)%n in pos) for z in range(n)]
    ct=sum(cnt[z] for z in pos)
    even=sum(1 for x in pos if x%2==0); odd=len(pos)-even
    assert sum(cnt)==2*(even**2+odd**2)
    assert ct<=len(pos)**2
    return ct,sum(cnt)-ct

def exhaustive():
    count=0
    for n in (2,4,8,16):
        for mask in range(1<<n):
            pos={k for k in range(n) if (mask>>k)&1}
            got,miss=triples(pos,n)
            if not miss:
                assert len(pos) in (0,n)
            count+=1
    print("Cyclic binary sets checked, orders 2 through 16:",count)

def fourier():
    rnd=Random(622)
    count=0
    for n in (4,8,16,32,64):
        w=[exp(-2j*pi*t/n) for t in range(n)]
        for _ in range(200):
            pos={x for x in range(n) if rnd.random()<.43}
            got,_=triples(pos,n)
            f=[sum(w[(a*k)%n] for a in pos)/n for k in range(n)]
            val=sum(f[k]**2*f[(-2*k)%n] for k in range(n))
            assert abs(val-got/n**2)<1e-9
            assert abs(sum(abs(c)**2 for c in f)-len(pos)/n)<1e-9
            count+=1
    print("Cyclic Fourier identities:",count)

def transfer():
    count=0
    for D in (4,8,16,32,64):
        for a in range(D):
            for b in range(a%2,D,2):
                roots={(a+b)//2,((a+b+D)//2)%D}
                assert len(roots)==2
                assert roots=={z for z in range(D) if (2*z-a-b)%D==0}
                count+=1
    print("Transfer to both cyclic midpoint solutions:", count)

def mixed():
    rng=Random(622)
    totals=[0,0,0,0]
    for _ in range(1000):
        R=rng.choice((16,32,64,128))
        r=rng.randrange(2)
        a=rng.randrange(4*R,5*R)
        b=rng.randrange(4*R+a%2,5*R,2)
        for p,q in ((1,2),(1,1),(2,2)):
            opts={0,p,q,p+q}
            if 2 not in opts: continue
            for j in (0,1):
                x=2*a+r
                y=2*b+r
                F=2*(a-R)+r+j
                assert x+(x+2*j)-2*F==4*R and 2*j in opts
                F=2*((a+b)//2-2*R)+r+j
                assert x+(y+2*j)-2*F==8*R and 2*j in opts
                totals[0]+=2
        # Check the low/high target normalization at an actual origin.
        for p in (1,4,8,16):
            F=2*a+r-p
            assert ((F-r)//2)==(a-(p+1)//2)
            assert (F-p-r)//2==a-p
            totals[1]+=1
        m=rng.randrange(500,10000)
        W=rng.randrange(200,3000)
        u=rng.randrange(m-40)
        D=1<<(u+W-1).bit_length()
        x=max(0,D-u-2*W)
        assert 0<=x<=m and W<=D-u-x<=2*W
        for y in range(u,min(m-38,u+W//10+1)):
            window=[d//2 for d in range(D-x-y-39,D-x-y+1) if not d%2]
            assert len(window)>=19
            for d in window:
                assert 1<=d<=W and y<=D-x-2*d<=y+39
            totals[2]+=1; totals[3]+=len(window)
    print("Self and paired shifts, normalizations, reflection windows and distances:",totals)

if __name__=="__main__":
    exhaustive()
    fourier()
    transfer()
    mixed()
    print("PASS")
