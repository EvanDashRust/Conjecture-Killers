"""Integer checks for remote trimming, survival rows, weights and suffix cuts.

No graph search or verification of asymptotic hypotheses is implied.
"""
from collections import Counter
from itertools import combinations,product
from random import Random


def debt(A,b):
    # Twice the maximum suffix shortfall through b.
    s=d=0
    for x in range(b,0,-1):
        s+=1-2*(x in A)
        d=max(d,s)
    return d


def cuts():
    total=wrong=tight=empty=0
    for a,b in product(range(1,7),repeat=2):
        aa=[{j+1 for j in range(a) if (w>>j)&1} for w in range(1<<a)]
        bb=[{j+1 for j in range(b) if (w>>j)&1} for w in range(1<<b)]
        for A,B in product(aa,bb):
            d,e=debt(A,a),debt(B,b)
            for t in range(max(a,b)+1,a+b+1):
                if any(t-x in B for x in A):
                    continue
                h=t-1-b
                assert debt(A,h)<=d+e
                assert debt(B,t-1-a)<=d+e
                total+=1
                tight+=int(d==e>0 and debt(A,h)==2*d)
                empty+=h==0
                # Test why one should not just round to loss D after a cut.
                wrong+=int(debt(A,h)>max(d,e))
    assert wrong and tight and empty
    print("All two-set cuts",total,"loss increases",wrong,
          "double loss tight",tight,"empty residual",empty,flush=True)


def license(Q,w,heights):
    assert all(x>=Q+2*w and x<=2*Q-1-w for x in heights)


