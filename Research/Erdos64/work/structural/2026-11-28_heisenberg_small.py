"""Classify radius-four obstructions to a 16-cycle at commutator orders 2,3."""
from itertools import combinations,product
import importlib.util
from pathlib import Path
base=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('hexagonal',base/'2026-11-28_hexagonal.py')
hexagonal=importlib.util.module_from_spec(spec);spec.loader.exec_module(hexagonal)

def neighbors(p,m):
    x,y,k,t=p
    s=1-2*t
    return [(x,y,k,1-t),(x+s,y,k,1-t),(x,y+s,(k+x*s)%m,1-t)]

def cycles(m):
    o=(0,0,0,0)
    def visit(path):
        if len(path)==16:
            if o in neighbors(path[-1],m):yield tuple(path)
            return
        for v in neighbors(path[-1],m):
            if v not in path:yield from visit(path+[v])
    yield from visit([o])

def obstructions(path,m):
    diff=set()
    for (x,y,k,t),(u,v,l,s) in combinations(path,2):
        if t!=s or (u-x)%m or (v-y)%m:continue
        dx=(u-x)//m;dy=(v-y)//m
        if not dx and not dy:continue
        assert hexagonal.norm(m*dx,m*dy)<=4
        # In g1^{-1}g2 the central correction x*(v-y) vanishes mod m.
        diff.add((dx,dy,(l-k)%m))
    return diff

def collapse(row,relation,m):
    a,b,c=relation
    x,y,k=row
    if not hexagonal.divides((a,b),(x,y)):return False
    mult=x//a if a else y//b
    return (k-mult*c)%m==0

def quotient(m,a,b,h,ka,kb):
    # Periods (m*a,0,ka) and (m*h,m*b,kb); central period m.
    def canon(v):
        x,y,k,t=v
        q,y=divmod(y,m*b)
        x-=q*m*h;k-=q*kb
        q,x=divmod(x,m*a);k-=q*ka
        return x,y,k%m,t
    def number(v):
        x,y,k,t=canon(v)
        return 2*(m*(m*a*y+x)+k)+t
    vset=product(range(m*a),range(m*b),range(m),range(2))
    adj=[set() for _ in range(2*m**3*a*b)]
    for v in vset:
        adj[number(v)]={number(w) for w in neighbors(v,m)}
    return adj

if __name__=='__main__':
    for m in [2,3]:
        r=4//m
        directions={(a,b,k) for a in range(-r,r+1) for b in range(-r,r+1) for k in range(m)
                    if 0<hexagonal.norm(a,b)<=r and (a>0 or (a==0 and b>0))}
        options={}
        for path in cycles(m):
            dif=obstructions(path,m)
            good=frozenset(v for v in directions if not any(collapse(e,v,m) for e in dif))
            options.setdefault(good,path)
        pending=directions.copy()
        while pending:
            pick=max(options,key=lambda pair:len(pair&pending))
            if not (pending&pick):break
            print(m,'template',options[pick]);pending-=pick
        print(m,'uncovered rank-one periods',sorted(pending))
        misses=[];tested=0
        for a in range(1,r*r+1):
            for b in range(1,r*r//a+1):
                for h,ka,kb in product(range(a),range(m),range(m)):
                    test=quotient(m,a,b,h,ka,kb)
                    tested+=1
                    if not hexagonal.has_cycle(test,16):misses.append((a,b,h,ka,kb))
        print(m,'finite quotients checked',tested,'without C16',misses)
