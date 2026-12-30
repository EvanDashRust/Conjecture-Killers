"""Explicit terminal splices and overlap of large-cost residue translates."""
from random import Random
rng = Random(36561)


def splice(k, cuts, median, t, x, exterior):
    # Each full cell is a 7-vertex rail. A used chord skips three interior sites.
    n=7*k
    hub=n+1 if exterior else None
    assert x//7==median and t//7!=median
    if t<x:
        used=[i for i in cuts if i>median]
    else:
        used=[i for i in cuts if i<median]
    assert len(used)>=(len(cuts)-1)//2
    jumps={7*i+1:7*i+5 for i in used}
    a,b=sorted((t,x))
    v=0
    path=[0]
    while v<n-1:
        if v==a:
            if hub is not None:
                path.append(hub)
            v=b
        else:
            v=jumps.get(v,v+1)
        path.append(v)
    assert len(set(path))==len(path) and path[-1]==n-1
    assert len(path)==n-3*len(used)-(b-a-1)+int(exterior)
    return 1


traces=points=0
for k in range(3,31):
    for _ in range(50):
        cells=sorted(rng.sample(range(k),rng.randint(3,k)))
        i=cells[len(cells)//2]
        x=7*i+rng.randrange(7)
        for t in range(7*k):
            if t//7!=i:
                for external in (False,True):
                    traces+=splice(k,cells,i,t,x,external)

for g in range(1,91):
    for k in range(45):
        base=rng.randrange(1,1<<90)
        prices=[base+g*rng.randrange(13)+j for j in range(g)]
        low=rng.randrange(40)
        n=30*g
        # Difference progression in independent full-cell savings.
        available={p-a for p in prices for a in range(low,low+n+1,g)}
        a,b=max(prices)-low-n,min(prices)-low
        assert b>=a
        assert all(j in available for j in range(a,b+1))
        points+=b-a+1
print("Terminal path and mate layouts",traces)
print("Consecutive translated prices",points)
