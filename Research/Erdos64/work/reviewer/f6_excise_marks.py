"""Search cyclically invariant mark assignments on the excised S(31) models."""
import json,sys
from f6_mark import HERE,read_g6,short_cycles
sys.path.insert(0,str(HERE.parent/'structural'/'deps'))
import z3

def check(f):
    adj=read_g6(f);n=len(adj);p=n//31
    row=lambda v:[(v-1)%n,(v+1)%n,next(y for y in adj[v] if (y-v)%n not in (1,n-1))]
    cycles=short_cycles(adj,roots=range(p));forms=set()
    for c in cycles:
        terms=tuple(sorted((v%p,next(k for k,y in enumerate(row(v)) if y not in (c[i-1],c[(i+1)%len(c)]))) for i,v in enumerate(c)))
        forms.add(terms)
    s=z3.Solver();s.set(timeout=5000)
    xs=[[z3.Bool(f'x{v}_{j}') for j in range(3)] for v in range(p)]
    for v in xs:s.add(z3.PbEq([(b,1) for b in v],1))
    for terms in forms:
        s.add(z3.PbGe([(xs[v][j],1) for v,j in terms],(64-4*len(terms))//2+1))
    r=s.check()
    if r==z3.unsat:
        relax=z3.Solver()
        ys=[[z3.Real(f'y{v}_{j}') for j in range(3)] for v in range(p)]
        for v in ys:relax.add(z3.Sum(v)==1,*[y>=0 for y in v])
        for terms in forms:relax.add(z3.Sum([ys[v][j] for v,j in terms])>=(64-4*len(terms))//2+1)
        print(f.name,'marks',r,'relaxation',relax.check(),flush=True)
    else:print(f.name,r,flush=True)
    if r==z3.sat:
        m=s.model();pa=[next(j for j,b in enumerate(row) if z3.is_true(m.eval(b))) for row in xs]
        indices=[adj[v].index(row(v)[pa[v%p]]) for v in range(n)]
        (HERE/('f6_'+f.stem+'.json')).write_text(json.dumps(dict(base=f.name,order=15*n,indices=indices,period=pa))+'\n')

if __name__=='__main__':
    for f in sorted(HERE.glob('n*_ex*.g6')):check(f)
