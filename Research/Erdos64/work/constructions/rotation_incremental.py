"""Incremental counterexample search on five-valent port rotations.

An adversarial rotation must supply at least one entirely turning simple
cycle inside each eligible minimum-degree-three subgraph. Generate those
requirements lazily, keeping the SAT clauses defining selected cycle turns.
Only turning cycles and cycles in sparse separating subgraphs are traversed.
"""
from itertools import combinations,permutations
import json,sys,subprocess
from time import perf_counter
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from rotation_search import graphs,HERE
from fused import code_graph
sys.path.insert(0,str(HERE/'rotation_deps'))
from pysat.solvers import Solver


def anchor_double_k44(g,orders,cover,rv):
    """Symmetry break for K4,4 x K2, with the two layers labeled consecutively."""
    assert g==graphs('doubleK44')
    # Each row on the first left part is a Hamilton path on 4,5,6,7,
    # plus the two edges to the layer-switching port. The same permutation
    # of 4,5,6,7 on both layers is a graph automorphism fixing 0.
    # It can place the undirected path at 0 in the identity order.
    ranks=[]
    for v in range(4):
        keys=[]
        for row in orders[v]:
            j=row.index(v+8);p=tuple(row[(j+i)%5]for i in range(1,5))
            keys.append(min(p,p[::-1]))
        labels=sorted(keys)
        ranks.append([labels.index(x)for x in keys])
    cover.add_clause([rv(0,ranks[0].index(0))])
    # Permute 1,2,3 (and their corresponding layer copies) to sort the
    # remaining rows, without changing either the root or its neighbors.
    for v in (1,2):
        for i in range(12):
            for j in range(12):
                if ranks[v][i]>ranks[v+1][j]:
                    cover.add_clause([-rv(v,i),-rv(v+1,j)])


def compare(g,mode,cap=2000,batch=10):
    n=len(g);dyadic=mode.startswith('dyadic');spanning=mode.endswith('_span')
    edges=[(v,w)for v in range(n)for w in sorted(g[v])if v<w]
    eid={edge:i+1 for i,edge in enumerate(edges)}
    def lits(c):
        return tuple(eid[tuple(sorted((v,c[i-1])))]for i,v in enumerate(c))
    def cycles(graph,order=None):
        for root in range(n):
            def dfs(v,p):
                cand=graph[v]
                if len(p)>=2 and order is not None:
                    rs=order[v];j=rs.index(p[-2]);cand=(rs[(j-1)%5],rs[(j+1)%5])
                if root in cand and len(p)>=3 and p[1]<v:
                    if (not dyadic or (len(p)&(len(p)-1))==0) and (order is None or
                         (order[root].index(p[1])-order[root].index(v))%5 in (1,4)):
                        yield p
                for w in cand:
                    if w>root and w not in p:yield from dfs(w,p+(w,))
            yield from dfs(root,(root,))
    orders=[]
    for row in g:
        a,*rest=sorted(list(row)+[-1-i for i in range(5-len(row))])
        orders.append([(a,)+p for p in permutations(rest)if p[0]<p[-1]])
    def rv(v,i):return 1+12*v+i
    cover=Solver(name='cadical195');goodvars={}
    for v in range(n):
        opts=[rv(v,i)for i in range(12)]
        cover.add_clause(opts)
        for a,b in combinations(opts,2):cover.add_clause([-a,-b])
    if mode.endswith('_pin'):
        anchor_double_k44(g,orders,cover,rv)
    def cyclevar(c):
        if c in goodvars:return goodvars[c]
        Var=1+12*n+len(goodvars);goodvars[c]=Var
        for j,v in enumerate(c):
            u,w=c[j-1],c[(j+1)%len(c)]
            cover.add_clause([-Var]+[rv(v,t) for t,o in enumerate(orders[v])
                                    if (o.index(u)-o.index(w))%5 in (1,4)])
        return Var
    def subgraph(es):
        h=[set()for _ in g]
        for e in es:
            u,v=edges[e-1];h[u].add(v);h[v].add(u)
        return h
    def core(es):
        while True:
            hs=subgraph(es);ns={e for e in es if all(len(hs[v])>=3 for v in edges[e-1])}
            if ns==es:return es
            es=ns
    for vs in (() if spanning else combinations(range(n),4)):
        if all(v in g[u]for u,v in combinations(vs,2)):
            es=[eid[a,b] for a,b in combinations(vs,2)]
            cover.add_clause([cyclevar(c) for c in cycles(subgraph(es))])
    selection=[[j+1 for j in range(len(edges))]]
    for u in range(n):
        inc=[eid[tuple(sorted((u,v)))]for v in g[u]]
        if spanning:selection.append(inc)
        for e in inc:
            for ignored in inc:
                if ignored!=e:selection.append([-e]+[x for x in inc if x not in(e,ignored)])
    total=0
    for k in range(cap):
        if not cover.solve():cover.delete();return 'every rotation succeeds',k,total,None
        model=set(cover.get_model());order=[o[next(i for i in range(12)if rv(v,i)in model)]for v,o in enumerate(orders)]
        turn=list(cycles(g,order))
        query=Solver(name='cadical195',bootstrap_with=selection)
        for c in turn:query.add_clause([-e for e in lits(c)])
        for rep in range(batch):
            if not query.solve():
                query.delete()
                if rep==0:cover.delete();return 'obstruction',k,total,order
                break
            es={e for e in query.get_model()if e>0}
            for e in list(es):
                smaller=core(es-{e})
                if spanning and smaller and not all(subgraph(smaller)):continue
                if smaller:es=smaller
            query.add_clause([-e for e in es])
            cover.add_clause([cyclevar(c)for c in cycles(subgraph(es))]);total+=1
        else:query.delete()
    cover.delete();return 'bounded',cap,total,None


def worker(args):
    i,g,mode=args;start=perf_counter();status,k,total,order=compare(g,mode)
    if order:
        m=sum(map(len,g))//2
        (HERE/f'rotation_n{len(g)}_m{m}_{i}_{mode}.json').write_text(json.dumps(order))
    return i,status,k,total,round(perf_counter()-start,2)


if __name__=='__main__':
    spec,mode=sys.argv[1:3]
    if spec.startswith('n='):
        n=int(spec[2:]);cmd=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -qcd5D5 {n}'
        stream=subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',cmd],capture_output=True,text=True,check=True)
        hosts=[code_graph(code)for code in stream.stdout.splitlines()]
    else:hosts=[graphs(spec)]
    print('hosts',len(hosts),'mode',mode,flush=True)
    tasks=[(i,g,mode)for i,g in enumerate(hosts)]
    out=HERE/f'rotation_{spec.replace("=","")}_{mode}_incremental.log'
    with out.open('w')as f,ProcessPoolExecutor(max_workers=min(len(tasks),4))as executor:
        for result in executor.map(worker,tasks):
            print(*result,flush=True);print(*result,file=f,flush=True)