def remote():
    c=Counter()
    for P in [128,256,512,1024]:
        for r in range(1,P//16+1):
            for v in range((r+1)//2,r+1):
                for b in [P,P+1,5*P//4-1,5*P//4]:
                    T=2*P-v
                    assert b<T and 5*P//4<T<=P+b
                    license(P//2,r/2,[T-1-b])
                    c["lower"]+=1
        for v in range(1,P//16+1):
            for h in range((v+1)//2):
                for a in range(3*P//2,2*P-h+1):
                    T=4*P-v
                    b=min(a,T-1-(2*P-h))
                    assert max(a,2*P-h)<T
                    assert b>=3*P//2
                    license(P,v/2,[b])
                    c["upper"]+=1
                    c["strict"]+=int(b<a)
    rng=Random(209264)
    for j in range(8000):
        P=1<<rng.randrange(8,17)
        x,y=0,rng.randint(1,P//16)
        h=rng.randrange(y)
        k=rng.randrange(y-h)
        L=y-h-k
        z=rng.randint(-P//16+y,P//16)
        r=max(abs(x-z)-h,abs(y-z)-k)
        assert 2*r>=L and r>0
        a=rng.randint(3*P//2,2*P)
        b=min(a,2*P-r-1)
        assert b>=3*P//2
        license(P,r,[b])
        c["two_guards"]+=1
    print("Remote witness placements",dict(sorted(c.items())),flush=True)


def weights():
    # Integer numerators for the two cubic ramp functions.
    c=Counter()
    for n in [64,96,128,192,256]:
        for w,l in [(n//4,n//4),(n//8,5*n//8)]:
            def f(x):
                t=max(0,min(x-l,2*n-l-x,w))
                return t*t*(3*w-2*t)
            for S in [2,4,8,16,32]:
                for x in range(-S,2*n+1):
                    for a in range(1,S+1):
                        dx=f(x+a)-f(x)+f(x+S-a)-f(x+S)
                        # sup of the second derivative on each cubic piece.
                        b=6*w*a*S
                        assert abs(dx)<=b
                        c["pairs"]+=1
                        c["exact_cancel"]+=int(dx==0)
                        c["sign_change"]+=int(dx<0)
            for x in range(2*n+1):
                assert abs(f(x+1)+f(x-1)-2*f(x))<=6*w
            for v in [0,2,6,10]:
                if v>=n//8:
                    continue
                for x in range(2*n):
                    if w==n//8 and f(x+v)>0:
                        assert n//2<=x<=3*n//2
                    if w==n//8 and 7*n//8<=x<=9*n//8:
                        assert f(x+v)==w**3
                    c["placements"]+=1
    print("Integer smooth-weight checks",dict(sorted(c.items())),flush=True)


def survival():
    c=Counter()
    for m in range(32,4097):
        R=m//32
        Q=1<<(m-1).bit_length()
        h=Q-m
        kept=[]
        for r in range(1,R+1):
            if 2*r<h:
                a=Q//2-r
                assert 1<=2*a-m<=a<=m and m-a>=r
                if h<=2*R:
                    assert m-a>=R
                c["lower"]+=1
            elif r>=2*h:
                a=Q-r
                assert 1<=2*a-m<=a<=m and 2*(m-a)>=r
                c["upper"]+=1
            else:
                kept.append(r)
                c["retained"]+=1
        if kept:
            u=max(kept)-min(kept)
            assert 4*u<=3*R and 2*u<=3*h
            c["contractions"]+=1
    # Check doubly empty charges and the midpoint incidence count.
    rng=Random(205334)
    for _ in range(3000):
        m=rng.randrange(44,400)
        A={x for x in range(1,m+1) if rng.randrange(2)}
        pts=sorted(rng.sample(range((3*m+3)//4,7*m//8+1),5))
        d=debt(A,m)
        incidences=Counter()
        for a in pts:
            hits=sum(x in A and 2*a-x in A for x in range(2*a-m,m+1))
            holes=sum(x not in A and 2*a-x not in A for x in range(2*a-m,m+1))
            assert holes<=hits+d
            c["reflections"]+=1
        for i,j,k in combinations(pts,3):
            w=(i+j-k,j+k-i,k+i-j)
            assert min(w)>=1 and max(w)<=m
            a,b=next((a,b) for a,b in combinations(w,2) if (a in A)==(b in A))
            assert (a+b)//2 in pts
            incidences[((a+b)//2,abs(a-b)//2)]+=1
            c["triples"]+=1
        assert max(incidences.values())<=2*len(pts)
    print("Nested reflection licenses",dict(sorted(c.items())),flush=True)


def frontier():
    # A postorder antichain at a requested cutoff. Children combine additively
    # on one chosen route. Optional alternatives are genuine set unions here.
    rng=Random(6571232)
    c=Counter()
    class N:
        def __init__(self,depth):
            self.sons=[N(depth-1) for _ in range(rng.randrange(1,4))] if depth else []
            self.u=rng.randint(1,4)
            self.A={self.u}
            for child in self.sons:
                self.A={a+b for a in self.A for b in child.A}
            self.p=max(self.A)
            for _ in range(3):
                self.A.add(rng.randint(1,self.p))
        def order(self):
            for child in self.sons:
                yield from child.order()
            yield self
    for _ in range(400):
        root=N(rng.randint(2,4))
        P=root.p
        marks=[]
        for a in range(0,P+1):
            s=0
            active=set()
            for v in root.order():
                if v.p<=4:
                    continue
                children={z for z in v.sons if z.p>4}
                assert children<=active
                ds=v.p-sum(z.p for z in children)
                assert 1<=ds<=16
                if s+ds>P-a:
                    break
                s+=ds
                active.difference_update(children)
                active.add(v)
            assert a<=P-s<=a+16
            terms=sorted(active,key=lambda v:(v.p,sorted(v.A)))
            T={P-s}
            target=P-s
            for v in terms:
                target+=min(v.A)
                T={x+y for x in T for y in v.A}
            assert T<=root.A and min(T)==target and max(T)==P
            assert len(T)-1>=sum(len(v.A)-1 for v in terms)
            t=rng.randrange(P-a+1)
            if target>a+t:
                c["stopped"]+=1
                continue
            left=a+t-target
            W={P-s}
            gain=cost=0
            for v in terms:
                e=min(v.p-min(v.A),left)
                left-=e
                upper=min(v.A)+e
                B={z for z in v.A if z<=upper}
                gain+=len(B)-1
                cost+=upper
                W={x+y for x in W for y in B}
            assert not left and cost<=t and min(W)>=a and max(W)<=a+t
            assert len(W)>=gain+1 and W<=root.A
            c["cuts"]+=1
            c["multi"]+=int(len(active)>1)
    print("Synthetic maximizing trees",dict(sorted(c.items())),flush=True)


if __name__=="__main__":
    assert __debug__
    cuts()
    remote()
    weights()
    survival()
    frontier()
