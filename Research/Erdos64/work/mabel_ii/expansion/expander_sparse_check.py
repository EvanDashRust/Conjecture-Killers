"""Weighted donor, window, sparse-arm and matching controls. Run with -B."""
from fractions import Fraction as F
from itertools import combinations,permutations
from random import Random
from math import gcd


def exponents():
    trials = 0
    for a in (F(1),F(1,8),F(1,200),F(1,10**6)):
        for sigma in (a/10,a/1000):
            for J in (2,9,50):
                xis = [(sigma/10**12)*(a/10**4)**j for j in reversed(range(J+1))]
                delta = a*xis[0]/10
                for i,x in enumerate(xis):
                    cost = a*x/10+155*sum(xis[:i])
                    assert delta+cost<a*x/2 and cost+10**9*x<sigma
                    assert x<F(1,10**10)
                    assert 1 - 3*3000*x - x*F(1,2)>0
                    assert F(2,3)+x/2<1-3000*x
                    trials+=1
                kappa = sigma/(1000*(J+2))
                assert kappa*(17*J+2+13)<sigma
                assert kappa*(17*J+2+2+4)<sigma
                assert kappa*(17*J+2)<a/2
    return trials


def price_groups():
    rng = Random(129501)
    cnt=0
    for A in permutations(range(5)):
        sites = [9*x+3 for x in range(5)]
        for j in range(4):
            prices = [rng.randrange(1,40) for x in range(5)]
            def shift(i,k):
                return prices[i]+prices[k]+abs(A[i]-A[k])+sites[i]-sites[k]
            ok=False
            for i,t,k in combinations(range(5),3):
                if (A[t]-A[i])*(A[k]-A[t])<=0:
                    continue
                a,b,c=shift(i,t),shift(t,k),shift(i,k)
                assert a+b-c==2*prices[t]
                assert 1<=gcd(a,b,c)<=2*prices[t]
                ok=True
                cnt+=1
            assert ok
    return cnt

def reserve_edits():
    rng = Random(192850)
    for t in range(3000):
        h = rng.randrange(1,200)
        menu_lo = rng.randrange(2,10000)
        vals = [rng.randint(1,h) for i in range(70)]
        A = rng.randint(1,sum(vals))
        total = 0
        for d in vals:
            if total>=A:
                break
            total += d
        marker_stop = 2**20 + A + 2 - menu_lo
        z = menu_lo+total-A
        assert menu_lo<=z<=menu_lo+h
        assert marker_stop-2+z-total==2**20
        w = rng.randint(-10**6,10**6)
        divisor = rng.randint(1,h)
        assert any((w-z)%divisor==0 for z in range(menu_lo,menu_lo+h+1))
    return t+1


def matching():
    # Positive logical costs. Every expanded edge has private internal sites.
    # A start may be the other end of a jump, and all open overlaps are allowed.
    rng = Random(980713)
    pairs=retained=truncated=unbroken=0
    for trial in range(500):
        length=30
        ext = list(range(length, length+rng.randrange(3,70)))
        weights={}
        nextsite = [max(ext)+1]
        def expand(P):
            out=[P[0]]
            for a,b in zip(P,P[1:]):
                if (a,b) not in weights:
                    q = nextsite[0]
                    nextsite[0] += rng.randrange(1,5)
                    arc = list(range(q,nextsite[0]))
                    weights[a,b]=arc
                    weights[b,a]=arc[::-1]
                out += weights[a,b]+[b]
            assert len(out)==len(set(out))
            return out
        old = [i for i in range(length)]
        rng.shuffle(old)
        ears = {}
        for x in old:
            y=rng.choice([u for u in range(-15,length) if u!=x])
            ears[x] = [x]+rng.sample(ext,rng.randint(0,3))+[y]
        d=max(len(expand(Q))-1 for Q in ears.values())
        used=set()
        packing=[]
        for i,x in enumerate(old):
            if x in used:
                continue
            P=ears[x]
            if P[-1] in ears and not used.intersection(P):
                pair=P
            else:
                pair=None
                for y in old[i+1:]:
                    if y in used:
                        continue
                    R=ears[y]
                    for j,v in enumerate(P[1:-1],1):
                        if v not in R[1:-1]:
                            continue
                        k=R.index(v)
                        C=P[:j]+R[:k+1][::-1]
                        if not used.intersection(C):
                            pair=C
                            break
                    if pair is not None:
                        break
                if pair is None:
                    continue
            assert len(expand(pair))-1<=2*d
            packing.append(pair)
            used.update(pair)
            pairs+=1
        protected = set()
        for P in packing:
            Fp=expand(P)
            assert not protected.intersection(Fp)
            protected.update(Fp)
        prefixes=[]
        for x in old:
            if x in used:
                continue
            E=ears[x]
            hit=next((j for j,v in enumerate(E[1:-1],1) if v in used),None)
            if hit is not None:
                P=expand(E[:hit+1])
                owner=next(Q for Q in packing if P[-1] in Q[1:-1])
                seg=expand(owner[:owner.index(P[-1])+1])
                route=P+seg[::-1][1:]
                assert len(route)-1<=3*d and len(route)==len(set(route))
                truncated+=1
            else:
                P=expand(E)
                unbroken+=1
            assert not protected.intersection(P[:-1])
            prefixes.append(P)
            retained+=1
        for P,Q in combinations(prefixes,2):
            assert not set(P[1:-1]).intersection(Q)
            assert not set(Q[1:-1]).intersection(P)
    return pairs,retained,truncated,unbroken

if __name__=="__main__":
    print("rational stage choices",exponents())
    print("variable-price monotone triples",price_groups())
    print("two-edge correction and residue tests",reserve_edits())
    print("matched paths, retained, truncated, whole",*matching())
