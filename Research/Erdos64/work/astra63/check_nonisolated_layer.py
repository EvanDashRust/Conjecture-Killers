"""Independent finite controls for nonisolated_layer and relative_interval_slots.

Run with python -B check_nonisolated_layer.py. Standard library only.
"""
from itertools import combinations, permutations, product
from collections import Counter
from random import Random
from fractions import Fraction as F

C = Counter()
R = Random(471777)


def submasks(s):
    t=s
    while t:
        yield t
        t=(t-1)&s
    yield 0


def check_graph(n, samples=0):
    E = list(combinations(range(n),2))
    whole = (1<<len(E))-1
    im = {e:1<<j for j,e in enumerate(E)}
    incident = [sum(1<<j for j,e in enumerate(E) if v in e) for v in range(n)]
    cycles = []
    for length in range(3,n+1):
        for v in combinations(range(n),length):
            for p in permutations(v[1:]):
                if p[0]>p[-1]:
                    continue
                x = v[:1]+p
                cycles.append(sum(im[tuple(sorted((a,b)))] for a,b in zip(x,x[1:]+x[:1])))
    def components(g, ban=-1):
        unseen = set(range(n))-{ban}
        out=[]
        while unseen:
            group = [unseen.pop()]
            for u in group:
                for w in list(unseen):
                    if im[tuple(sorted((u,w)))]&g:
                        group.append(w)
                        unseen.remove(w)
            out.append(group)
        return out
    def forest(g):
        return g.bit_count()+len(components(g)) == n
    graphs = (R.randrange(whole+1) for _ in range(samples)) if samples else range(whole+1)
    for G in graphs:
        if any(len(components(G,v))>1 for v in range(n)):
            continue
        if G.bit_count()<n:
            continue
        C['two-connected graph tests']+=1
        cyc = [c for c in cycles if c&G==c]
        allF = [R.getrandbits(len(E))&G for _ in range(4)] if samples else submasks(G)
        for H in allF:
            if H.bit_count()<2:
                continue
            A=0
            good=0
            while H&~good:
                f=(H&~good)&-(H&~good)
                new=next((c for c in cyc if c&f and (c&H).bit_count()>=2
                          and forest(A|(c&~H))),None)
                assert new is not None, (n,G,H,A,f)
                A |= new&~H
                good |= new&H
                assert not A&H and forest(A)
                # One may update coverage by every cycle now available.
                for c in cyc:
                    if c&(A|H)==c and (c&H).bit_count()>=2:
                        good |= c&H
                C['successful augmentations'] += 1
            assert good==H
            J=A|H
            available=[c for c in cyc if c&J==c]
            if samples and J.bit_count()>12:
                continue
            # Use a deterministic circuit decomposition that first maximizes
            # attempts at a bad singleton. Its mean still has to suffice.
            available.sort(key=lambda c: ((c&H).bit_count()>=2,c))
            covered=Counter()
            den=0
            for g in submasks(J):
                if any((g&m).bit_count()%2 for m in incident):
                    continue
                den+=1
                while g:
                    c=next(c for c in available if c&g==c)
                    g ^= c
                    if (c&H).bit_count()>=2:
                        for m in im.values():
                            if c&H&m:
                                covered[m]+=1
            assert den>0 and all(4*covered[m]>=den for m in im.values() if H&m)
            C['designated subsets with exact parity checks'] += 1
            C['tested even edge subsets'] += den

def addsets(menus):
    S=1
    for A in menus:
        T=0
        for a in A:
            T |= S<<a
        S=T
    return S


def interval_in(S,lo,hi):
    if lo>hi:
        return True
    mask=(1<<(hi+1))-(1<<lo)
    return S&mask==mask


def check_sumsets():
    # Enumerate two full nominal intervals with arbitrary omitted values,
    # including omissions of their endpoints.
    for a,b in product(range(1,8),repeat=2):
        for x in range(1,1<<(a+1)):
            ax = [i for i in range(a+1) if x>>i&1]
            for y in range(1,1<<(b+1)):
                by = [i for i in range(b+1) if y>>i&1]
                h=a+b+2-len(ax)-len(by)
                S=addsets([ax,by])
                assert S.bit_count()>=a+b+1-h
                if min(a,b)>=h:
                    assert interval_in(S,h,a+b-h)
                C['arbitrary incomplete integer pairs']+=1
    for _ in range(4000):
        l=[R.randint(25,100) for _ in range(R.randint(2,8))]
        u=[R.randint(3*a,5*a) for a in l]
        holes=[R.randrange(1+a//20) for a in l]
        A=[set(range(a,b+1))-set(R.sample(range(a,b+1),h)) for a,b,h in zip(l,u,holes)]
        S=addsets(A)
        k=sum(holes)
        if sum(l)-max(l)>=k and 3*k<=sum(l):
            assert interval_in(S,sum(l)+k,sum(u)-k)
        C['grouped interval sums']+=1


def donor_tests():
    # A synthetic unit-pair menu. The test is the arithmetic of the copies,
    # not the existence of a physical raw at these parameters.
    for d in range(1,7):
        for p in range(2*d+2,3*d+8):
            a,b=d+1,p+1
            theta=F(b,a)
            T=[d,d+1,p]
            for l in range(30,150,10):
                r=(l+a-1)//a
                lo,hi=r*a+1,r*b+1
                assert lo>=l and hi<=theta*l+b+1
                S=addsets([T]*r)<<(r+1)
                assert S.bit_length()==hi+1 and (S&-S).bit_length()==lo+1
                q=(p-d)**2
                if r>=p-d:
                    assert interval_in(S,lo+q,hi-q)
                C['donor rounding and real menu arithmetic']+=1
    # An isolated affected term with a fixed exterior of price two may
    # miss every required power despite a vanishing fraction of holes.
    for j in range(4,20):
        l=1<<j
        bad={x-2 for x in (l,2*l,4*l,8*l) if l<=x-2<=5*l}
        assert len(bad)==2
        assert all((1<<k)-2 in bad for k in range(j+1,j+3))
        C['isolated price countercheck']+=1


if __name__=='__main__':
    for a in range(3,6):
        check_graph(a)
    check_graph(6,350)
    check_graph(7,200)
    check_sumsets()
    donor_tests()
    print('Cycle layer and price-menu controls')
    for k,v in sorted(C.items()): print(f'{k}  {v}')
    print('All assertions passed')
