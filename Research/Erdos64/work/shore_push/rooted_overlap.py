"""Test exact length and physical intersections when coupling the two decoders in the same reciprocal cap."""
from collections import deque
from pathlib import Path
import json
import sys

from reciprocal_check import distances,exact_paths


def graph(d):
    m=len(d['cols'])
    adj=[set(m+y for y in ys) for ys in d['cols']]
    adj += [{x for x,ys in enumerate(d['cols']) if y in ys} for y in range(m)]
    s,t=2,m+2
    adj[s].add(t)
    adj[t].add(s)
    lab=d['xlabels']+d['ylabels']
    dec=[]
    for branchclass in (range(m),range(m,2*m)):
        selected={x for x in branchclass if lab[x]&4}
        physical=[set() for _ in adj]
        for mid in set(range(2*m))-set(branchclass):
            ns=selected&adj[mid]
            assert len(ns) in (0,2)
            for x in ns:
                physical[x].add(mid)
                physical[mid].add(x)
        physical[s].remove(t)
        physical[t].remove(s)
        dec.append(physical)
    return s,t,dec


def union_cycles(p,q):
    vs=sorted(set(p)|set(q))
    adj={v:set() for v in vs}
    for route in (p,q):
        for a,b in zip(route,route[1:]):
            adj[a].add(b);adj[b].add(a)
    out=[]
    for s in vs:
        path=[s];visited={s}
        def dfs(v):
            for w in sorted(adj[v]):
                if w==s:
                    if len(path)>2 and path[1]<v:
                        out.append(path[:])
                elif w>s and w not in visited:
                    path.append(w);visited.add(w)
                    dfs(w)
                    visited.remove(w);path.pop()
        dfs(s)
    return out


def check(d):
    s,t,gs=graph(d)
    dist=[distances(g,t) for g in gs]
    results={}
    cache={}
    def routes(i,k):
        key=(i,k)
        if key not in cache:
            cache[key]=[]
            for p in exact_paths(gs[i],s,t,k,set(),dist[i]):
                cache[key].append(p)
                if len(cache[key])==100:
                    break
        return cache[key]
    for n in [8,16,32,64]:
        for k in range(1,n,2):
            if k<dist[0][s] or n-k<dist[1][s]:
                continue
            for p in routes(0,k):
                for q in routes(1,n-k):
                    common=set(p[1:-1])&set(q[1:-1])
                    if not common and 'disjoint' not in results:
                        results['disjoint']=dict(paths=[p,q],length=n)
                    if common and 'failed' not in results:
                        cs=union_cycles(p,q)
                        if not any(len(c)&(len(c)-1)==0 for c in cs):
                            results['failed']=dict(paths=[p,q],length=n,common=sorted(common),
                                                   all_union_cycles=cs)
                    if common and p[1]!=q[1] and p[-2]!=q[-2] and 'interior_failed' not in results:
                        cs=union_cycles(p,q)
                        if not any(len(c)&(len(c)-1)==0 for c in cs):
                            results['interior_failed']=dict(paths=[p,q],length=n,common=sorted(common),
                                                           all_union_cycles=cs)
                    if len(results)==3:return results
    return results


if __name__=='__main__':
    for name in sys.argv[1:]:
        source=Path(name)
        out=check(json.loads(source.read_text()))
        source.with_name(source.stem+'_overlap.json').write_text(json.dumps(out,indent=1)+'\n')
        print(source.stem,{k:(v['length'],[len(c) for c in v.get('all_union_cycles',[])]) for k,v in out.items()})
