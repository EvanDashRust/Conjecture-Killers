"""Local finite implication for arbitrarily long prisms and embedded strips.

Delete the two exterior columns after preserving the subdividing fringe of each
of their four joining rails. Enumerate same-color internal pairs, impose the
actual four-edge cut for every sub-band and its flexible fringes. An UNSAT
instance proves that the exterior cannot simultaneously preserve this global
maximum cut and avoid every visible dyadic with two removed edges.
"""
from collections import Counter
from itertools import combinations, product
import json
import sys
from complete import CardEnc, Solver
from prisms import HERE, dyadic, physical


def crossing_witness(adj,e,f):
    """Start with e. Return a simple closing path through f using only T otherwise."""
    start,goal=e
    a,b=f
    def walk(v,visited,route,used_f):
        if v==goal:
            return route if used_f and dyadic(len(route)) else None
        ns = adj[v]
        extra = b if v==a else a if v==b else None
        for u in (*ns,extra) if extra is not None else ns:
            if u in visited:
                continue
            route.append(u)
            visited.add(u)
            result=walk(u,visited,route,used_f or u==extra)
            if result is not None:
                return result
            visited.remove(u)
            route.pop()
        return None
    return walk(start,{start},[start],False)


def patch(records):
    """r0 is outside. In the last record a,b are the right fringe lengths."""
    cnt=len(records)-1
    adj={}
    marked=set()
    routes={}
    for i in range(1,cnt+1):
        for row in range(2):
            adj[2*i+row]=set()
    nxt=2*cnt+2
    def add(key,a,b,length):
        nonlocal nxt
        inner=list(range(nxt,nxt+length-1))
        nxt+=length-1
        marked.update(inner)
        for v in inner:
            adj[v]=set()
        route=[a,*inner,b]
        for u,v in zip(route,route[1:]):
            if u is not None and v is not None:
                adj[u].add(v)
                adj[v].add(u)
        routes[key]=inner
    for i,(r,a,b) in enumerate(records):
        if i:
            add((i,0),2*i,2*i+1,r)
        for track,w in enumerate((a,b),1):
            add((i,track),2*i+track-1 if i else None,
                (i+1)*2+track-1 if i<cnt else None,w)
    color={}
    for v in adj:
        if v in color:
            continue
        color[v]=0
        todo=[v]
        for u in todo:
            for w in adj[u]:
                if w not in color:
                    color[w]=color[u]^1
                    todo.append(w)
                assert color[w]!=color[u]
    return adj,marked,color,routes


def local_bands(records,routes):
    for j in range(1,len(records)):
        for end in range(j,len(records)):
            stable=set()
            for i in range(j,end+1):
                stable.update(routes[i,0])
            for i in range(j,end):
                for track in (1,2):
                    stable.update(routes[i,track])
            opts=[]
            for track in (1,2):
                for i,reverse in [(j-1,True),(end,False)]:
                    nodes=routes[i,track]
                    if reverse:
                        nodes=nodes[::-1]
                    opts.append([nodes[:h] for h in range(len(nodes)+1)])
            for selected in product(*opts):
                yield stable.union(*selected)


def local(records, forbid_dyadic=True, keep=False):
    adj,marked,color,routes=patch(records)
    pairs=[(a,b) for a,b in combinations(sorted(marked),2)
           if color[a]==color[b] and not adj[a]&adj[b]]
    variables={e:i+1 for i,e in enumerate(pairs)}
    top=len(pairs)
    # A common endpoint is forbidden. So are physically witnessed short cycles.
    clauses=[]
    witnesses={}
    for e,f in combinations(pairs,2):
        if set(e)&set(f):
            clauses.append([-variables[e],-variables[f]])
            continue
        if forbid_dyadic:
            ring=crossing_witness(adj,e,f)
            if ring:
                clauses.append([-variables[e],-variables[f]])
                if keep:
                    witnesses[str((variables[e],variables[f]))]=ring
        else:
            a,b=e
            c,d=f
            if (c in adj[a] and d in adj[b]) or (d in adj[a] and c in adj[b]):
                clauses.append([-variables[e],-variables[f]])
    seen=set()
    budgets=[]
    for band in local_bands(records,routes):
        if len(band)<=4 or frozenset(band) in seen:
            continue
        seen.add(frozenset(band))
        needed=(len(band)-3)//2
        vs=[v for e,v in variables.items() if set(e)<=band]
        if keep:
            budgets.append([sorted(band),needed,vs])
        if len(vs)<needed:
            clauses.append([])
            break
        enc=CardEnc.atleast(vs,needed,top_id=top)
        top=max(top,enc.nv)
        clauses.extend(enc.clauses)
    with Solver(name='cadical195',bootstrap_with=clauses) as solver:
        sat=solver.solve()
        model=set(solver.get_model()) if sat else set()
    ans=dict(feasible=sat,pairs=len(pairs),bands=len(seen))
    if keep:
        ans.update(edges=[(a,b) for a in adj for b in sorted(adj[a]) if a<b],
                   marked=sorted(marked),pairs_by_id=pairs,budgets=budgets,witnesses=witnesses,
                   chosen=[p for p,v in variables.items() if v in model],records=records)
    return ans


def periodic(records,width):
    return [[records[(j+i)%len(records)] for i in range(width+1)] for j in range(len(records))]


def test_shapes(max_width):
    data=json.loads((HERE/'ladder_shapes.json').read_text())['shapes']
    seeds=sorted({tuple(map(tuple,s['seed'])) for s in data},key=lambda x:(len(x),x))
    result=[]
    for seed in seeds:
        outcome=None
        for width in range(1,max_width+1):
            for index,recs in enumerate(periodic(seed,width)):
                z=local(recs)
                if not z['feasible']:
                    positive=local(recs,False)
                    outcome=dict(width=width,offset=index,records=recs,without_dyadic=positive['feasible'])
                    break
            if outcome:
                break
        result.append(dict(seed=seed,outcome=outcome))
        print(seed,outcome,flush=True)
    (HERE/'local_strips.json').write_text(json.dumps(result,indent=1)+'\n')


if __name__=='__main__':
    test_shapes(int(sys.argv[1]))
