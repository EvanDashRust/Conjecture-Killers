"""Controls for multiscale height pressure. Python 3.10+, assertions enabled."""
from random import Random
from itertools import combinations
from math import log
from collections import Counter


def temporal(rng):
    # Arbitrary positive time per unit height, including exponentially
    # unbalanced visits, and half-open bins of power-of-two size.
    N=512
    total=0
    for trial in range(500):
        u=[1+rng.randint(0, 1 << rng.randint(0,22)) for _ in range(N)]
        p=[0]
        for x in u:
            p.append(p[-1]+x)
        debt=[0.0]*N
        paid=0.0
        for s in range(2,10):
            T=1<<s
            for j in range(0,N,T):
                whole=p[j+T]-p[j]
                center=p[j+3*T//4]-p[j+T//4]
                paid+=T/2*log(whole/center)
                for a in range(j,j+T,T//4):
                    x=log(whole/(p[a+T//4]-p[a]))
                    for i in range(a,a+T//4):
                        debt[i]+=x
                total+=1
        assert paid <= sum(debt)+1e-7
        assert max(debt) <= 2*log(p[-1])+1e-7
    return total


def walk_check(path,jumps,unused):
    assert len(set(path))==len(path)
    assert not(set(path)&unused)
    got=Counter(frozenset((x,y)) for x,y in zip(path,path[1:]) if frozenset((x,y)) in jumps)
    assert set(got)==set(jumps) and all(v==1 for v in got.values())
    assert all(abs(x-y)==1 or frozenset((x,y)) in jumps for x,y in zip(path,path[1:]))


def reserve():
    p=list(range(26))
    cases=Counter()
    for r,g,a,b,k in combinations(range(3,25),5):
        if k==b+1:continue
        for z in range(26):
            if z==g or z==r:continue
            j={frozenset((r,z)),frozenset((g,k))}
            if z<r:
                q=p[:z+1]+p[r:g+1]+p[k:]
                unused={a,b}
                cases[0]+=1
            elif z>a:
                j.remove(frozenset((g,k)))
                q=p[:r+1]+p[z:]
                unused={a}
                cases[1]+=1
            elif z<g:
                q=p[:r+1]+p[z:g+1]+p[k:]
                unused={b}
                cases[2]+=1
            else:
                q=p[:r+1]+p[g:z+1][::-1]+p[k:]
                unused={b}
                cases[3]+=1
            walk_check(q,j,unused)
    return sorted(cases.items())


def replay(rng):
    checks=0
    for _ in range(10000):
        # Arbitrary held costs and two variable arm triples. The anchors
        # of one triple need not work for the other.
        u,v=rng.randrange(1,10**6),rng.randrange(1,10**6)
        charges=[]
        for t in range(2):
            a,p,b=[rng.randrange(1,10**12) for _ in range(3)]
            prices=[u+v,a+p+v,u+p+b,a+b]
            assert prices[1]+prices[2]-prices[3]-prices[0]==2*p
            charges.append((p,prices))
        (p,A),(q,B)=charges
        assert A[1]+A[2]+B[3]+B[0]-A[3]-A[0]-B[1]-B[2]==2*(p-q)
        checks+=1
    return checks


def coarse_first(rng):
    hits=0
    for b in range(1,16):
        # Unit target interval and N bins at a level. Any list of used
        # heights can destroy at most that many new bins.
        old=set()
        N=256
        R=1 << ((128*b-1).bit_length())
        for stage in range(11):
            wanted=N//4
            assert len(old)<=N//16
            spoiled={x*N//(1<<200) for x in old}
            assert len(spoiled)<=N//16
            assert N//2-len(spoiled)>=wanted
            # Maximal admissible load 32 labels/cell, b cells/bin.
            # Store counts instead of exponentially many actual labels.
            nprev=0
            for _ in range(stage):
                nprev=(nprev+32*b*wanted)//R
            assert nprev<=N//8
            old.update(rng.randrange(1<<200) for j in range(50))
            N*=R
            hits+=1
    return hits


if __name__=="__main__":
    rng=Random(127642)
    print("height cells",temporal(rng))
    print("reserve cases",reserve())
    print("signed relays",replay(rng))
    print("scale exclusions",coarse_first(rng))
