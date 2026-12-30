"""Finite checks of edge-rooted residue choices. No external packages."""
from math import gcd
from random import Random

def trace(W):
    r = Random(W)
    seed = 800*W
    head=[("p",i) for i in range(seed+1)]
    lengths=[W*r.randrange(1,5)+4 for _ in range(W)]
    # Simple connectors are single edges except the last, where we
    # arrange the bipartition on the synthetic cycle.
    def path(i,mode):
        c=lengths[i]
        d=1 if i%2==0 else 2
        use_short=(mode if i%2 else not mode)
        sites=range(d+1) if use_short else [0]+list(range(c-1,d-1,-1))
        return [(i,j) for j in sites]
    seen=set()
    for k in range(W//2):
        q=head.copy()
        for i in range(W):
            q+=path(i,i//2>=k)
        if len(q)%2:q.append(("closing",0))
        assert len(q)==len(set(q))
        assert q[:seed+1]==head
        assert seed<=len(q)<=3*seed//2
        seen.add(len(q)%W)
    assert seen==set(range(0,W,2))

def arith():
    rng=Random(837)
    total=0
    for W in range(2,102,2):
        for p in range(1,65):
            for b in range(W):
                k=next(k for k in range(W) if 2*p%gcd(b+2*p*k,W)==0)
                a=b+2*p*k
                D=2**rng.randrange(10,60)
                shift=(D%(4*p))+(4*p)*rng.randrange(-3,4)
                assert any((j*a+shift-D)%W==0 for j in range(0,W,2))
                total+=1
    return total
if __name__=="__main__":
    for w in range(2,40,2):trace(w)
    print("synthetic rooted path families:",19)
    print("initial residue and gain checks:",arith())
