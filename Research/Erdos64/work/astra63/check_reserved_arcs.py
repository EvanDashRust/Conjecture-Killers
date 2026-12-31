"""Integer and physical checks for reserved_arcs.md. Standard library."""
from random import Random
from collections import Counter
from itertools import product
R=Random(91413)
cnt=Counter()


def segments(weights,W):
    W0=0
    pack=[]
    for w in weights:
        assert 0<w<=W//2
        if W0+w>W:
            assert W0>W/2
            pack.append(W0)
            W0=0
        W0+=w
    pack.append(W0)
    assert max(pack)<=W and len(pack)<=1+2*sum(weights)/W
    return pack


for _ in range(3000):
    m=R.randint(400,60000)
    W=R.randint(8,m//10)
    weights=[R.randint(1,W//2) for i in range(R.randint(1,160))]
    cnt["groups"]+=len(segments(weights,W))
    Q=1<<((m//2).bit_length()-1)
    a=R.randrange(W//2)
    g=R.randint(2,min(W-a,m//100))
    L=R.randint(m-W,m)
    # Most steps near the crossing, with a varied residue on entry.
    L=min(L,Q-a+R.randint(1,9*g))
    while L>Q-a:
        cnt["decreases"]+=1
        L-=R.randint(1,g-1)
    assert a<=Q-L<=a+g-1
    cnt["crossings"]+=1

    H=R.randint(0,9)
    A=set(range(1,H+2))
    diameter=H
    for _ in range(R.randint(1,12)):
        p=R.randint(1,40)
        B=[p]
        for _ in range(R.randint(1,7)):
            B.append(B[-1]+R.randint(1,H+1))
        A={x+y for x in A for y in B}
        diameter+=B[-1]-B[0]
        assert len(A)==diameter+1 and max(A)-min(A)==diameter
        cnt["additions"]+=1

# Real two-region cycles with disjoint alternatives. May contain dyadic cycles.
for _ in range(125):
    ports=[0,1,2,3]
    n=4
    def path(a,b,l):
        global n
        out=[a,*range(n,n+l-1),b]
        n+=l-1
        return out
    H=R.randint(2,7)
    L=[path(0,1,i+2) for i in range(H+1)]
    d=R.randint(1,H+1)
    J=[path(2,3,i) for i in (3,3+d)]
    for mode in (False,True):
        x,y=(2,3) if not mode else (3,2)
        U,V=path(1,x,4),path(y,0,5)
        lengths=set()
        for p,q in product(L,J):
            if mode:
                q=q[::-1]
            paths=[p,U,q,V]
            assert all(paths[i][-1]==paths[(i+1)%4][0] for i in range(4))
            visits=sum((a[:-1] for a in paths),[])
            assert len(visits)==len(set(visits))
            assert set(ports)<=set(visits)
            lengths.add(len(visits))
            cnt["lifts"]+=1
        assert lengths==set(range(14,15+H+d))
for k,c in sorted(cnt.items()):
    print(k,c)
