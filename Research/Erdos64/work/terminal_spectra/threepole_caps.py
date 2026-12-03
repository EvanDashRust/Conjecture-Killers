"""Test equality-rigid two-port caps made by double joining two dyadic-free three-poles."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations,combinations_with_replacement,permutations,product
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
TOKENS={'triangle':'Bw','seven_a':'FANTO','seven_b':'FCS~?','fifteen':'N???GgIcAOEAIA`OGS?'}
def graph(token):
    n=ord(token[0])-63
    stream=''.join(f'{ord(x)-63:06b}' for x in token[1:])
    ed=[(a,b) for b in range(n) for a in range(b) if stream[b*(b-1)//2+a]=='1']
    adj=[[] for _ in range(n)]
    for i,(a,b) in enumerate(ed):
        adj[a].append((b,i));adj[b].append((a,i))
    ports=[i for i,A in enumerate(adj) if len(A)==2]
    assert len(ports)==3 and all(len(A) in (2,3) for A in adj)
    return ed,adj,ports

@cache
def prepared(name):
    E,adj,P=graph(TOKENS[name])
    n=len(adj)
    paths={};circles=set()
    for a in range(n):
        def visit(v,seen,mask):
            for w,k in adj[v]:
                if w==a and seen.bit_count()>=3:circles.add(mask|(1<<k))
                if w>a and not seen>>w&1:
                    visit(w,seen|(1<<w),mask|(1<<k))
        visit(a,1<<a,0)
    assert all(m.bit_count()&(m.bit_count()-1) for m in circles)
    for i,j in combinations(range(3),2):
        def path(v,seen,mask):
            if v==P[j]:yield mask;return
            for w,k in adj[v]:
                if not seen>>w&1:yield from path(w,seen|(1<<w),mask|(1<<k))
        paths[i,j]=list(path(P[i],1<<P[i],0))
    groups=defaultdict(list);best={}
    for c in range(1<<n):
        s=tuple(c>>v&1 for v in P)
        m=sum(1<<i for i,(a,b) in enumerate(E) if not((c>>a^c>>b)&1))
        d=m.bit_count()
        if d<best.get(s,999):best[s]=d;groups[s].clear()
        if d==best[s]:groups[s].append((c,m))
    types={}
    for s,choices in groups.items():
        compact=Counter()
        for c,m in choices:
            menus=tuple(tuple(sorted(set((r.bit_count(),(r&m).bit_count()) for r in paths[i,j])))
                        for i,j in combinations(range(3),2))
            compact[menus]+=1
        types[s]=compact
    return best,types

PAIRS=list(combinations(range(3),2))
def dyad(n):return n>=4 and not n&(n-1)

@cache
def hits(A,B,offset,mono):
    return any(dyad(a+b+offset) and i+j+mono in (0,2) for a,i in A for b,j in B)

def run():
    results=[]; survivors=[];summary=Counter()
    for l,r in combinations_with_replacement(TOKENS,2):
        bl,L=prepared(l);br,R=prepared(r)
        for perm in permutations(range(3)):
            best=999;cases=[]
            for s,t in product(bl,br):
                if s[0]:continue
                m=tuple(int(s[i]==t[perm[i]]) for i in range(3))
                cost=bl[s]+br[t]+sum(m)
                if cost<best:cases.clear();best=cost
                if cost==best:cases.append((s,t,m))
            cnt=Counter()
            for s,t,m in cases:
                for (A,na),(B,nb) in product(L[s].items(),R[t].items()):
                    z=na*nb
                    cnt['optima']+=z
                    for e in range(3):
                        if not m[e]:continue
                        cnt['distinguished_mate']+=z
                        avoid=True;shifted=True
                        for u,(i,j) in enumerate(PAIRS):
                            v=PAIRS.index(tuple(sorted((perm[i],perm[j]))))
                            if e not in (i,j):
                                if hits(A[u],B[v],2,m[i]+m[j]):avoid=False
                            elif hits(A[u],B[v],4,m[i]+m[j]):shifted=False
                        if avoid:cnt['inside_free']+=z
                        if shifted and avoid:
                            cnt['cap']+=z
                            survivors.append((l,r,perm,s,t,m,e))
            results.append(dict(left=l,right=r,permutation=perm,optimum=best,counts=dict(cnt)))
            summary.update(cnt)
    print('labeled closures',len(results),'counts',dict(summary))
    (HERE/'threepole_caps.json').write_text(json.dumps(dict(cases=results,survivors=survivors),indent=1)+'\n')
if __name__=='__main__':run()
