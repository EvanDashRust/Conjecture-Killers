"""Checks for the bounded-clock and antichain arithmetic only."""
from itertools import product
from random import Random

def ceil_log2(n):
    return (n-1).bit_length()

def q(R,j):
    b=4*R
    l,r=1,b*(j+3)
    count=1
    while l<r:
        l*=b+1
        r*=b
        count+=1
    return count

def cap_trials():
    rng=Random(6420)
    tests=0
    for T in (2,3,4,5,8,11,16,24,31):
        D=1<<ceil_log2(32*T*T)
        for c in range(6):
            F=[0]
            while F[-1]<2*(D-4*T):
                u=(1 if c==0 else T if c==1 else rng.randint(1,T))
                F.append(F[-1]+u)
            chosen=[next(i for i,f in enumerate(F) if f>=n*(D-4*T))
                    for n in (0,1,2)]
            for bits in product((0,1),repeat=3):
                i,j=next((i,j) for i,j in ((0,1),(0,2),(1,2))
                         if bits[i]==bits[j])
                a,b=chosen[i],chosen[j]
                ui=F[a+1]-F[a]
                for low in {1,T-1,T}:
                    for high in {1,T-1,T}:
                        if (F[a]+ui-low)%2!=bits[i] or (F[b]+high)%2!=bits[j]:
                            continue
                        v=low+F[b]-F[a]-ui+high
                        delta=(j-i)*D-v
                        assert 0<delta<=11*T and delta%2==0
                        m=b-a-1
                        assert m>=32*T-6 and delta<=m-1
                        for ones in {0,1,m//2,m-1,m}:
                            assert ones//2+(m-ones)>=delta//2
                        tests+=1
    return tests

def ranks():
    tests=0
    for R in (1,2,3,5,10,20):
        for T in (1,3,10,50,100,1000):
            H=128*T*T
            A=(H+1)*T
            S=4*R
            K=8+4*S*(ceil_log2(4*R*(A+3))+1+ceil_log2(4*S))
            for k in (1,11,K//4,K//2,K-1,K,K+1,2*K,K*K,1<<100):
                assert k<=K or k>2*q(R,A*k)
                tests+=1
    return tests
if __name__=='__main__':
    print('clock cases',cap_trials())
    print('antichain cases',ranks())
