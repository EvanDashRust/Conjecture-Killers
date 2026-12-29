"""Arithmetic checks in v_minimum_prices.md. No realizability claim."""
from itertools import product
from random import Random

def first(n):
    return 1 << (n-1).bit_length()


def bounds():
    n=0
    for M,den in product(range(3,300),[1,2,3,5,12,67,101,1001]):
        X=M*den
        P=first(256*X)
        K=P+M//2
        assert 256*X<=K<=513*X and K//2+1+X+M < K
        assert M+X+2*(5*M+1) < K
        for D in (2*P,4*P,8*P,128*P):
            T=D//2-2*M
            assert 2*X<=T
            assert 3*(T+1)>D+M//2
            assert D-M-T>=K
            assert D//2+5*M/2+1+K//2<D
            for q in (1,max(1,M//2),M):
                # charged lower of the OTHER large term at its minimum
                L=T+1+q+1
                assert D-2*L+q<=5*M
                n+=1
    return n


def absorb():
    rng=Random(73)
    n=0
    for h in range(2,25):
        for _ in range(40):
            k=rng.randrange(1,10)
            menus=[]
            for i in range(k):
                m=[rng.randrange(1,6)]
                for __ in range(rng.randrange(1,6)):
                    m.append(m[-1]+rng.randint(1,h))
                menus.append(m)
            base={0}
            diff=0
            # Simulate bare moves of step two mixed with genuine unit intervals.
            for i in range(2*h+2):
                extra=rng.randrange(0,24)
                if i==0 or rng.randrange(4)==0:
                    seq=range(extra,extra+1+rng.randrange(1,6))
                else:
                    seq=(extra,extra+2)
                diff+=max(seq)-2*min(seq)
                base={x+y for x in base for y in seq}
            assert len(base)==max(base)-min(base)+1
            assert max(base)-2*min(base)==diff
            for m in menus:
                base={x+y for x in base for y in m}
                diff+=max(m)-2*min(m)
            assert len(base)==max(base)-min(base)+1
            assert max(base)-2*min(base)==diff
            n+=1
    return n

def caps():
    rng=Random(78)
    tested=0
    for T in range(2,40):
        H=first(32*T*T)
        for _ in range(200):
            r=[0,H-4*T,2*(H-4*T)]
            F=[x+rng.randrange(T) if x else 0 for x in r]
            U=[rng.randint(1,T) for x in r]
            A=[rng.randint(1,T) for x in r]
            B=[rng.randint(1,T) for x in r]
            for i in range(3):
                if (A[i]+B[i]-U[i])%2:
                    B[i]+=1 if B[i]<T else -1
            i,j=next((a,b) for a in range(3) for b in range(a+1,3)
                     if (F[a]+A[a]-F[b]-A[b])%2==0)
            delta=(j-i)*H-(B[i]+F[j]-F[i]-U[i]+A[j])
            assert 0<delta<=10*T and delta%2==0
            assert delta//2<=(F[j]-F[i]+T-1)//T-1
            tested+=1
    return tested


def frontier():
    n=0
    for K in range(2,350):
        for J in (10*K,100*K,K**2+10*K):
            U=100*K*J
            assert (U-41*K)//J-36*K>=K
            assert (4*K-1)*3+4+1<=16*K
            n+=1
    return n


if __name__=='__main__':
    print("power threshold bounds",bounds())
    print("mixed interval sums",absorb())
    print("three-position parity and price tests",caps())
    print("window budgets",frontier())
