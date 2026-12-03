"""Exact orientation feasibility in physical triangle expansions of cubic indices."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import argparse,json,sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'constructions'/'rotation_deps'))
sys.path.insert(0,str(HERE.parent/'physical_dichotomy'))
from pysat.solvers import Solver
from blocks import graph6,cycles_paths

def forbidden(l,t):
    n=2*l+t
    lengths=[n]
    if t>=2:lengths.append(n-2)
    if l-t>=2:lengths.append(n+2)
    return any(x>=4 and not x&(x-1) for x in lengths)

def solve(n,E):
    inc=[[] for _ in range(n)]
    for i,(a,b) in enumerate(E,1):
        inc[a].append(i);inc[b].append(-i)
    clauses=[];nvar=len(E)
    for ls in inc:
        while len(ls)<3:
            nvar+=1
            ls.append(nvar)
    edge_vars=nvar
    turns={}
    for v,ls in enumerate(inc):
        clauses.extend([ls,[-u for u in ls]])
        for i,off in enumerate(ls):
            a,b=ls[(i+1)%3],ls[(i+2)%3]
            nvar+=1;y=nvar
            turns[v,abs(off)-1]=y
            clauses.extend([[a,b,y],[-a,-b,y],[-a,b,-y],[a,-b,-y]])
    clauses.append([1])
    scans=[]
    for C in cycles_paths(n,E):
        k=C.bit_count(); legal=[t for t in range(0,k+1,2) if not forbidden(k,t)]
        if not legal:return 'length_'+str(k),None
        if len(legal)==k//2+1:continue
        vs={v for i,(a,b) in enumerate(E) if C>>i&1 for v in (a,b)}
        xs=[turns[v,next(abs(e)-1 for e in inc[v] if not C>>(abs(e)-1)&1)] for v in vs]
        scans.append((len(legal),k,C,xs,legal))
    scans.sort(key=lambda row:row[:3])
    def add_condition(solver,xs,legal):
        nonlocal nvar
        if legal==[0] or legal==[len(xs)]:
            for x in xs:solver.add_clause([x if legal[0] else -x])
            return
        # Full equivalence z_j <=> at least j of the inputs seen so far are true.
        prev=[]
        for x in xs:
            cur=[]
            for j in range(len(prev)+1):
                nvar+=1;y=nvar;cur.append(y)
                # y = a OR (x AND b), with a=False at right, b=True at left.
                a=prev[j] if j<len(prev) else None
                b=prev[j-1] if j else None
                if a is not None:solver.add_clause([-a,y])
                solver.add_clause([-x,y]+([-b] if b is not None else []))
                solver.add_clause([-y,x]+([a] if a is not None else []))
                if b is not None:solver.add_clause([-y,b]+([a] if a is not None else []))
            prev=cur
        for t in range(0,len(xs)+1,2):
            if t not in legal:
                solver.add_clause(([-prev[t-1]] if t else [])+([prev[t]] if t<len(xs) else []))
    with Solver(name='g4',bootstrap_with=clauses) as solver:
        while solver.solve():
            model=solver.get_model();bits={x for x in model if x>0}
            found=None
            for row in scans:
                if sum(x in bits for x in row[3]) not in row[4]:
                    found=row;break
            if found is None:return 'candidate',[int(i+1 in bits) for i in range(edge_vars)]
            add_condition(solver,found[3],found[4])
        return 'orientation_unsat',None

def run():
    cli=argparse.ArgumentParser();cli.add_argument('orders',nargs='+',type=int);args=cli.parse_args()
    report={}
    for n in args.orders:
        hist=Counter();samples=[]
        for idx,d in enumerate((HERE.parent/'reviewer'/f'cub{n:02d}.g6').read_text().splitlines()):
            _,E=graph6(d);res,ori=solve(n,E);hist[res]+=1
            if ori is not None:
                samples.append(dict(index=idx,graph6=d,orientation=ori))
                break
        report[n]=dict(counts=dict(hist),samples=samples)
        print(n,dict(hist),samples[:1],flush=True)
    (HERE/('triangle_orientation_'+'_'.join(map(str,args.orders))+'.json')).write_text(json.dumps(report,indent=1)+'\n')
if __name__=='__main__':run()
