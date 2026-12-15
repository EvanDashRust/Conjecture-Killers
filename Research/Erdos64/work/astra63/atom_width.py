"""Exact width-three recognition on small decorated atoms via vertex elimination."""
from functools import cache
from itertools import combinations
from three_cut_language import ATOMS

@cache
def width3(g):
    if not g:
        return True
    vertices=[v for v,row in enumerate(g) if 0<=row and row.bit_count()<=3]
    if not vertices:
        return all(row<0 for row in g)
    for v in vertices:
        N=[u for u in range(len(g)) if g[v]>>u&1]
        safe=len(N)<=2 or any(g[a]>>b&1 for a,b in combinations(N,2))
        a=list(g)
        for u in N:
            a[u]=(a[u]|g[v])&~((1<<u)|(1<<v))
        a[v]=-1
        if width3(tuple(a)):
            return True
        if safe:
            return False
    return False

@cache
def decorated(name,expanded):
    edges=ATOMS[name]
    nodes=sorted({v for e in edges for v in e})
    nxt=len(nodes)
    ids={}
    inside=[]
    for u in nodes:
        adj=sorted(v if w==u else w for w,v in edges if u in (w,v))
        if u not in expanded:
            ids[u]={v:u for v in adj}
            continue
        verts=(u,nxt,nxt+1)
        nxt+=2
        ids[u]=dict(zip(adj,verts))
        inside+=list(combinations(verts,2))
    inside += [(ids[u][v],ids[v][u]) for u,v in edges]
    g=[0]*nxt
    for u,v in inside:
        g[u]|=1<<v
        g[v]|=1<<u
    answer=width3(tuple(g))
    width3.cache_clear()
    return answer

if __name__=="__main__":
    for name in ATOMS:
        n=max(max(e) for e in ATOMS[name])+1
        print(name,[sum(decorated(name,frozenset(s)) for s in combinations(range(n),j)) for j in range(n+1)])
