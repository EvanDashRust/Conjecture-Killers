"""Tests for optional batching, sumset stabilization and offset alignment."""
from collections import Counter
from fractions import Fraction as F
from random import Random
from math import gcd,log,ceil

rng=Random(748791)
stats=Counter()


def add(A,B,H):
    return {(a+b)%H for a in A for b in B}


def sub(A,B,H):
    return {(a-b)%H for a in A for b in B}


def subsets(H):
    for mask in range(1,1<<H):
        yield {j for j in range(H) if (mask>>j)&1}


def exhaust():
    for H in range(2,9):
        sets=list(subsets(H))
        for B in sets:
            if 0 not in B:continue
            d=gcd(H,*B)
            for A in sets:
                C=add(A,B,H)
                assert 2*(len(C)-len(A))>=len(B) or add(C,{d},H)==C
                stats["sumset cases"]+=1
        # Stable state with non-dropping sumset tests, intersection proof.
        def rows(A):
            r=[{0}]
            for _ in range(1,2+ceil(log(H,4/3))):r.append(add(r[-1],A,H))
            return r
        tab={frozenset(S):rows(S) for S in sets if 0 in S}
        for C,T in tab.items():
            w0=max(F(len(x))*F(3,4)**j for j,x in enumerate(T))
            for P,U in tab.items():
                if not P<=C:continue
                w,j=max((F(len(x))*F(3,4)**j,j) for j,x in enumerate(U))
                if 6*w<5*w0:continue
                assert j+1<len(T)
                assert len(T[j+1])<2*len(U[j])
                assert C<=sub(U[j],U[j],H)
                stats["stable pairs"]+=1


def optional():
    for H in [9,15,27,33,64+1,84,96,125,192,225,288,450,525]:
        for trial in range(6):
            target=pow(2,30+trial,H)
            A={0}
            selected=[]
            # Z count at least H/4 on this test, hence kappa >=1/8.
            for batch in range(33):
                S={0}
                for _ in range(ceil(log(H,5/4))+2):
                    if len(S)*16>=H:break
                    V=set()
                    for z in rng.sample(range(H),ceil(H/4)):
                        v=pow(2,rng.randrange(1,17),H)
                        V.update([v,(v+rng.choice([-2,2])*z)%H])
                    assert 8*len(sub(V,V,H))>=H
                    inc,x=max((len(add(S,{v},H)-S),v) for v in V)
                    assert 4*inc>len(S)
                    selected.append(x)
                    S |= add(S,{x},H)
                assert len(S)*16>=H
                new=add(A,S,H)
                if 2*(len(new)-len(A))<len(S):
                    r=gcd(H,*S)
                    assert add(new,{r},H)==new and r<=16
                    A=new
                    break
                A=new
            else:raise AssertionError('no small quotient')
            for _ in range(16):
                if target in A:break
                x=pow(2,rng.randrange(1,17),H)
                new=A|add(A,{x},H)
                assert len(new)>len(A)
                A=new
                selected.append(x)
            actual={0}
            for x in selected:actual |= add(actual,{x},H)
            assert A==actual and target in A
            stats['adaptive residue trials']+=1
            stats['chosen optional switches']+=len(selected)


def zero_groups(active,h):
    while len(active)>=h*h:
        seen={(0,0):0}
        x=y=0
        for j,(a,d) in enumerate(active[:h*h],1):
            x,y=(x+a)%h,(y+d)%h
            if (x,y) in seen:
                i=seen[x,y]
                yield active[i:j]
                del active[i:j]
                break
            seen[x,y]=j
        else:raise AssertionError('prefix')


def offsets():
    for h in range(1,9):
        for _ in range(30):
            # Both signs can occur relative to the all-internal choice.
            rows=[(rng.randint(-50,50),rng.randint(1,12)) for _ in range(3*h*h+4)]
            A={h*j for j in range(12*h+1)}
            budget=len(A)-1
            bottom=0
            for group in zero_groups(rows[:],h):
                lo=sum(a for a,d in group)
                inc=sum(d for a,d in group)
                assert lo%h==inc%h==0 and 0<inc<=12*h*h
                bottom+=lo
                budget+=inc//h
                A={x+y for x in A for y in [lo,lo+inc]}
                assert A=={bottom+h*j for j in range(budget+1)}
                stats['zero groups']+=1
            assert bottom%h==0


def extraction():
    for R in range(8,48):
        for _ in range(5):
            S={0}
            for step in range(80):
                # The cancellation y is available at each step, with
                # arbitrary changing summands and signs.
                x=rng.randint(1,R)
                a=rng.randint(1,4*R)
                if x in {i-j for i in S for j in S}:break
                best,v=max((len({j+v for j in S}-S),v) for v in [a,a+x])
                assert 2*best>=len(S)
                S|={s+v for s in S}
                stats['signed-growth steps']+=1
            else:raise AssertionError()
            assert any(y+x in S for y in S)
            stats['batch extractions']+=1


def scale_ladder():
    for idx in range(5):
        delta=F(1,4*2**idx)
        beta=F(1,2)+(delta/4)**2/100000
        Q=1/(1-beta)
        rho=1/(1+Q)
        assert rho<F(1,3)<1-beta
        for i in range(1,31):
            theta=F(1,3)+F(i,300)
            gamma=(theta+1-beta)/2
            y=theta
            x=0
            for j in range(300):
                assert y-x<=theta and rho<y<1-beta
                x=y-rho
                lo=1-Q*y+x
                hi=y-x
                assert 0<lo<hi<y and beta+y>Q*y
                assert beta*(2+gamma-theta)>1
                stats['scale bands']+=1
                if x+theta>=1-beta:break
                y=x+theta
            else:raise AssertionError('ladder stalled')
        # The exact 3/7 option may have an immense fixed list.
        gamma=F(1,3)
        theta=(gamma+rho)/2
        j=ceil((1-beta-theta)/(theta-rho))
        assert theta+j*(theta-rho)>=1-beta
        assert theta+(j-1)*(theta-rho)<1-beta
        stats['threshold formulas']+=1


if __name__=='__main__':
    exhaust()
    optional()
    offsets()
    extraction()
    scale_ladder()
    print("Price batches",dict(sorted(stats.items())))
