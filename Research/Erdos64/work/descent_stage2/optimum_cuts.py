"""Can changing the true maximum cut rescue a dyadic-to-dyadic core circuit on G44?
Enumerate optimum colorings, modulo cyclic rotations and global sign, and
test exact physical weights for every dyadic simple circuit in each representative.
Stop at the first success, full exhaustion, or 20,000 colorings.
"""
from collections import Counter
import json
from crossing_kernel import HERE,smooth
from pysat.card import CardEnc
from pysat.solvers import Solver


def find_transfer(routes):
    K={v:[] for r in routes for v in (r[0],r[-1])}
    for p in routes:
        K[p[0]].append(p);K[p[-1]].append(p[::-1])
    for s in (4,8,16):
        for w in (s,2*s):
            for root in K:
                def visit(v,seen,parts,t):
                    left=s-len(parts)
                    if t+left>w or t+3*left<w:return None
                    for p in K[v]:
                        u=p[-1];z=t+len(p)-1
                        if left==1:
                            if u==root and z==w:return parts+[p]
                        elif u>root and u not in seen:
                            a=visit(u,seen|{u},parts+[p],z)
                            if a:return a
                    return None
                found=visit(root,{root},[],0)
                if found:return found
    return None


def run():
    data=json.loads((HERE/'crossing_kernel.json').read_text());E=data['edges'];n=44
    adj=[set() for _ in range(n)]
    F=[[1]];bad=[]
    for i,(a,b) in enumerate(E):
        adj[a].add(b);adj[b].add(a);v=n+1+i;bad.append(v)
        F.extend(([a+1,b+1,v],[-a-1,-b-1,v]))
    F+=CardEnc.atmost(bad,bound=8,top_id=bad[-1]).clauses
    cache=set();tested=0; stop='exhausted'; witness=None
    with Solver(name='cadical195',bootstrap_with=F) as solver:
        while solver.solve():
            model=solver.get_model()[:n];solver.add_clause([-v for v in model]);tested+=1
            col=[i>0 for i in model]
            def rotate(k):
                v=tuple(col[11*(i//11)+(i+k)%11] for i in range(n))
                return min(v,tuple(not b for b in v))
            key=min(rotate(k) for k in range(11))
            if key not in cache:
                cache.add(key);routes,_=smooth(adj,col);p=find_transfer(routes)
                if p:
                    witness={'color':col,'paths':p};stop='positive witness';break
            if tested>=20000:stop='cap';break
    print('optimum cut scan:',stop,'colorings',tested,'rotation/complement classes',len(cache))
    if witness:print('ordinary length',len(witness['paths']),'physical length',sum(len(r)-1 for r in witness['paths']))
    (HERE/'optimum_cuts_result.json').write_text(json.dumps({'status':stop,'colorings':tested,'classes':len(cache),'representatives':sorted(cache),'witness':witness},indent=1)+'\n')


if __name__=='__main__':run()
