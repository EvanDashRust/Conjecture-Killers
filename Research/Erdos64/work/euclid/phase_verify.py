"""Independent reduction of any simple two-terminal series-parallel edge list.

No knowledge of the slot formula or the intended tree. Every series operation
uses sumsets. At a parallel reduction, test all dyadic cross sums before union.
"""
from collections import Counter,deque
from hashlib import sha256
from pathlib import Path
import sys


def verify(edges):
    g=[]
    digest=sha256()
    m=0
    unit=frozenset((1,))
    for x,y in edges:
        assert x>=0 and y>=0 and x!=y
        while len(g)<=max(x,y):
            g.append({})
        assert y not in g[x]
        g[x][y]=g[y][x]=unit
        m+=1
        digest.update(f"{x} {y}\n".encode("ascii"))
    n=len(g)
    assert n>=3 and len(g[0])==len(g[1])==2
    deg=Counter(map(len,g))
    assert set(deg)<={2,3}
    # Measure every connected component of the degree-two induced graph.
    low={i for i in range(n) if len(g[i])==2}
    longest=0
    while low:
        todo=[low.pop()]
        t=0
        while todo:
            v=todo.pop()
            t+=1
            for w in g[v]:
                if w in low:
                    low.remove(w)
                    todo.append(w)
        longest=max(longest,t)
    todo=deque(x for x in range(2,n) if len(g[x])==2)
    series=parallel=maxcycle=0
    girth=n+1
    while todo:
        w=todo.popleft()
        if len(g[w])!=2:
            continue
        (x,A),(y,B)=g[w].items()
        del g[x][w],g[y][w]
        g[w].clear()
        M=frozenset(a+b for a in A for b in B)
        series+=1
        if y in g[x]:
            parallel+=1
            P=g[x][y]
            short,long=(P,M) if len(P)<len(M) else (M,P)
            girth=min(girth,min(short)+min(long))
            bound=max(short)+max(long)
            maxcycle=max(maxcycle,bound)
            d=4
            while d<=bound:
                assert all(d-a not in long for a in short), ("dyadic cycle",d,w)
                d*=2
            M=M|P
        g[x][y]=g[y][x]=M
        for i in (x,y):
            if i>1 and len(g[i])==2:
                todo.append(i)
    assert series==n-2 and parallel==m-n+1
    assert set(g[0])=={1} and set(g[1])=={0}
    A=g[0][1]
    stats=(n,m,sorted(deg.items()),longest,series,parallel,girth,maxcycle,len(A),min(A),max(A))
    return digest.hexdigest(),stats,A


if __name__=="__main__":
    with Path(sys.argv[1]).open(encoding="ascii") as f:
        code,stats,A=verify(tuple(map(int,line.split())) for line in f)
    print(code,stats)
    print("dyadic cycles: none")
