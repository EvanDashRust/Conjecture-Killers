"""Multiwindow maximum-cut constraints for physical prism completions.

For every fixed band of columns, allow the boundary to stop anywhere on each
of the four subdivided rails. The crossing boundary has exactly four edges.
If its interior contains d sites to be matched, at least ceil((d-4)/2)
of the future monochromatic pairs must be internal to that precise band.
"""
from itertools import combinations, product
import json
import sys
from prisms import physical, HERE
sys.path.insert(0,str(HERE.parent/'constructions'/'rotation_deps'))
from pysat.card import CardEnc
from pysat.solvers import Solver


def bands(cols, routes, width):
    k = len(cols)
    for j in range(k):
        for size in range(1,min(width,k-2)+1):
            span = [(j+p)%k for p in range(size)]
            stable = set()
            for i in span:
                stable.update(routes[3*i][1:-1])
            for i in span[:-1]:
                for track in (1,2):
                    stable.update(routes[3*i+track][1:-1])
            left, right = (j-1)%k,span[-1]
            choices = []
            for i,reverse in [(left,True),(right,False)]:
                for track in (1,2):
                    interior = routes[3*i+track][1:-1]
                    if reverse:
                        interior = interior[::-1]
                    choices.append([interior[:m] for m in range(len(interior)+1)])
            for pieces in product(*choices):
                yield stable.union(*pieces)


def run(shape,width=4, seek_global=True, cap=60,avoid_two_hit_eight=False,
        required=(),forbidden_together=()):
    k,seed = shape['k'],shape['seed']
    cols = seed*(k//len(seed))
    edges,adj,col,routes = physical(cols)
    sites = list(range(2*k,len(adj)))
    pairs = [(a,b) for a,b in combinations(sites,2) if col[a]==col[b] and not adj[a]&adj[b]]
    var = {e:i+1 for i,e in enumerate(pairs)}
    nextvar = len(pairs)
    formula = []
    for p in required:
        formula.append([var[tuple(sorted(p))]])
    for e,f in forbidden_together:
        formula.append([-var[tuple(e)],-var[tuple(f)]])
    def cardinal(vs,k,least):
        nonlocal nextvar
        if least and k<=0 or not least and k>=len(vs):
            return
        if k>len(vs) or k<0:
            formula.append([])
            return
        cnf = (CardEnc.atleast if least else CardEnc.atmost)(vs,k,top_id=nextvar)
        nextvar = max(nextvar,cnf.nv)
        formula.extend(cnf.clauses)
    for v in sites:
        vs = [var[e] for e in pairs if v in e]
        formula.append(vs)
        cardinal(vs,1,False)
    for a,b in pairs:
        for c in adj[a]:
            for d in adj[b]:
                other = tuple(sorted((c,d)))
                if other in var and var[other]>var[a,b]:
                    formula.append([-var[other],-var[a,b]])
    if avoid_two_hit_eight:
        # Seven-edge return after traversing the first mate, with precisely
        # one additional admissible mate. All vertices of this path are distinct.
        for a,b in pairs:
            i=var[a,b]
            def close(v,seen,depth,other):
                if v==b:
                    if depth==7 and other:
                        formula.append([-i,-other])
                    return
                if depth==7:return
                for u in adj[v]-seen:
                    close(u,seen|{u},depth+1,other)
                if not other and v not in (a,b):
                    for u in sites:
                        j=var.get(tuple(sorted((v,u))),0)
                        if j>i and u not in seen and u!=b:
                            close(u,seen|{u},depth+1,j)
            close(a,{a},0,0)
    seen = set()
    for st in bands(cols,routes,width):
        if len(st)<=4:
            continue
        key = frozenset(st)
        if key in seen:
            continue
        seen.add(key)
        # Fringes can share sites with adjacent bands. Each inequality belongs
        # to one actual cut, so their conjunction remains necessary.
        vs = [var[e] for e in combinations(sorted(st),2) if e in var]
        cardinal(vs,(len(st)-3)//2,True)
        if formula and not formula[-1]:
            return {'status':'local_empty','band':sorted(st)}
    record = {'windows':len(seen),'clauses':len(formula),'matching_variables':len(pairs)}
    with Solver(name='cadical195',bootstrap_with=formula) as solver:
        for i in range(cap):
            if not solver.solve():
                return dict(record,status='local_unsat' if i==0 else 'cut_unsat',tested=i)
            if not seek_global:
                return dict(record,status='local_sat')
            pattern = set(solver.get_model())
            M = [e for e in pairs if var[e] in pattern]
            sys.path.insert(0,str(HERE.parent/'descent_stage2'))
            from crossing_kernel import maximum
            changed = [x.copy() for x in adj]
            for u,v in M:
                changed[u].add(v)
                changed[v].add(u)
            better,opt,_ = maximum(changed)
            if opt==len(M):
                return dict(record,status='genuine',tested=i+1,n=len(adj),T=edges,M=M,color=col,shape=shape)
            flip = {v for v in range(len(adj)) if col[v]!=better[v]}
            capacity = sum((a in flip)!=(b in flip) for a,b in edges)
            vs = [var[a,b] for a,b in pairs if (a in flip)!=(b in flip)]
            assert sum((a in flip)!=(b in flip) for a,b in M)>capacity
            extra = CardEnc.atmost(vs,capacity,top_id=nextvar)
            nextvar = max(nextvar,extra.nv)
            for clause in extra.clauses:
                solver.add_clause(clause)
    return dict(record,status='cap',tested=cap)


if __name__=='__main__':
    candidates = json.loads((HERE/'ladder_shapes.json').read_text())['shapes']
    limit = int(sys.argv[1])
    result = []
    for i,shape in enumerate(candidates[:limit]):
        answer = run(shape)
        record = dict(index=i,k=shape['k'],seed=shape['seed'],result=answer)
        result.append(record)
        print(i,shape['n'],answer['status'],answer.get('tested',''),flush=True)
        (HERE/'completion_results.json').write_text(json.dumps(result,indent=1)+'\n')
        if answer['status']=='genuine':
            break
