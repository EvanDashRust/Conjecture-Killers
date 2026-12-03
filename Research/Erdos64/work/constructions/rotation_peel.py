"""Min-3 subgraphs which admit no fully turning closed walk, over all rotations.

A set of edges contains such a walk iff it has a nonempty subset in which
each edge has a partner at both ends. A partner uses a cyclicly consecutive
port. Repeatedly trimming unpartnered edges gives the maximal such subset.
"""
from itertools import combinations, permutations
from pathlib import Path
import json, subprocess, sys
from time import perf_counter
from concurrent.futures import ProcessPoolExecutor
from rotation_incremental import Solver, graphs, code_graph, HERE


def compare(g, span=False, cap=2000, batch=6):
    n=len(g)
    edges=[(u,v) for u,r in enumerate(g) for v in sorted(r) if u<v]
    ids={edge:i+1 for i,edge in enumerate(edges)}
    def eid(v,w):
        return ids[tuple(sorted((v,w)))]
    orders=[]
    for row in g:
        a,*rest=sorted(list(row)+[-1-i for i in range(5-len(row))])
        orders.append([(a,)+p for p in permutations(rest) if p[0]<p[-1]])
    def rv(v,i):
        return 1+12*v+i
    cover=Solver(name='cadical195')
    high=12*n
    for v in range(n):
        opts=[rv(v,i) for i in range(12)]
        cover.add_clause(opts)
        for a,b in combinations(opts,2):
            cover.add_clause([-a,-b])
    def projs(o,v,w):
        j=o.index(w)
        return [eid(v,t) for t in (o[(j-1)%5],o[(j+1)%5]) if t>=0]
    def require_closed(es):
        nonlocal high
        sel={e:high+i+1 for i,e in enumerate(sorted(es))}
        high+=len(sel)
        cover.add_clause(list(sel.values()))
        for e in es:
            for v,w in (edges[e-1],edges[e-1][::-1]):
                cases={}
                for i,o in enumerate(orders[v]):
                    t=tuple(sorted(sel[z] for z in projs(o,v,w) if z in es))
                    cases.setdefault(t,[]).append(rv(v,i))
                # A two-literal local implication for each excluded assignment.
                for t,options in cases.items():
                    for x in options:
                        cover.add_clause([-sel[e],-x,*t])
    selection=[list(range(1,len(edges)+1))]
    incident=[[eid(v,w) for w in r]for v,r in enumerate(g)]
    for inc in incident:
        if span: selection.append(inc)
        for a in inc:
            for b in inc:
                if a!=b: selection.append([-a]+[e for e in inc if e not in (a,b)])
    def prune(degrees,es):
        while True:
            keep={e for e in es if degrees(e,es)}
            if keep==es:return es
            es=keep
    def min3(e,s):
        return all(sum(t in s for t in incident[v])>=3 for v in edges[e-1])
    if not span:
        for vs in combinations(range(n),4):
            if all(v in g[u] for u,v in combinations(vs,2)):
                require_closed({eid(u,v) for u,v in combinations(vs,2)})
    total=cut=0
    for k in range(cap):
        if not cover.solve():
            cover.delete();return 'all peelable',k,total,cut,None
        model=set(cover.get_model())
        order=[o[next(i for i in range(12) if rv(v,i) in model)]for v,o in enumerate(orders)]
        partners={e:[projs(order[v],v,w) for v,w in (edge,edge[::-1])] for e,edge in enumerate(edges,1)}
        def supported(e,s):
            return all(any(t in s for t in side) for side in partners[e])
        query=Solver(name='cadical195',bootstrap_with=selection)
        found=0
        while found<batch and query.solve():
            es={e for e in query.get_model() if e>0}
            for e in list(es):
                short=prune(min3,es-{e})
                if short and (not span or all(any(t in short for t in r)for r in incident)):
                    es=short
            stuck=prune(supported,es)
            if stuck:
                for e in list(stuck):
                    short=prune(supported,stuck-{e})
                    if short:stuck=short
                query.add_clause([-e for e in stuck]);cut+=1
            else:
                found+=1;total+=1
                query.add_clause([-e for e in es]);require_closed(es)
        query.delete()
        if not found:
            cover.delete();return 'no peelable subgraph',k,total,cut,order
    cover.delete();return 'bounded',cap,total,cut,None


def worker(args):
    g,span=args;start=perf_counter()
    res,k,h,c,order=compare(g,span)
    return res,k,h,c,round(perf_counter()-start,2),order

if __name__=='__main__':
    spec=sys.argv[1];span='span' in sys.argv
    if spec.startswith('n='):
        n=int(spec[2:])
        cmd=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -qcd5D5 {n}'
        run=subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',cmd],capture_output=True,text=True,check=True)
        hosts=[code_graph(code) for code in run.stdout.splitlines()]
    else: hosts=[graphs(spec)]
    tag=spec.replace('=','')+('_span'if span else '')
    with (HERE/f'peel_{tag}.log').open('w') as f, ProcessPoolExecutor(max_workers=min(4,len(hosts)))as pool:
        for i,(s,k,h,c,t,o) in enumerate(pool.map(worker,[(g,span)for g in hosts])):
            print(i,s,k,h,c,t,flush=True);print(i,s,k,h,c,t,file=f,flush=True)
            if o:(HERE/f'peel_{tag}_{i}.json').write_text(json.dumps(o))
