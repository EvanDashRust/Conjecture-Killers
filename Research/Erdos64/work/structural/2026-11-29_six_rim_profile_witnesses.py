"""Independently construct actual simple cycles for all 217,800 period-six models."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import runpy, ctypes

here=Path(__file__).resolve().parent
profiles=runpy.run_path(str(here/'2026-11-29_six_rim_profiles.py'))
first=profiles['build']()
def path(a,b):
    inc=1 if a<b else -1
    return list(range(a,b+inc,inc))

def witness(p,h,far):
    P=lambda t:6*(t//6)+p[t%6]
    for i in range(6):
        l=i+h
        if not far or i%2==l%2:
            outer=[(0,t) for t in path(i,l)]
            inner=[(1,t) for t in path(P(l),P(i))]
            if not (len(outer)+len(inner))&(len(outer)+len(inner)-1):
                return outer+inner
        for j,k in combinations(range(i+1,l),2):
            if far and ((i%2+j%2+k%2+l%2)!=2 or i%2==j%2):continue
            seq=sorted((i,j,k,l),key=P)
            edges={a:b for x,y in zip(seq[::2],seq[1::2]) for a,b in ((x,y),(y,x))}
            r=edges[j];s=edges[i]
            if r==i:continue
            cy=[(0,t) for t in path(i,j)]+[(1,t) for t in path(P(j),P(r))]
            cy += [(0,t) for t in path(r,s)]+[(1,t) for t in path(P(s),P(i))]
            if not len(cy)&(len(cy)-1):return cy

counter=Counter()
groups={}
for D in profiles['profiles']():
    groups.setdefault(frozenset(x%6 for x in D),[]).append(D)
for b in [*range(-42,43),*range(600,606)]:
    for mask,options in groups.items():
        target=frozenset((a-b)%6 for a in range(6) if a not in mask)
        for A,B in product(options,groups.get(target,[])):
            p=(A[0],B[0]+b,A[1],B[1]+b,A[2],B[2]+b)
            h=first((ctypes.c_int*6)(*p),8,b>=600)
            cy=witness(p,h,b>=600)
            assert cy and len(set(cy))==len(cy)
            for (a,x),(c,y) in zip(cy,cy[1:]+cy[:1]):
                if a==c:assert abs(x-y)==1
                elif a==0:assert y==6*(x//6)+p[x%6]
                else:assert x==6*(y//6)+p[y%6]
            counter[len(cy)]+=1
print('certified simple cycle length counts',dict(sorted(counter.items())))
