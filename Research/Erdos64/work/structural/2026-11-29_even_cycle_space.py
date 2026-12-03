"""Incidence span of unsigned even circuits modulo an odd prime in cubic graphs."""
from pathlib import Path
from collections import Counter
import sys,runpy
lib=runpy.run_path(str(Path(__file__).with_name('2026-11-29_matching_mod6.py')))

def nullspace(cycles,m,p):
    base={}
    for c in cycles:
        v=[0]*m
        for i in c:v[i]=1
        for j in sorted(base):
            if v[j]:v=[(x-v[j]*y)%p for x,y in zip(v,base[j])]
        if any(v):
            a=next(j for j,x in enumerate(v) if x)
            base[a]=[x*pow(v[a],-1,p)%p for x in v]
    free=[i for i in range(m) if i not in base];vectors=[]
    for f in free:
        x=[0]*m;x[f]=1
        for j in sorted(base,reverse=True):
            x[j]=-sum(a*b for a,b in zip(x,base[j]))%p
        vectors.append(x)
    return vectors

if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        loc=Path(__file__).resolve().parents[1]/'reviewer'/f'cub{n:02}.g6'
        c=Counter();sp=Counter();rat=[]
        for s in loc.read_text().splitlines():
            _,es=lib['decode'](s);cs=lib['cycles'](n,es)
            vs=nullspace([a for a in cs if len(a)%2==0],len(es),3)
            support={e for j,e in enumerate(es) if any(z[j] for z in vs)}
            mindeg=min(sum(i in e for e in support) for i in range(n))
            c[len(vs)]+=1;sp[mindeg]+=1
            if mindeg>=2:rat.append((s,len(vs)))
        print(n,'kernel dimension',c,'support min degree',sp,'dense-support samples',rat[:9],flush=True)
