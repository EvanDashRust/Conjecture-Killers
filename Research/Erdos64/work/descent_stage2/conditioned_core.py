"""Impose *no physical dyadic in T* before testing any matching completion.

Exhaust all length assignments on K4 and the two six-vertex simple cubic cores,
and all surviving same-color matchings
on their subdivision sites. An extendible example must be triangle/square-free
with the displayed cut truly maximum. The necessary port inequality is a
separate reported filter. No assumption of a dyadic in a quotient is used.
"""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
from weighted_series import cycles,dyadic
from verify_crossing import exact_optimum

HERE=Path(__file__).resolve().parent


def matchings(items):
    if not items:
        yield [];return
    x,*rest=items
    for i,y in enumerate(rest):
        for M in matchings(rest[:i]+rest[i+1:]):yield [(x,y)]+M


def classify(V,E):
    rings=[tuple(j for j,p in c) for c in cycles(E)]
    counts=Counter();witness=None
    for W in product((1,2,3),repeat=len(E)):
        counts['weights']+=1
        if any(sum(W[i] for i in ring)%2 for ring in rings):continue
        counts['bipartite_T']+=1
        if any(dyadic(sum(W[i] for i in ring)) for ring in rings):continue
        counts['no_dyadic_in_T']+=1
        mixed=sum(sum(W[i]==1 for i,e in enumerate(E) if v in e) in (1,2) for v in range(V))
        if W.count(3)>mixed:continue
        counts['global_port_bound']+=1
        color={0:0};n=V;es=[];mid=[[],[]]
        while len(color)<V:
            for (u,v),w in zip(E,W):
                if u in color:color[v]=color[u]^(w%2)
                elif v in color:color[u]=color[v]^(w%2)
        for (u,v),w in zip(E,W):
            prev=u
            for k in range(1,w):
                color[n]=color[prev]^1;mid[color[n]].append(n);es.append((prev,n));prev=n;n+=1
            es.append((prev,v))
        if any(len(r)%2 for r in mid):continue
        counts['matchable_parities']+=1
        for ma in matchings(mid[0]):
            for mb in matchings(mid[1]):
                M=ma+mb;all_edges=es+M;counts['matchings']+=1
                a=[set() for _ in range(n)]
                for u,v in all_edges:a[u].add(v);a[v].add(u)
                if any(a[u]&a[v] for u,v in all_edges) or any(len(x&y)>1 for x,y in combinations(a,2)):continue
                counts['triangle_square_free']+=1
                opt,_,_=exact_optimum(n,all_edges)
                if opt!=len(M):continue
                counts['maximum_cut']+=1
                Mset={tuple(sorted(e)) for e in M}
                dyadics=Counter()
                for c in cycles(all_edges):
                    if dyadic(len(c)):
                        k=sum(tuple(sorted(p)) in Mset for j,p in c)
                        dyadics[len(c),k]+=1
                ok=any(k==2 for l,k in dyadics)
                counts['two_matching_edges' if ok else 'fails_dichotomy']+=1
                if witness is None or not ok:
                    witness={'core':E,'weights':W,'edges':all_edges,'matching':M,'dyadics':{str(k):v for k,v in dyadics.items()}}
    return dict(counts),witness


if __name__=='__main__':
    graphs={'K4':(4,list(combinations(range(4),2))),
            'prism':(6,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]),
            'K33':(6,[(u,v) for u in range(3) for v in range(3,6)])}
    result={}
    for name,(V,E) in graphs.items():
        c,w=classify(V,E);print(name,c,flush=True);result[name]={'counts':c,'witness':w}
    (HERE/'conditioned_core_result.json').write_text(json.dumps(result,indent=1)+'\n')
