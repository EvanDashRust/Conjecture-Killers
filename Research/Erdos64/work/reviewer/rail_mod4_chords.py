"""Fixed-size SAT calibration of two spanning rails with a spare perfect matching."""
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"constructions"/"rotation_deps"))
from pysat.solvers import Solver


def run(n,m, require_3conn=True):
    size=n+m
    rail=[(0,i) for i in range(n)]+[(1,i) for i in range(m)]
    def fixed(i,j):
        return rail[i][0]==rail[j][0] and abs(rail[i][1]-rail[j][1])==1
    spare=[]
    for i,j in combinations(range(size),2):
        if rail[i][0]==rail[j][0] and (j-i<5 or (j-i)%4!=1):
            continue
        spare.append((i,j))
    inc=[[k for k,(i,j) in enumerate(spare,1) if u in (i,j)] for u in range(size)]
    clauses=[]
    for menu in inc:
        clauses.append(menu)
        clauses.extend((-i,-j) for i,j in combinations(menu,2))
    clauses.append([k for k,(i,j) in enumerate(spare,1) if rail[i][0]==rail[j][0]])
    for (k,(a,b)),(p,(c,d)) in combinations(enumerate(spare,1),2):
        if len({a,b,c,d})<4:
            continue
        bad=(fixed(a,c) and fixed(b,d)) or (fixed(a,d) and fixed(b,c))
        if rail[a][0]==rail[b][0]==rail[c][0]==rail[d][0] and a<c<b<d:
            bad|=(c-a)%2==0
        if rail[a][0]!=rail[b][0] and rail[c][0]!=rail[d][0] and a<c and b>d:
            bad|=(c-a+b-d-2)%4!=0
        if bad:
            clauses.append((-k,-p))
    l,r=size,size+1
    baseline=[(i,i+1) for i in range(size-1) if fixed(i,i+1)]
    baseline += [(l,0),(l,n),(r,n-1),(r,size-1)]
    visits=0
    with Solver(name="g4",bootstrap_with=clauses) as sat:
        while sat.solve():
            chosen=[k for k in sat.get_model() if k>0]
            visits+=1
            g=[[] for i in range(size+2)]
            for a,b,k in [(*edge,0) for edge in baseline]+[(*spare[k-1],k) for k in chosen]:
                g[a].append((b,k))
                g[b].append((a,k))
            def witness(v,used,extra,depth):
                if v==n:
                    if used>>r&1 and (depth+1-(size+2))%4:
                        return extra
                    return None
                for w,k in g[v]:
                    if not used>>w&1:
                        res=witness(w,used|1<<w,extra+((k,)if k else ()),depth+1)
                        if res is not None:
                            return res
            # Start with l--0 and finish with n--l; both are forced.
            proof=witness(0,(1<<l)|1,(),1)
            if proof is not None:
                assert proof
                sat.add_clause([-x for x in proof])
                continue
            if require_3conn:
                g[l].append((r,-1))
                g[r].append((l,-1))
                valid=True
                for cut in combinations(range(size+2),2):
                    rest=set(range(size+2))-set(cut)
                    todo=[min(rest)];reach=set(todo)
                    while todo:
                        for w,_ in g[todo.pop()]:
                            if w in rest and w not in reach:
                                reach.add(w);todo.append(w)
                    if reach!=rest:
                        valid=False
                        break
                if not valid:
                    sat.add_clause([-k for k in chosen])
                    continue
            return [spare[k-1] for k in chosen],visits
        return None,visits


if __name__=="__main__":
    args=list(map(int,sys.argv[1:]))
    for q in args:
        total=0
        for n in range(1,q//2+1):
            ans,tested=run(n,q-n)
            total+=tested
            if ans:
                print("countermodel",n,q-n,ans,flush=True)
                sys.exit(0)
        print(q,"UNSAT; explicit matches visited",total,flush=True)
