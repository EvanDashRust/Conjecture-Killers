"""Check coverage by actual disjoint three-lane charts for two prescribed edges."""
import argparse
from collections import Counter
from itertools import combinations, product
import json
from check_primitive_torso import BASE, sites, unpack


def allowed_roots(g):
    n=len(g)
    edges=[(i,j) for i in range(n) for j in sites(g[i]) if i<j]
    regular=set(edges)
    # Every cut appears in the orientation containing vertex zero.
    for mask in range(1,(1<<n)-1,2):
        if not 3<=mask.bit_count()<=n-3:
            continue
        if sum((g[i]&~mask).bit_count() for i in sites(mask))>3:
            continue
        cut={edge for edge in edges if ((mask>>edge[0])^(mask>>edge[1]))&1}
        if len(cut)<3:
            return edges,set()
        regular-=cut
    return edges,regular


def covered(g,edges,e):
    n=len(g)
    s,t=e
    left=tuple(sites(g[s]&~(1<<t)))
    right=tuple(sites(g[t]&~(1<<s)))
    if set(left)&set(right):
        return None
    boundary=sum(1<<u for u in (s,t,*left,*right))
    idx={edge:i for i,edge in enumerate(edges)}
    def channels(a,b):
        def walk(v,seen,used):
            if (g[v]>>b)&1:
                yield seen,used|1<<idx[tuple(sorted((v,b)))]
            for w in sites(g[v]&~(boundary|seen)):
                yield from walk(w,seen|1<<w,used|1<<idx[tuple(sorted((v,w)))])
        return list(walk(a,0,0))
    lanes=[channels(a,b) for a in left for b in right]
    by_cell={}
    for omitted in range(4):
        arms=[lanes[i] for i in range(4) if i!=omitted]
        marks=0
        for (p,a),(q,b) in product(arms[0],arms[1]):
            if p&q:
                continue
            for r,c in arms[2]:
                if not (p|q)&r:
                    marks |= a|b|c
        by_cell[omitted]=marks
    return by_cell


def run(n):
    count=Counter()
    missing=[]
    for token in (BASE / f"cub{n:02}.g6").read_bytes().splitlines():
        g=unpack(token)
        edges,eligible=allowed_roots(g)
        if not eligible:
            continue
        for e in sorted(eligible):
            access=covered(g,edges,e)
            if access is None:
                continue
            assert any(access.values())
            for j,f in enumerate(edges):
                if f not in eligible or set(e)&set(f):
                    continue
                count["ordered_pairs"]+=1
                flags=[bool(access[i]&(1<<j)) for i in range(4)]
                if not any(flags):
                    count["no_chart"]+=1
                    if len(missing)<5:
                        missing.append(dict(g6=token.decode(),root=e,other=f))
                elif not ((flags[0] and flags[3]) or (flags[1] and flags[2])):
                    count["no_complementary_pair"]+=1
    print(json.dumps(dict(n=n,counts=dict(count),examples=missing)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("orders",nargs="+",type=int)
    for size in p.parse_args().orders:
        run(size)
