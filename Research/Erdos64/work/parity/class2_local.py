"""All simple thetas, their port lengths and cycle-pair exterior coordinates."""
from itertools import combinations
from collections import defaultdict
from functools import cache
from pathlib import Path
import json,sys
from winding_twist_pair import graph6,LIB,bits,path_list
from class2_theta import find

def catalogue(typ):
    g=graph6(LIB[typ]);n=len(g)
    seen={0};tree=set();todo=[0]
    for a in todo:
        for b in bits(g[a]):
            if b not in seen:seen.add(b);todo.append(b);tree.add(tuple(sorted((a,b))))
    chords=[(a,b) for a in range(n) for b in bits(g[a]) if a<b and (a,b) not in tree]
    def coords(p):
        E=list(zip(p,p[1:]))
        return [int((a,b)in E)-int((b,a)in E) for a,b in chords]
    def wedge(A,B):return tuple(A[i]*B[j]-A[j]*B[i] for i,j in combinations(range(len(A)),2))
    out=defaultdict(dict)
    for a,b in combinations(range(n),2):
        if g[a].bit_count()<3 or g[b].bit_count()<3:continue
        paths=sorted(path_list(g,set(range(n)),a,b),key=lambda x:(len(x),x))
        for P,Q,R in combinations(paths,3):
            if set(P[1:-1])&(set(Q[1:-1])|set(R[1:-1])) or set(Q[1:-1])&set(R[1:-1]):continue
            C=[coords(p) for p in (P,Q,R)]
            w=wedge([x-y for x,y in zip(C[1],C[0])],[x-y for x,y in zip(C[2],C[0])])
            out[tuple(len(p)-1 for p in (P,Q,R))][w]=[P,Q,R]
    return chords,out

def pivots(rows,p=101):
    base={}
    for w in rows:
        x=[v%p for v in w]
        for j in sorted(base):
            if x[j]:x=[(a-x[j]*b)%p for a,b in zip(x,base[j])]
        j=next((i for i,v in enumerate(x)if v),None)
        if j is None:continue
        base[j]=[a*pow(x[j],-1,p)%p for a in x]
    return len(base)
if __name__=='__main__':
    from math import gcd
    typ=sys.argv[1];chords,D=catalogue(typ)
    print('chords',chords,'types',len(D),'wedge rank before',pivots(w for groups in D.values() for w in groups),flush=True)
    cert=[];rows=[]
    for L in sorted(D,key=lambda L:(-len(D[L]),sum(L),L)):
        if not pivots(rows+list(D[L]))>pivots(rows):continue
        if gcd(*L)&(gcd(*L)-1):continue
        word=None
        for t in (16,32,64,128,256):
            if 10*min(L)>t or t>24*max(L):continue
            word=find(L,t,24)
            if word:break
        print(L,'candidates',len(D[L]),'word',len(word)if word else 0,flush=True)
        if word:
            for w,arms in D[L].items():
                rows.append(w);cert.append({'arms':arms,'wedge':w,'word':word,'length':t})
        print('  rank',pivots(rows),flush=True)
    dst=Path(__file__).with_name('class2_'+typ+'_theta.json')
    dst.write_text(json.dumps({'chords':chords,'certificates':cert}));print('complete',len(cert),pivots(rows),flush=True)
