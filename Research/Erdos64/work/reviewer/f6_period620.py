"""Find a 20-periodic blocking-turn assignment on the S(31) LCF graph."""
import json, sys
from f6_mark import HERE, read_g6, short_cycles
sys.path.insert(0,str(HERE.parent/'structural'/'deps'))
import z3

def solve():
    adj=read_g6(HERE/'n620_k3_g15.g6')
    dirs=lambda v: [(v-1)%620,(v+1)%620,next(w for w in adj[v] if (w-v)%620 not in [1,619])]
    cyc=short_cycles(adj)
    rows=set()
    for c in cyc:
        rows.add(tuple(sorted((v%20,next(k for k,w in enumerate(dirs(v))
                              if w not in (c[i-1],c[(i+1)%len(c)]))) for i,v in enumerate(c))))
    s=z3.Solver()
    s.set(timeout=100000)
    x=[[z3.Bool(f'x_{v}_{k}') for k in range(3)] for v in range(20)]
    for row in x:s.add(z3.PbEq([(a,1) for a in row],1))
    for terms in rows:s.add(z3.PbGe([(x[v][k],1) for v,k in terms],(64-4*len(terms))//2+1))
    found=s.check();print('orbits',len(rows),'status',found,flush=True)
    if found==z3.sat:
        m=s.model();period=[next(k for k,v in enumerate(row) if z3.is_true(m.eval(v))) for row in x]
        print('period',period)
        full=[adj[v].index(dirs(v)[period[v%20]]) for v in range(620)]
        (HERE/'f6_620_period.json').write_text(json.dumps(dict(base='n620_k3_g15.g6',order=9300,period=period,indices=full),indent=2)+'\n')

if __name__=='__main__':solve()
