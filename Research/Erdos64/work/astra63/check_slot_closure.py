"""Finite controls for slot_closure.py, not an accepted partial bound."""
from fractions import Fraction
from itertools import product, combinations
from random import Random
from types import SimpleNamespace

import realized_grammar as g
import slot_closure as sc


def reject_six():
    # Six actual logical/physical sites refute the partial hypothesis at B=6.
    n=6
    edges=((0,1),(0,2),(1,2),(0,3),(1,4),(2,5))
    marks={3,4,5}
    assert len(marks)<=3*n//6
    adj=[set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    for k in (1,2,3):
        for I in combinations(range(3),k):
            outside=set.union(*(adj[x] for x in I))-set(I)
            assert len(outside)>=3
    assert all(len(adj[i])==3 for i in range(3))
    _,cycles=g.routes(n,edges)
    assert [len(c) for c in cycles]==[3]
    for h in range(3,n+1):
        # More than one common neighbor somewhere would give a square.
        assert (h-1)*3+1>h*(h-1)//2
    return 'partial B=6 fails on three bare triangle vertices with distinct marked leaves'


def shapes():
    # Synthetic menus for numerical routines only.
    # They are never installed as body witnesses in trial.
    alpha=[SimpleNamespace(L=frozenset(a),order=n)
           for a,n in [({2,3,6,7},12),({1,2,3,4,5,7},15),({2,3,6,7},13)]]
    assert all(sc.admissible_prices(t.L) for t in alpha)
    options=sc.records(alpha,30,4)
    keep=sc.reductions(options)
    tests=0
    for k in range(1,5):
        for word in product(alpha,repeat=k):
            for joins in product((0,1),repeat=k+1):
                a=g.based(word,joins)
                if max(a.A)>30:
                    continue
                actual={sum(xs)+sum(joins) for xs in product(*(t.L for t in word))}
                assert actual==a.A
                assert any(s.contacts==a.contacts and s.A==a.A and s.open_order<=a.open_order
                           for s in options)
                assert any(s.contacts==a.contacts and g.covers(a,s) for s in keep)
                tests+=1
    p=sc.Inputs(6,1,Fraction(1,8),20)
    rare=[a for a in keep if not p.passing(a.A)]
    assert rare and sc.pair_issue(p,rare)
    # A small chain is inside a larger menu. A smaller budget blocks it.
    w=g.based((alpha[0],alpha[0]),(1,0,1))
    raw=g.plus(w.A,-2)
    assert sc.replacement(SimpleNamespace(L=raw,order=w.open_order),alpha)
    assert not sc.replacement(SimpleNamespace(L=raw,order=w.open_order-1),alpha)
    return tests,len(options),len(keep),len(rare)


def aggregate():
    rng=Random(64380)
    cases=0
    p=sc.Inputs(6,3,Fraction(1,7),12)
    H,k0,k1=p.caps([SimpleNamespace(L={1,11})])
    assert 2*k0-2*H-H*H-2*p.B>=0
    assert 2*k1-2*H-H*H-2>=p.pair_threshold
    assert k1>k0>H
    for _ in range(800):
        H=rng.randint(6,16)
        count=rng.randint(H,3*H)
        sums={0}
        for i in range(count):
            low=rng.randint(2,(H-2)//2)
            high=rng.randint(2*low+2,H)
            mid=rng.randrange(low,high)
            t={low,mid,mid+1,high}
            sums={x+y for x in sums for y in t}
        assert sc.emax(sums)>=2*count-H*H-2*H
        cases+=1
    return cases


def placements():
    # Exercise the exact transition enumeration including an exceptional slot.
    # These test slots need no body realization in this arithmetic control.
    slot=g.Slot(frozenset([8,9,10]),13,(1,1),(),())
    count=eligible=0
    for n,edges in g.skeletons(6):
        choices=[g.BARE,slot]
        paths,cycles=g.routes(n,edges)
        direct=[]
        for j in range(len(edges)):
            inp=[choices[int(i==j)] for i in range(len(edges))]
            a=g.transition(n,edges,inp,paths,cycles)
            count+=1
            if a:
                direct.append((a.L,a.order))
                eligible+=1
        got=[(t.L,t.order) for t in sc.exact_outputs(n,edges,[g.BARE],[slot],True)]
        assert direct==got
    assert eligible>0
    return count,eligible


if __name__=='__main__':
    print('word comparisons, records, retained, synthetic rare',shapes())
    print('charged aggregate trials',aggregate())
    print('single-slot placements and survivors',placements())
    p=sc.Inputs(6,1,Fraction(1,8),20)
    status,state=sc.trial(p)
    assert status=='COVERED_AT_ASSUMED_PARTIAL_BOUND_ONLY' and state['menus']==0
    print(status,state)
    print('Rejected upstream premise',reject_six())
