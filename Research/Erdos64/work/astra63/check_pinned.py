"""Finite checks of the changed interfaces only. Run with assertions."""
from collections import Counter
from itertools import combinations, product, permutations
from math import gcd
from random import Random


def signed_windows():
    """All matchings across a 4+4 cut including nonoptimal physical prices."""
    C=Counter()
    for n in range(1,5):
        for X in combinations(range(4),n):
            for Y in permutations(range(4,8),n):
                for p in (1,3,5,8):
                    for f in (1,2,4):
                        S={0}
                        sig=set()
                        singles=set()
                        i=None
                        for j,(x,y) in enumerate(zip(X,Y)):
                            s=y-x-p
                            S.update((s,s-f))
                            if i is None or y<Y[i]:
                                i=j
                                assert s not in singles
                                singles.add(s)
                            else:
                                H=x-X[i]+y-Y[i]-2*p
                                S.add(H)
                                d=s+Y[i]-X[i]-p-H
                                assert d==2*(Y[i]-x)>0 and d not in sig
                                sig.add(d)
                        assert len(sig)+len(singles)==n
                        assert f%gcd(*S)==0
                        # 0 belongs to S. Here even 2S-S suffices.
                        A={x+y-z for x in S for y in S for z in S}
                        assert sig | singles <= A
                        assert 4*(len(A)-1)>=n
                        C["signed_cuts"]+=1
                        C["all_changes_negative"]+=int(max(S)==0)
                        C["mixed_sign"]+=int(min(S)<0<max(S))
                        C["zero_single"]+=int(any(y-x==p for x,y in zip(X,Y)))
    print(dict(C))


def neutral():
    """Move v pairs left, checking both error signs and actual rail disjointness."""
    rng=Random(6471)
    N=Counter()
    for v in (9,18,31):
        e=v//4
        k=4*v
        R=100*k
        for _ in range(200):
            X=[1]
            Y=[R+40*k]
            for j in range(k-1):
                X.append(X[-1]+rng.randint(1,9))
                Y.append(Y[-1]-rng.randint(1,9))
            S=[y-x for x,y in zip(X,Y)]
            b=rng.randrange(2)
            E=[rng.choice(list(range(-e+b,e+1,2))) for _ in range(k)]
            P=[s-u for s,u in zip(S,E)]
            assert R<=min(P) and max(P)<2*R
            gains=[P[i]+P[i+1]+Y[i]-Y[i+1]+X[i]-X[i+1] for i in range(0,k,2)]
            assert all(h%2==0 and R<=h<=7*R for h in gains)
            assert all(h==2*(Y[2*j]-X[2*j+1])-E[2*j]-E[2*j+1] for j,h in enumerate(gains))
            assert sum(gains[:v])-sum(gains[v:])>=v*v
            Q=list(range(v,2*v))
            total=sum(gains[j] for j in Q)
            delta=max(abs(x-y) for x,y in zip(gains,gains[1:]))
            lo=total
            hi=lo+delta
            for r in range(v):
                for _ in range(v):
                    j=Q[r]
                    Q[r]-=1
                    assert r==0 or Q[r-1]<Q[r]
                    # Each pair occupies [X[2j], X[2j+1]] and
                    # [Y[2j+1], Y[2j]]. Strictly separated by pair order.
                    if r:
                        assert X[2*Q[r-1]+1]<X[2*Q[r]] and Y[2*Q[r-1]+1]>Y[2*Q[r]]
                    total+=gains[j-1]-gains[j]
                    assert total<=hi and total+delta>=lo
                    lo=min(lo,total)
                    hi=max(hi,total+delta)
                    N['moves']+=1
            assert total==sum(gains[:v])
            N['chains']+=1
            N['negative_discrepancy_present']+=int(min(E)<0)
    print(dict(N))


def slots():
    """Enumerate both realizations, allowing a cheap route in a large new slot."""
    N=Counter()
    V=range(5)
    def edge(a,b):
        return min(a,b),max(a,b)
    alternatives=[]
    for size in range(4):
        for L in permutations(range(1,4),size):
            path=(0,)+L+(4,)
            alternatives.append(tuple(edge(x,y) for x,y in zip(path,path[1:])))
    rng=Random(7461)
    for _ in range(140):
        # The used logical subgraph need not be cycle-free or dyadic-free here.
        # Only projection and charging are tested.
        edges={e:(rng.randint(1,4),rng.randint(5,20)) for e in combinations(V,2)}
        for T in (2,4,7,12):
            def charge(e):
                p=edges[e][1]
                return 4*min(p,T)+max(0,p-T)
            old=max(alternatives,key=lambda L:sum(map(charge,L)))
            for new in alternatives:
                a=set(new)-set(old)
                b=set(old)-set(new)
                if not a: continue
                for prices in product(*(edges[e] for e in new)):
                    cost=dict(zip(new, prices))
                    gain=sum(prices)-sum(edges[e][1] for e in old)
                    assert sum(cost[e] for e in a)<=4*sum(edges[e][1] for e in b)
                    if max(cost[e] for e in a)<=T:
                        assert gain<=0
                        N['newly_cheap_competitors']+=1
                        if any(edges[e][1]>T for e in a):
                            N['cheap_route_large_slot']+=1
                    if gain>0:
                        N['genuine_gains_if_unclipped']+=1
    print(dict(N))


def tracks():
    """Formal orientation of two short tracks, including singleton tracks."""
    N=Counter()
    for K in (2,3,5):
        for sizes in product(range(1,5),repeat=K):
            C=3
            D=48*C
            for i,j in combinations(range(K),2):
                for a,b in product(range(sizes[i]), range(sizes[j])):
                    if max(sizes[i],sizes[j])*16*C>=D: continue
                    x=min(a,sizes[i]-1-a)
                    y=min(b,sizes[j]-1-b)
                    # Place i,j consecutively with the nearer ends joined.
                    assert C*(x+1+y)<D/2
                    N['cross_track_pairs']+=1
                    if min(sizes[i],sizes[j])==1:
                        N['singleton_in_pair']+=1
    print(dict(N))


if __name__ == '__main__':
    if not __debug__: raise RuntimeError('assertions required')
    slots()
    signed_windows()
    neutral()
    tracks()
