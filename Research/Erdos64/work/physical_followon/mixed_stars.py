"""Tight hexagons and three length-three arms, with independent exterior ears."""
from itertools import permutations,product,combinations
from functools import cache
from collections import Counter
from pathlib import Path
import json

def block(kind):
    if kind=='hex':
        return 6,[(i,(i+1)%6) for i in range(6)],[(0,2,4),(0,1,3)],list(range(6)),[i%2 for i in range(6)]
    return (8,[(i,6) for i in range(3)]+[(i,i+3) for i in range(3)]+[(i+3,7) for i in range(3)],
            [(0,1,2),(0,1,5)],list(range(6)),[0]*3+[1]*3+[1,0])

@cache
def pair_sums(kind,e,f):
    n,E,*_=block(kind);A=[set() for _ in range(n)]
    for x,y in E:A[x].add(y);A[y].add(x)
    def paths(x,y,used):
        if x==y:yield used;return
        for z in A[x]-used:yield from paths(z,y,used|{z})
    out=set()
    for g in (f,f[::-1]):
        for P in paths(e[0],g[0],{e[0]}):
            for Q in paths(e[1],g[1],{e[1]}):
                if not P&Q:out.add(len(P)+len(Q)-2)
    return out

def local(kind,allow_hex):
    n,E,ports,U,c=block(kind);out=[]
    for b in ports:
        for p in permutations(sorted(set(U)-set(b))):
            es=list(zip(b,p));opts=[]
            for i,(x,y) in enumerate(es):
                if c[x]==c[y]:
                    # Opposite-colored terminals in neighbor.
                    o=[(3,7),(5,7,9)]
                    if allow_hex:o.append((5,))
                else:
                    o=[(4,6,8)]
                    if allow_hex:o.append((4,6))
                    if (kind=='hex' and (x-y)%6==3 or kind=='theta' and x%3!=y%3):
                        o.append((2,))
                opts.append(o)
            for v in product(*opts):
                if v.count((2,))>1:continue
                S={z+a+d for i,j in combinations(range(3),2) for z in pair_sums(kind,es[i],es[j])
                   for a,d in product(v[i],v[j])}
                out.append(dict(kind=kind,b=b,p=p,S=v,dyadic=sorted(S&{4,8,16})))
    return out

if __name__=='__main__':
    logs={}
    for kind,allow in [('theta',True),('hex',True),('theta',False),('hex',False)]:
        rows=local(kind,allow);survive=[r for r in rows if not r['dyadic']]
        print(kind,allow,len(rows),len(survive),'bare fives',Counter(r['S'].count((5,)) for r in survive))
        logs[str((kind,allow))]=dict(configurations=len(rows),survive=survive)
    (Path(__file__).parent/'mixed_stars.json').write_text(json.dumps(logs,indent=1)+'\n')
