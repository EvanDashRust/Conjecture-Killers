"""Finite controls of the selection step. No graph theorem is assumed here."""
from random import Random
from itertools import product, permutations
from math import log2
rng=Random(617)
def exercise(r,L,n,seed):
    m=n+seed+20
    # D consists of labels 0..m-1. Each record is a set of contacts.
    active=set(range(n))
    K=set(range(seed))
    names={i:i+seed for i in active}
    use={i:set(K)|{names[i]}|set(rng.sample(range(seed,m),r-1)) for i in active}
    lost=set()
    safe={}
    rounds=0
    for j in range(r):
        assert len(K)<=seed*(1+2*r*L)**j
        assert all(names[i] not in K and len(use[i]-K)<=r-j for i in active)
        # Simulate arbitrary short failure paths in W. Enforce the
        # maximal disjoint selection count as an input to the test.
        selected=[]
        internal={}
        occ=set()
        for i in sorted(active):
            q=list(sorted(use[i]-K))
            if rng.random()<.1:
                safe[i]=(j,frozenset(K));continue
            if j<r-1:
                local=set(rng.sample(q,rng.randrange(1,len(q)+1)))
            else:
                local={names[i]}
            if not (local&occ):
                if len(selected)>=2*L*len(K):
                    safe[i]=(j,frozenset(K));continue
                selected.append(i)
                occ.update(local)
            internal[i]=local
        active-=set(safe)
        assert len(selected)<=2*L*len(K)
        assert all(internal[i]&occ for i in active-set(selected))
        lost.update(selected)
        active-=set(selected)
        if j<r-1:
            K.update(occ)
            lost.update(i for i in active if names[i] in K)
            active-=lost
        rounds+=1
        if not active:break
    assert not active
    assert len(lost)+len(safe)==n
    assert len(lost)<=seed*(1+2*r*L)**r
    assert all(names[i] not in Q for i,(_,Q) in safe.items())
    return rounds,len(safe),len(lost)

rounds=safe=lost=0
for r,L,n,seed in product(range(1,7),range(1,6),(25,100,400),(2,3,5)):
    for _ in range(3):
        a,b,c=exercise(r,L,n,seed)
        rounds+=a;safe+=b;lost+=c
        t=1+2*r*L
        assert seed*(2*L*sum(t**i for i in range(r))+t**(r-1)-1) <= seed*t**r
print("selection stages, classified, discarded:",rounds,safe,lost)
# Explicitly split a folded cycle containing z at each real local contact.
tests=0
for r in range(5):
    for perm in permutations(range(r)):
        for lengths in product(range(2,8),repeat=r+1):
            walk=['a']
            for i,l in enumerate(lengths):
                walk.extend((i,j) for j in range(l-1))
                walk.append(perm[i] if i<r else 'b')
            assert len(walk)==len(set(walk))
            circ=['z']+walk[1:-1]
            assert len(circ)==len(set(circ))
            assert len(circ)==sum(lengths)<=5*max(lengths)
            tests+=1
print("split paths:",tests)
print("PASS selection arithmetic and path identities only")
