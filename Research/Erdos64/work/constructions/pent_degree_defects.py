"""Exact adversarial SAT for simple alternating graphs with deficient ports."""
from itertools import combinations, permutations
from pathlib import Path
import json, sys, subprocess
from rotation_incremental import Solver,code_graph,HERE

def cycles(g,restricted):
    for root in sorted(restricted):
        def dfs(v,p):
            for w in g[v]:
                if w==root and len(p)>=3 and p[1]<v:
                    yield tuple((a,*sorted((p[i-1],p[(i+1)%len(p)]))) for i,a in enumerate(p) if a in restricted)
                elif w not in p and (w not in restricted or w>root):
                    yield from dfs(w,p+(w,))
        yield from dfs(root,(root,))

def solve(g,n,limit=None):
    sat=Solver(name='cadical195'); k=0
    def new():
        nonlocal k
        k+=1
        return k
    orders={}; vs={}; pairs={}
    for v in range(n):
        neigh=sorted(g[v]);pad=list(range(-1, len(neigh)-6,-1))
        ports=neigh+pad;assert len(ports)==5
        os=[]
        for r in permutations(ports[1:]):
            p=(ports[0],)+r
            if p[1]>p[-1]:continue
            allow=frozenset(tuple(sorted((a,p[(i+1)%5]))) for i,a in enumerate(p) if a>=0 and p[(i+1)%5]>=0)
            if allow not in os:os.append(allow)
        orders[v]=os;vs[v]=[new() for _ in os];sat.add_clause(vs[v])
        for a,b in combinations(vs[v],2):sat.add_clause([-a,-b])
        for a,b in combinations(neigh,2):
            bv=new();pairs[v,a,b]=bv
            for sel,allow in zip(vs[v],os):
                sat.add_clause([-sel,-bv if (a,b) in allow else bv])
    ncycles=0
    for c in cycles(g,set(range(n))):
        ncycles+=1
        for i in range(len(c)):sat.add_clause([pairs[t] if i!=j else -pairs[t] for j,t in enumerate(c)])
        if ncycles%50==0 and not sat.solve():break
        if limit is not None and ncycles>=limit:break
    ok=sat.solve()
    sol=None
    if ok:
        model=set(sat.get_model())
        sol=[sorted(next(o for s,o in zip(vs[v],orders[v]) if s in model)) for v in range(n)]
    sat.delete()
    return sol,ncycles

if __name__=='__main__':
    n,b,lo,high=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    opt=sys.argv[5:] or []
    cmd=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-genbg -qcd{lo}:3D{high}:3 {n} {b}'
    data=subprocess.check_output(['wsl','-d','TheoremFactory-Checker','--','sh','-c',cmd],text=True).splitlines()
    print('hosts',len(data),flush=True);bad=[];hist=[]
    for i,c in enumerate(data):
        s,t=solve(code_graph(c),n)
        if s is not None:
            bad.append(dict(code=c,permitted=s))
            if 'one' in opt:break
        hist.append(t)
        if i%500==0:print(i,len(bad),flush=True)
    (HERE/f'pent_def_{n}_{b}_{lo}_{high}.json').write_text(json.dumps(dict(hosts=len(data),checked=i+1,failed=bad,totalCycles=sum(hist))))
    print('tested',i+1,'failed',len(bad),flush=True)
