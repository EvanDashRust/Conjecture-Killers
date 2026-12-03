"""Exact search for arbitrary polynomial-cut witnesses INSIDE a physical kernel.

For a subcubic graph and branch subset X, let Y be its external neighborhood, d=sum_X(3-deg),
u=e(X), b=3|Y|-e(X,Y). The mixed-bit budget holds iff b+2d+4u<=3.
Thus X is independent. A SAT solver selects it with a cubic slack budget;
every witness is rechecked by integer counting with the original formula.
"""
import json
from pathlib import Path
import sys
import argparse
from verify_realization import solve

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'constructions'/'rotation_deps'))
from pysat.card import CardEnc
from pysat.solvers import Solver


def link_graph(rows, cut):
    n=len(rows); d=n-6; mask=(1<<d)-1
    rr=[sum(1<<v for v in row) for row in rows]
    label=solve([e&mask for e in rr[:d]],[x>>d for x in rr[:d]])+[1<<i for i in range(6)]
    return build_link(rows,label,cut)


def build_link(rows, label, cut, extra=None):
    active=[v for v,l in enumerate(label) if (l&cut).bit_count()%2]
    graph={v:set() for v in active}
    for row in rows:
        inc=[x for x in row if x in graph]
        if len(inc)==2:
            x,y=inc
            assert y not in graph[x]
            graph[x].add(y);graph[y].add(x)
    if extra is not None:
        x,y=extra
        assert y not in graph[x]
        graph[x].add(y);graph[y].add(x)
    return graph


def patch(graph):
    vs=sorted(graph)
    n=len(vs)
    ix={v:i+1 for i,v in enumerate(vs)}
    F=[[ix[v] for v in vs]]
    slack=[]; top=2*n
    for v in vs:
        x=ix[v]; y=x+n
        F.append([-x,-y]);F.append([-y]+[ix[u] for u in graph[v]])
        missing=3-len(graph[v])
        for lit,count in ((x,2*missing),(y,missing)):
            for _ in range(count):
                top+=1;slack.append(top);F.append([-lit,top])
        for u in graph[v]:
            w=ix[u]
            F.append([-x,w+n]);top+=1;slack.append(top);F.append([-y,w,top])
    if len(slack)>3:
        F+=CardEnc.atmost(slack,3,top_id=top).clauses
    with Solver(name='cadical195',bootstrap_with=F) as solver:
        if not solver.solve():
            return None
        chosen=set(solver.get_model())
    X={v for v in vs if ix[v] in chosen}
    Y=set.union(*(graph[v] for v in X))-X
    budget=sum(max(0,len(graph[v]&X)-1) for v in Y)
    assert X and budget>=2*len(X)-1 and all(not (graph[v]&X) for v in X)
    return {'X':sorted(X),'middle_neighbors':sorted(Y),'budget':budget}


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('graph',nargs='?',default=str(HERE/'apex_short_free.json'))
    ap.add_argument('--include-apex-pair',action='store_true')
    args=ap.parse_args()
    rows=json.loads(Path(args.graph).read_text())['B_neighbors_in_A']
    m=len(rows); d=m-6
    cols=[[] for _ in rows]
    for i,row in enumerate(rows):
        for j in row:cols[j].append(i)
    examined=0;found=[]
    from itertools import combinations
    for side,rr in [('A',rows),('B',cols)]:
        ints=[sum(1<<x for x in r) for r in rr]
        labels=solve([r&((1<<d)-1) for r in ints[:d]],[r>>d for r in ints[:d]])+[1<<i for i in range(6)]
        for cut in range(1,64):
            opts=[None]
            if args.include_apex_pair:
                opts+=list(combinations([d+i for i in range(6) if cut>>i&1],2))
            for extra in opts:
                K=build_link(rr,labels,cut,extra)
                w=patch(K);examined+=1
                if w:
                    found.append({'side':side,'cut':cut,'extra':extra,**w})
                    print(f'{side} cut {cut} apex {extra} yields |X|={len(w["X"])}, D={w["budget"]}',flush=True)
                    if len(found)==1:
                        (HERE/'physical_patch.json').write_text(json.dumps(found[0],indent=1))
    print(f'tested {examined} physical cut kernels, found {len(found)} budget witnesses')
