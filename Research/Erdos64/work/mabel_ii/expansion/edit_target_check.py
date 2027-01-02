"""Exact dyadic approach budgets and a synthetic path-of-edits check."""
from collections import Counter
from fractions import Fraction as F
from random import Random

rng=Random(640700)
C=Counter()


def accounting():
    for j in range(3,55):
        M=2**(24*j)
        p=2**j
        Q=2**(17*j)
        # nu=1/24. Test admissible choices throughout all distance bands.
        for trial in range(17):
            D=M-rng.randint(1,M//2)
            m=M
            insert=0
            prev=None
            while m>D:
                prev=m
                t=m-D
                G=max(Q,t)
                ratio=F(G**3,M*M*p)
                assert ratio>=p*p and G<=M//2
                u=rng.randint(G//12,G)
                vmax=int(u/ratio)
                assert vmax>=1
                v=rng.randint(1,vmax)
                assert u>=v*ratio and (t<Q or u<=t)
                insert+=v
                m+=v-u
                C['changing-ratio steps']+=1
            assert M//2-Q<=m<=D<prev and D-m<=Q and prev-D<=Q
            assert insert<=11*M*M*p//(Q*Q)
            C['total insertion controls']+=1


def edges(C):
    return {tuple(sorted((x,C[i-1]))) for i,x in enumerate(C)}


def physical():
    for n in range(111,172):
        old=list(range(n))
        prior=edges(old)
        Q=old.copy()
        windows=[list(range(x,x+6)) for x in range(0,n-5,5)]
        extra=n+500
        for turn in range(7):
            lo=rng.randrange(len(Q)-10)
            hi=lo+rng.randint(5,9)
            change=[extra,extra+1]
            extra+=2
            Q[lo+1:hi]=change
            cur=edges(Q)
            assert len(Q)==len(set(Q)) and len(cur-prior)<=3*(turn+1)
            t=len(cur-prior)
            assert len(prior-cur)==n-len(Q)+t
            bad=0
            for W in windows:
                original=edges(W)-{(W[0],W[-1])}
                bad+=int(bool(original&cur) and not original<=cur)
            assert bad<=2*t
            C['intact-window counts']+=1


def margins():
    assert F(1,23)/3==F(1,69)
    for i in range(1,100):
        eps=F(i,100)
        for j in range(1,30):
            d=eps*j/90
            nu=min(F(1,13),(F(1,3)-d/eps)/2)
            assert eps*(F(1,3)-nu)>d and 0<nu<F(1,12)
            C['strict survival margins']+=1


if __name__=='__main__':
    accounting()
    physical()
    margins()
    for k in sorted(C):
        print(k,C[k])
