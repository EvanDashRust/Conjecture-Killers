"""Exact matching and physical-cut check for the chosen minimum-jump union.
Construct every possible same-color perfect matching containing the two
specified mates. Look for a repair in the induced graph, then find a short
list of literal improving vertex flips for all remaining completions.
"""
import json
from itertools import product,combinations
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent


def main():
    baseline=json.loads((ROOT/'completion_results.json').read_text())[-1]['result']
    adversary=json.loads((ROOT/'jump_adversary.json').read_text())
    E=baseline['T'];c=baseline['color'];n=len(c)
    T=[set() for _ in range(n)]
    for a,b in E:T[a].add(b);T[b].add(a)
    marks={v for v in range(n) if len(T[v])==2}
    fixed=[tuple(e) for e in adversary['required']]
    W={v for v in range(n) if adversary['union_vertex_masks'][7]>>v&1}
    def match(vs):
        if not vs:
            yield ()
            return
        a=min(vs)
        for b in sorted(vs-{a}):
            if T[a]&T[b]:continue
            for tail in match(vs-{a,b}):yield ((a,b),)+tail
    free=marks-set(sum((list(e) for e in fixed),[]))
    subgroups=[list(match({v for v in free if c[v]==s})) for s in (0,1)]
    squarebad=set()
    possible=[(a,b) for a,b in combinations(sorted(marks),2) if c[a]==c[b]]
    for e,f in combinations(possible,2):
        a,b=e;u,v=f
        if (u in T[a] and v in T[b]) or (v in T[a] and u in T[b]):squarebad.add(frozenset((e,f)))
    def powers(pairs):
        adj={a:[(b,0) for b in T[a]&W] for a in W}
        for a,b in pairs:
            adj[a].append((b,1));adj[b].append((a,1))
        answer=set()
        for start in W:
            def dfs(v,seen,m):
                for u,z in adj[v]:
                    if z+m>2:continue
                    if u==start:
                        l=len(seen)
                        if l>=4 and l&(l-1)==0 and m+z==2:answer.add(l)
                    elif u>start and u not in seen:dfs(u,seen|{u},m+z)
            dfs(start,{start},0)
        return tuple(sorted(answer))
    bad=[];cache={};counts=Counter()
    for x,y in product(*subgroups):
        M=tuple(fixed)+x+y
        if any(frozenset(pair) in squarebad for pair in combinations(M,2)):continue
        inside=tuple(sorted((a,b) for a,b in M if a in W and b in W))
        if inside not in cache:cache[inside]=powers(inside)
        objective=cache[inside]
        counts[str(objective)]+=1
        if not objective:bad.append(M)
    # Rebuild the four-edge bands as actual subsets, testing their boundary.
    k=10
    def corridor(a,b):
        for first in T[a]:
            prev=a;v=first;inside=[]
            while v in marks:
                inside.append(v)
                prev,v=v,next(u for u in T[v] if u!=prev)
            if v==b:return inside
        raise ValueError((a,b))
    byband={}
    for i in range(k):
        for size in range(1,5):
            cols=[(i+x)%k for x in range(size)]
            S={v for j in cols for v in (j,j+k)}
            for j in cols:S.update(corridor(j,j+k))
            for row in (0,k):
                for j in cols[:-1]:S.update(corridor(j+row,(j+1)%k+row))
            options=[]
            for row in (0,k):
                for p,q in [(cols[0],(i-1)%k),(cols[-1],(i+size)%k)]:
                    ls=corridor(p+row,q+row)
                    options.append([ls[:j] for j in range(len(ls)+1)])
            for parts in product(*options):
                B=S.union(*parts)
                b=sum((p in B)!=(q in B) for p,q in E)
                assert b==4
                knocked=frozenset(t for t,M in enumerate(bad) if sum((p in B)!=(q in B) for p,q in M)>b)
                if knocked:byband.setdefault(knocked,sorted(B))
    pending=set(range(len(bad)));flips=[]
    while pending:
        cover=max(byband,key=lambda a:len(a&pending))
        assert cover&pending
        flips.append(byband[cover])
        pending-=cover
    # Count the actual powers in every completion that also obeys this small
    # flip family. This yields a rigorous implication for a true maximum cut.
    after=Counter();forced=None
    for x,y in product(*subgroups):
        M=tuple(fixed)+x+y
        if any(frozenset(pair) in squarebad for pair in combinations(M,2)):continue
        if any(sum((p in B)!=(q in B) for p,q in M)>4 for B in flips):continue
        inside=tuple(sorted((a,b) for a,b in M if a in W and b in W))
        after[str(cache[inside])]+=1
        forced=set(inside) if forced is None else forced&set(inside)
    print('square-free completions',dict(counts),'flip certificate size',len(flips),'after flips',dict(after),flush=True)
    out=dict(required=fixed,union=sorted(W),raw_side_matchings=list(map(len,subgroups)),square_free=counts,
             improving_bands=flips,after_bands=after,common_internal_mates=sorted(forced))
    (ROOT/'review'/'adversary_verification.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':main()
