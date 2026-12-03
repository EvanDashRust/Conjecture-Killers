"""Search for small one-deficit graphs avoiding the first three dyadic lengths.

Vertex gadgets are singletons, triangles, and Garcia's H7/H15. Their exact
pairwise transit spectra are intervals, so PB constraints are sufficient.
Each intermediate root is a degree-two base vertex: its unused port becomes
the degree-two vertex of the expanded graph.
"""
from pathlib import Path
import sys
import json
import importlib.util
import argparse

base=Path(__file__).resolve().parent
sys.path.insert(0,str(base/'deps'))
import z3
spec=importlib.util.spec_from_file_location('ctl',base/'2026-11-28_root_controls.py')
ctl=importlib.util.module_from_spec(spec);spec.loader.exec_module(ctl)

def gadget(state):
    if state==0:return 1,[],[0,0,0]
    if state==1:return 3,[(0,1),(1,2),(2,0)],[0,1,2]
    edges=[(1,3),(3,4),(4,2),(5,1),(2,6),(3,5),(5,0),(0,6),(6,4)]
    if state<5:return 7,edges,[0,1,2]
    edges=edges+[(x+7,y+7) for x,y in edges]+[(1,8),(2,14),(14,9)]
    return 15,edges,[14,7,0]

def expand(adj,states):
    n=len(adj); coords=[];edges=[];size=0
    for v,sv in enumerate(states):
        nv,internal,ports=gadget(sv)
        if sv>=2:
            central=(sv-2)%3
            portOrder=[central]+[i for i in range(3) if i!=central]
            ports=[ports[portOrder.index(i)] for i in range(3)]
        coords.append(dict(zip(sorted(adj[v]),[size+p for p in ports])))
        edges.extend((size+a,size+b) for a,b in internal)
        size+=nv
    for v in range(n):
        edges.extend((coords[v][w],coords[w][v]) for w in adj[v] if w<v)
    return size,edges

def cycle_exists(adj,q):
    def dfs(path, seen):
        if len(path)==q:return path[0] in adj[path[-1]]
        return any(dfs(path+(w,),seen|{w}) for w in adj[path[-1]] if w>path[0] and w not in seen)
    return any(dfs((v,),{v}) for v in range(len(adj)))

def designs(adj,limit,milliseconds):
    n=len(adj)
    variables=[[z3.Bool(f'x{v}_{s}') for s in range(8)] for v in range(n)]
    solver=z3.Solver()
    solver.set(timeout=milliseconds)
    for row in variables: solver.add(z3.PbEq([(x,1) for x in row],1))
    extra=[(variables[v][s],(0,2,6,6,6,14,14,14)[s]) for v in range(n) for s in range(1,8)]
    for cyc in ctl.cycles(adj):
        m=len(cyc)
        if m>16:continue
        maxes=[];mins=[]
        for i,v in enumerate(cyc):
            turns={cyc[i-1],cyc[(i+1)%m]}
            neighbors=sorted(adj[v])
            long=[k>=len(neighbors) or neighbors[k] not in turns for k in range(3)]
            lo=[0,1]+[2+g for g in long]+[3+2*g for g in long]
            hi=[0,2,6,6,6,14,14,14]
            maxes.extend((variables[v][s],hi[s]) for s in range(1,8))
            mins.extend((variables[v][s],lo[s]) for s in range(1,8))
        for q in (4,8,16):
            if m<=q:
                solver.add(z3.Or(z3.PbLe(maxes,q-m-1),z3.PbGe(mins,q-m+1)))
    while limit>=n:
        solver.add(z3.PbLe(extra,limit-n))
        if solver.check()!=z3.sat:return
        model=solver.model()
        states=[next(s for s,x in enumerate(row) if z3.is_true(model.eval(x))) for row in variables]
        size,edges=expand(adj,states)
        expanded=[set() for _ in range(size)]
        for a,b in edges:expanded[a].add(b);expanded[b].add(a)
        assert len(set(tuple(sorted(e)) for e in edges))==len(edges)
        assert sorted(map(len,expanded))==[2]+[3]*(size-1)
        assert all(not cycle_exists(expanded,q) for q in [4,8,16])
        yield {'order':size,'base':[sorted(x) for x in adj],'states':states,'edges':edges}
        limit=size-1

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('orders',nargs='+',type=int)
    parser.add_argument('--limit',type=int,default=99)
    parser.add_argument('--timeout',type=int,default=6000)
    parser.add_argument('--square-free',action='store_true')
    args=parser.parse_args()
    limit=args.limit
    for n in args.orders:
        graphs=ctl.build_reference(n)
        forms=[a for a in graphs.values() if not args.square_free or not cycle_exists(a,4)]
        print('testing',n,len(forms),flush=True)
        for adj in forms:
            for result in designs(adj,limit,args.timeout):
                print('found',result['order'],n,result['states'],flush=True)
                path=base/f"2026-11-28_root_construction_{result['order']}.json"
                path.write_text(json.dumps(result,indent=2))
                limit=result['order']-1
