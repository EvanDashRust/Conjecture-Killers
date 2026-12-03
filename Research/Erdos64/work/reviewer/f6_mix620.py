"""Select a periodic subset of the S(31) vertices to use seven-vertex modules."""
import json,sys
from collections import Counter
from f6_mark import HERE,read_g6,short_cycles
sys.path.insert(0,str(HERE.parent/'structural'/'deps'))
import z3

def main():
    adj=read_g6(HERE/'n620_k3_g15.g6')
    cycles=short_cycles(adj,radius=10,roots=range(20))
    # A 21-cycle with zero or one chord would be the Hamiltonian circle
    # or use a chord of circular span 20. Neither occurs here.
    assert all(min((u-v)%620,(v-u)%620)!=20 for u,row in enumerate(adj) for v in row)
    constraints=set()
    for c in cycles:
        pen=Counter()
        for i,v in enumerate(c):
            pen[v%20]+=1+((v-1)%620 not in (c[i-1],c[(i+1)%len(c)]))
        high=2*sum(pen.values())+2*len(c)
        if high-sum(pen.values())<=64:
            constraints.add((tuple(pen[i] for i in range(20)),high-65))
    print('relevant inequalities',len(constraints),flush=True)
    x=[z3.Bool(f'x{i}') for i in range(20)]
    s=z3.Solver()
    for pen,lim in constraints:
        s.add(z3.PbLe([(v,d) for v,d in zip(x,pen) if d],lim))
    while s.check()==z3.sat:
        m=s.model();chosen=[i for i,v in enumerate(x) if z3.is_true(m.eval(v))]
        n=9300-8*31*len(chosen)
        print(n,chosen,flush=True);rec=dict(base='n620_k3_g15.g6',order=n,periodic_sevens=chosen)
        (HERE/'f6_620_mixed.json').write_text(json.dumps(rec,indent=2)+'\n')
        s.add(z3.PbGe([(v,1) for v in x],len(chosen)+1))

if __name__=='__main__':main()
