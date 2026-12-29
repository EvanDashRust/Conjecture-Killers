"""Finite polygon tests for gap_tree, no metric limit tests."""
from itertools import combinations

def crossing(e,f):
    x,y=e;u,v=f
    return x<u<y<v or u<x<v<y

def visit(k):
    n=2*k
    boundary=[(2*j+1,(2*j+2)%n) for j in range(k)]
    diagonals=[(x,y) for x,y in combinations(range(n),2)
               if ((x-y)&1) and y-x not in (1,n-1)]
    records=0
    top=0
    def extend(active,remaining):
        nonlocal records,top
        records+=1
        top=max(top,len(active))
        # Include every allowed boundary edge. This maximizes connectivity.
        graph=boundary+active
        reached={0}
        while True:
            added={u for i,j in graph for u in (i,j) if i in reached or j in reached}
            if added<=reached:break
            reached |= added
        assert len(reached)<n
        for i,e in enumerate(remaining):
            extend(active+[e],[f for f in remaining[i+1:] if not crossing(e,f)])
    extend([],diagonals)
    assert top==k-2
    return records,top

for k in range(2,9):
    records,top=visit(k)
    print(2*k,"vertices",records,"noncrossing choices",top,"maximum diagonals")
