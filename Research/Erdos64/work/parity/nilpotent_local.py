"""Dyadic-charge theta and dumbbell wedges force commutation in nilpotent lifts."""
from itertools import combinations
from pathlib import Path
from class2_local import catalogue,pivots
from winding_twist_pair import graph6,LIB,bits,path_list
from integer_pole_cuts import basis
from math import prod
import json,sys

def local(typ):
    chords,theta=catalogue(typ)
    cert=[dict(kind='theta',paths=P,wedge=w) for L,D in theta.items()if not sum(L)&(sum(L)-1) for w,P in D.items()]
    g=graph6(LIB[typ]);n=len(g);C=[]
    def dfs(p):
        u=p[-1]
        for v in bits(g[u]):
            if v==p[0]and len(p)>=3 and p[1]<u:C.append(p.copy())
            if v>p[0]and v not in p:dfs(p+[v])
    for u in range(n):dfs([u])
    def vec(P):
        es=list(zip(P,P[1:]+P[:1]))
        return [int((a,b)in es)-int((b,a)in es) for a,b in chords]
    got=set()
    for A,B in combinations(C,2):
        X,Y=set(A),set(B)
        if X&Y:continue
        av,bv=vec(A),vec(B)
        w=tuple(av[i]*bv[j]-av[j]*bv[i] for i,j in combinations(range(len(av)),2))
        if w in got:continue
        for a in A:
            for b in B:
                for s in path_list(g,set(range(n))-(X|Y)|{a,b},a,b):
                    cost=len(A)+len(B)+2*(len(s)-1)
                    if cost&(cost-1):continue
                    cert.append(dict(kind='dumbbell',paths=[A,s,B],wedge=w));got.add(w);break
                if w in got:break
            if w in got:break
    rows=[q['wedge']for q in cert];d=len(chords)*(len(chords)-1)//2;H=basis(rows,d)
    print(typ,'circuits',len(C),'dumbbell wedges',len(got),'rank',len(H),'target',d,'index',prod(v[i]for i,v in enumerate(H))if len(H)==d else None,flush=True)
    Path(__file__).with_name('nilpotent_'+typ+'_dyadic.json').write_text(json.dumps({'chords':chords,'certificates':cert}))
    return rows
if __name__=='__main__':
    for name in sys.argv[1:]:local(name)
