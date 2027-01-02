"""Finite controls for multi-path image and return counts."""
from random import Random
from itertools import product
from fractions import Fraction as F

rng=Random(406451)


def rot(s,t,n):
    return {i*n+(v+t)%n for i,v in (divmod(x,n) for x in s)}


def images():
    cnt=mixed=loss=0
    for _ in range(9000):
        n=rng.randrange(4,48)
        b=rng.randrange(1,7)
        m=n*b
        W,U=rng.choice([(1,4),(1,8),(2,8),(2,16),(4,32)])
        allv=set(range(m))
        size=rng.randrange(m//2+1)
        Lm=set(rng.sample(range(m),size))
        allow=allv-rot(Lm,W,n)-rot(Lm,2*W,n)
        if len(allow)<size:
            continue
        Lp=set(rng.sample(sorted(allow),size))
        Hm=set(rng.sample(range(m),rng.randrange(m//2+1)))
        allow=allv-rot(Hm,U,n)-rot(Hm,2*U,n)
        if len(allow)<len(Hm):
            continue
        Hp=set(rng.sample(sorted(allow),len(Hm)))
        l,h=len(Lm),len(Hm)
        err=0
        for v in [U,2*U]:
            A,B=rot(Lm,v,n),rot(Hm,v,n)
            err=max(err,*(len(x & y) for x in [Lp,A] for y in [Hp,B]))
            assert max(len(A-Lp),len(Lp-A))<=m-2*h-l+4*err
        assert l-3*(m-2*h-l+4*err)<=len(Lm&Lp)<=m-2*l
        assert 3*(h+l)<=2*m+6*err
        mixed+=int(bool(l and h))
        loss+=int(bool(err))
        cnt+=1
    return cnt,mixed,loss


def colors():
    count=0
    for n in range(1,8):
        for _ in range(60):
            # label -1 denotes a position not on any source rail
            edges={(i,j) for i in range(n) for j in range(-1,n) if i!=j and rng.randrange(3)}
            total=0
            for mask in range(1<<n):
                hits=sum(1 for i,j in edges if (mask>>i)&1 and (j<0 or not (mask>>j)&1))
                total+=hits
            assert 4*total>=len(edges)*(1<<n)
            count+=1
    return count


def repeats():
    cases=0
    for t in range(1,5):
        for seq in product(range(t),repeat=7):
            lab=set()
            steps=[]
            tmp={}
            for i,y in enumerate(seq):
                if y in lab:
                    continue
                if y in tmp:
                    steps.append((tmp[y],i))
                    tmp.clear()
                    lab.add(y)
                else:
                    tmp[y]=i
            assert sum(y not in lab for y in seq)<=(len(lab)+1)*(t+1)
            assert all(a<b and seq[a]==seq[b] for a,b in steps)
            assert all(b<c for (_,b),(c,_) in zip(steps,steps[1:]))
            cases+=1
    return cases


def margins():
    count=0
    for j in range(9,200):
        lam=F(1,j)
        threshold=F(1,2)-lam/4
        assert 2-lam-2*threshold==1-lam/2
        assert 1-threshold<1-lam/2
        assert F(1,8)+F(3,4)<1
        for b in range(1,25):
            alpha=F(1,b+1)
            theta=alpha/10
            assert theta+alpha/4<alpha
            assert 1-theta+theta/4<1-theta/2
            count+=1
    return count


def residues():
    count=0
    for d in range(1,151):
        odd=d
        while not odd%2:
            odd//=2
        for a in range(9,15):
            target=2**(a+1)
            B=2**22
            hits=[r for r in range(1,4*d+1) if (B*2**r-target)%d==0]
            assert len(hits)>=4 and hits[0]<=d
            assert all(v-u<=d for u,v in zip(hits,hits[1:]))
            assert (B*2**hits[0]-target)%odd==0
            count+=len(hits)
    return count


if __name__=="__main__":
    print("paired image tests, mixed, with error",*images())
    print("rail partitions",colors())
    print("repeated-label interval selections",repeats())
    print("subsequence and length margins",margins())
    print("admissible dyadic exponents",residues())
