"""Look for a cubic skeleton that excludes the distance-31 numerical banks with bare slots."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache

from three_cut_substitution import BASE,atomic,cycles,sites,unpack
from planar_port_extremum import DYADIC,LONG,SHORT

DYBITS=sum(1<<d for d in DYADIC)
CAP=(1<<129)-1


@lru_cache(None)
def sums(h,c):
    if not h+c:
        return 1
    base,bank=(sums(h-1,c),LONG) if h else (sums(h,c-1),SHORT)
    result=0
    for v in bank:
        result|=base<<v
    return result&CAP


@lru_cache(None)
def guaranteed(l,h,c,remaining):
    if not (sums(h,c)<<l)&DYBITS:  # all remaining slots may stay bare
        return False
    if remaining==0:
        return True
    return all(guaranteed(l,h+a,c+b,remaining-1) for a,b in ((0,0),(0,1),(1,0)))


def avoiding(graph):
    rows=list(cycles(graph,0))
    rows.sort(key=len)
    at=[[] for _ in graph]
    for k,row in enumerate(rows):
        for i,v in enumerate(row):
            at[v].append((k,graph[v]&~((1<<row[i-1])|(1<<row[(i+1)%len(row)]))))
    order=[]
    free=[len(r) for r in rows]
    while len(order)<len(graph):
        def score(v):
            hist=Counter(free[k] for k,_ in at[v])
            return tuple(hist[j] for j in range(1,len(graph)+1))
        v=max((v for v in range(len(graph)) if v not in order),key=score)
        order.append(v)
        for k,_ in at[v]:
            free[k]-=1
    h=[0]*len(rows)
    c=[0]*len(rows)
    free=[len(r) for r in rows]
    values=[None]*len(graph)
    def rec(i):
        if i==len(order):
            return tuple(values)
        v=order[i]
        for k,_ in at[v]:
            free[k]-=1
        for t in (0,*(1<<x for x in sites(graph[v]))):
            hits=[(k,int(bool(t and t!=missing)),int(bool(t and t==missing))) for k,missing in at[v]]
            if any(guaranteed(len(rows[k]),h[k]+x,c[k]+y,free[k]) for k,x,y in hits):
                continue
            for k,x,y in hits:
                h[k]+=x
                c[k]+=y
            values[v]=t.bit_length()-1
            result=rec(i+1)
            if result is not None:
                return result
            for k,x,y in hits:
                h[k]-=x
                c[k]-=y
        for k,_ in at[v]:
            free[k]+=1
        return None
    return rec(0)


def run(n):
    seen=0
    for t in (BASE/f'cub{n:02}.g6').read_bytes().splitlines():
        g=unpack(t)
        if not atomic(g):
            continue
        seen+=1
        a=avoiding(g)
        if a is not None:
            print('numerical survivor; needs planarity check',t.decode(),a)
            return
    print(n,'all',seen,'atomic skeletons admit a numerical dyadic in every decoration',flush=True)


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('n',nargs='+',type=int)
    for n in p.parse_args().n:
        run(n)
