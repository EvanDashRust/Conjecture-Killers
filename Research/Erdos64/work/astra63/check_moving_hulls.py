"""Endpoint choices and projection ranges. No path-price search."""
from itertools import permutations,combinations
from collections import Counter
from random import Random

C=Counter()
R=Random(749539)


def test(G,matching,omit):
    edges={tuple(sorted(e)) for e in G}
    for x,y in omit:
        for p in range(x,y):
            edges.remove((p,p+1))
    for x,y in matching:
        edges.add(tuple(sorted((x,y))))
    # Contracting a path to an edge here is only topology.
    N={}
    for x,y in edges:
        N.setdefault(x,[]).append(y)
        N.setdefault(y,[]).append(x)
    assert all(len(row)==2 for row in N.values())
    j=last=0
    seen=set()
    while j not in seen:
        seen.add(j)
        i,k=N[j]
        j,last=(k if i==last or (j==0 and i>k) else i),j
    assert j==0 and len(seen)==len(N)
    return len(edges)


n=60
G=[(i,(i+1)%n) for i in range(n)]
for x,z,u,v in combinations(range(1,15),4):
    for a,b in ((45,48),(48,45)):
        outer=x if a<b else v
        lengths=[]
        for inner in z,u:
            lengths.append(test(G,[(outer,a),(inner,b)],[tuple(sorted((outer,inner))),(45,48)]))
        assert abs(lengths[0]-lengths[1])==u-z
        C["nested pairs"]+=1
for choices in permutations(range(1,9)):
    I=[sorted(choices[i:i+2]) for i in (0,2,4,6)]
    if any(I[i][1]>=I[i+1][0] for i in range(3)):
        continue
    for mask in range(8):
        L=[]
        for b in range(2):
            x,y,z,w=[p[((2*mask+b)>>i)&1] for i,p in enumerate(I)]
            L.append(test(G,[(x,33),(y,30),(z,48),(w,42)],[(x,y),(z,w),(30,33),(42,48)]))
        assert abs(L[0]-L[1])==I[0][1]-I[0][0]
        C["four-jump shifts"]+=1
for e in range(11,77):
    for _ in range(80):
        x=R.randrange(1,5)
        a=x+R.randrange(1,8)
        b=a+R.randrange(1,8)
        gap=e if e%2 else e//2
        y=a+gap*3
        z=b+gap*5
        if 2*(y-b)%e==0:
            assert 2*(z-a)%e==0
        C["triple comparisons"]+=1

# Each retained ordered pair has already been thinned to disjoint hulls.
for _ in range(1300):
    unused=0
    families={}
    for k in range(R.randint(1,8)):
        local=[]
        val=unused
        for _ in range(R.randint(1,16)):
            val+=R.randint(1,4)
            u=val
            val+=R.randint(1,4)
            local.append((u,val))
        unused=local[-1][0]
        families[k]=local
    kept=sum([rows[2:-2] for rows in families.values()],[])
    assert all(b<c for (a,b),(c,d) in zip(kept,kept[1:]))
    assert len(kept)>=sum(map(len,families.values()))-4*len(families)
    C["trimmed families"]+=1
for name,value in sorted(C.items()):
    print(name,value)
