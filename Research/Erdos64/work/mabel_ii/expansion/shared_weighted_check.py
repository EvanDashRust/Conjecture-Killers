"""Exact budget checks and direct star/weight accounting.

No giant graph enumeration. The checks concern the arithmetic inequalities,
the actual star costs in the split and the inheritance of cut path endpoints.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
from random import Random
import networkx as nx


rng = Random(820913)
counts = Counter()


def ceil_log(x):
    return (x-1).bit_length()


def budgets(s, L):
    assert s >= 2**20 and L >= s**40
    R = 1000*s**3*(L+2)
    ell = ceil_log(R)
    lb = L.bit_length()-1
    assert R >= 2**71 and ell <= 2*lb and L-2 > 1000*ell
    B = s**9
    h = isqrt(L-1)+1
    assert h>B and 2*B+3+54*ell < L-2
    # Use powers of two only through exponents. Here ell is rounded up,
    # giving an upper bound for every positive occurrence of log_2 R.
    assert 3*ceil_log(h)+h*(1+325*ell) < L//4
    assert 660*ell+5 < L//4
    assert h > 6480*s**6*ell
    assert 8*s**6*10*ceil_log(2*(B+1)) < B+1
    lv = ceil_log(2*(B*B+3*B))
    bstar = (B+1).bit_length()-1
    eps = Q(1,s**5)+Q(10*lv*bstar,s**4)
    assert eps < Q(1,10**6)
    assert Q(2*10**4*s**9*ell,L-1) < Q(1,2)
    assert 1+B*bstar+10**4*s**10*ell*eps <= 5*10**4*s**10*ell
    assert Q(4*10**6*s**9*ell,L-1)+4*eps < Q(1,1000)
    # e+q^2 <= 2^(1+L/2) and n >= 2^(L-2).
    assert ceil_log(10**10*s**10*ell)+3 < (L-1)//2
    assert ceil_log(10**6*s**10*ell)+998*ell < L-2
    for v in (1, 2, s, s**2, B, B+1, h//2, h-1):
        lv = ceil_log(2*(v*v+3*v))
        if v<=B:
            assert Q(10*lv,s**4) < Q(1,1000)
            assert Q(v,10**4*s**10*lb)<Q(1,1000)
        else:
            assert 4+Q(v,10**4*s**10*lb) < Q(v,2*s**6*lv)
        counts["piece_budgets"] += 1
    assert 4+Q(h,10**4*s**10*lb) < Q(h,810*s**6*ell)
    counts["outer_budgets"] += 1


def test_graph(g):
    # The trial graphs are not assumed dyadic-free.
    n=len(g)
    z={v for v in g if rng.randrange(4)==0}
    values={v:rng.randint(0,100) for v in g}
    mu=Q(rng.randint(1,50),100)
    s=2**20
    theta=Q(1,s**5)

    def inside(U):
        return set(U)&z | {x for x in U if not set(g[x])<=U}

    def value(U):
        return sum((Q(values[v],100)-mu for v in U), Q(0))

    for _ in range(5):
        W={x for x in g if rng.randrange(5)}
        if len(W)<2:
            continue
        U=set(rng.sample(sorted(W), rng.randint(1,len(W)//2)))
        Z=(set().union(*(set(g[x]) for x in U))&W)-U
        A,B=U|Z,W-U
        assert len(inside(A))+len(inside(B)) <= len(inside(W))+2*len(Z)
        assert value(A)+value(B) >= value(W)-mu*len(Z)
        assert max(value(A),0)+max(value(B),0) >= max(value(W),0)-mu*len(Z)
        counts["weighted_splits"]+=1
        # Any selection of components off boundary labels, restored
        # with every neighboring label, obeys the aggregate charge.
        labels={x for x in W if rng.randrange(3)==0}
        parts=list(nx.connected_components(g.subgraph(W-labels)))
        chosen=[p for p in parts if rng.getrandbits(1)]
        if not chosen:
            continue
        open_=set().union(*chosen)
        contacts=set().union(*(set(g[x]) for x in open_))&labels
        ret=open_|contacts
        assert len(inside(ret)) <= len(inside(W)&open_)+len(contacts)
        assert value(ret) >= value(open_)-mu*len(contacts)
        counts["restored_stars"]+=1

    # Generate actual disjoint simple paths, possibly singleton.
    remaining=set(g)
    paths=[]
    while remaining:
        a=min(remaining)
        p=[a]
        remaining.remove(a)
        while remaining&set(g[p[-1]]) and rng.randrange(5):
            p.append(rng.choice(sorted(remaining&set(g[p[-1]]))))
            remaining.remove(p[-1])
        paths.append(p)
    ends={v for p in paths for v in (p[0],p[-1])}
    for _ in range(7):
        W={x for x in g if rng.getrandbits(1)}
        starts=[v for p in paths for j,v in enumerate(p)
                if v in W and (not j or p[j-1] not in W)]
        assert set(starts) <= inside(W) | (ends&W)
        assert len(starts)==len(set(starts))
        counts["truncated_path_tests"]+=1


def constants():
    for _ in range(700):
        A=rng.randint(1,10**30)
        R=rng.randint(16*A,100*A)
        b=10**4*R
        L=1+ceil_log(b+2)
        T=10**6*R*L
        u=T*rng.randint(1,10**9)
        n=(u+7)//8
        d=rng.randint(0,u//T)
        y=u//T-d
        m=d+u//b+2*y*L
        z=y+d
        p=2*m+d
        assert b+1 < Q(u,2)
        assert n>R and z+2*p <= Q(n,R)
        assert A*(1+Q(n,R)+Q(n,16*A)) < n
        counts["group_charges"]+=1


if __name__=="__main__":
    assert __debug__
    for exponent in (20,21,25,50,100,200):
        s=2**exponent
        for l in (40*exponent,50*exponent,100*exponent):
            budgets(s,2**l)
    for _ in range(100):
        s=rng.randint(2**20,2**40)
        budgets(s,s**40+rng.randint(0,2**2000))
    for g in nx.graph_atlas_g():
        if len(g)>=2:
            test_graph(g)
    constants()
    for k in sorted(counts):
        print(k,counts[k])
    print("PASS. Arithmetic, stars and path truncation only. No threshold search evaluated.")
