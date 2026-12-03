"""Test the integral necessary condition for a bipartite auxiliary graph."""
from collections import deque
from fractions import Fraction
from pathlib import Path


def bipartition(g):
    colors={0:0}
    queue=deque([0])
    while queue:
        v=queue.popleft()
        for w in g[v]:
            if w in colors:
                assert colors[w]!=colors[v]
            else:
                colors[w]=1-colors[v]
                queue.append(w)
    assert len(colors)==len(g)
    return tuple([i for i in range(len(g)) if colors[i]==c] for c in (0,1))


def inverse(b):
    n=len(b)
    rows=[[Fraction(x) for x in row]+[Fraction(i==j) for j in range(n)] for i,row in enumerate(b)]
    for j in range(n):
        pivot=next((i for i in range(j,n) if rows[i][j]),None)
        if pivot is None:
            return None
        rows[j],rows[pivot]=rows[pivot],rows[j]
        h=rows[j][j]
        rows[j]=[x/h for x in rows[j]]
        for i in range(n):
            if j!=i and (h:=rows[i][j]):
                rows[i]=[u-h*v for u,v in zip(rows[i],rows[j])]
    return [r[n:] for r in rows]


def review(f):
    lines=f.read_text().strip().rstrip('.').splitlines()
    g=[set(map(int,s.rstrip(';').split(','))) for s in lines[1:]]
    left,right=bipartition(g)
    b=[[int(j in g[i]) for j in right] for i in left]
    x=inverse(b)
    if x is None:
        return "singular"
    n=len(b)
    results=[]
    for xx in (x,list(zip(*x))):
        cosets={tuple(v%1 for v in col) for col in zip(*xx)}
        candidates=[(j,k) for j in range(n) for k in range(j) if all(
            (r[j]-r[k]) in (-1,0,1) for r in xx)]
        results.append((len(cosets),len(candidates)))
    return results


if __name__=="__main__":
    for f in Path(__file__).parent.glob("bicage*.dr"):
        print(f.name,review(f))
