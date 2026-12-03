"""Try physical routes left out of the three abstract decoders in the first separation example."""
from itertools import product
from pathlib import Path
import json

from reciprocal_check import distances,exact_paths
from seam_menus import PAIRS,catalogue

HERE=Path(__file__).resolve().parent


def check():
    rr=json.loads((HERE/'seam_separation.json').read_text())
    base=json.loads((HERE.parent/'terminal_spectra/coherence_test.json').read_text())
    edges=set(map(tuple,base['edges']+base['removed']))-set(map(tuple,rr['removed']))
    m=28
    adj=[set() for _ in range(2*m)]
    for x,y in edges:
        adj[x].add(m+y)
        adj[m+y].add(x)
    ports=[m+y for x,y in rr['removed']]
    ds=[distances(adj,b) for b in ports]
    cache={}
    def path(i,j,k):
        if (i,j,k) not in cache:
            cache[i,j,k]=next(exact_paths(adj,ports[i],ports[j],k,set(),ds[j]),None) if k>=2 else None
        return cache[i,j,k]
    options=catalogue()
    solutions=[]
    for spec,name in options.items():
        for long in range(3):
            for weights in product(range(3),repeat=3):
                if weights.count(2)>1 or weights.count(0)>1:
                    continue
                required=[(i,j,2*(s+weights[i]+weights[j]-1-int(long in (i,j))))
                         for p,(i,j) in enumerate(PAIRS) for s in sorted(spec[p])]
                if all(path(i,j,k) for i,j,k in sorted(required,key=lambda r:r[2])):
                    solutions.append((max(k for i,j,k in required),sum(required.count(v) for v in set(required)),
                                      name,long,weights,required))
    assert solutions
    maxlen,_,name,long,weights,required=min(solutions)
    proofs={str((i,j,k)):path(i,j,k) for i,j,k in required}
    for i,j,k in required:
        p=path(i,j,k)
        assert len(set(p))==len(p)==k+1 and (p[0],p[-1])==(ports[i],ports[j])
        assert all(v in adj[u] for u,v in zip(p,p[1:]))
    return dict(removed=rr['removed'],feasible_templates=len(solutions),emulator=name,
                right_long=long,weights=weights,maximum_requested_length=maxlen,paths=proofs)


if __name__=='__main__':
    out=check()
    (HERE/'seam_physical.json').write_text(json.dumps(out,indent=1)+'\n')
    print(out['feasible_templates'],out['emulator'],out['right_long'],out['weights'],out['maximum_requested_length'])
