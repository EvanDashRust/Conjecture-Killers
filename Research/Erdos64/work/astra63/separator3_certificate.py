"""Materialize the fixed-point catalogue, then test arbitrary deletion of a marked root edge."""
import json
from itertools import combinations,product
from pathlib import Path
import separator3_language as g

def root(states):
    safe=[]
    escaping=[]
    checks=0
    for s in states:
        for p in g.orient(s):
            for flags in product([False,True],repeat=2):
                # The specified edge 01 has been removed; 02 and 12 are optional.
                E=tuple((j,2) for j,on in enumerate(flags) if on)
                ds=tuple(p[0][v]+sum(v in e for e in E) for v in range(3))
                if any(a<b for a,b in zip(ds,(2,2,3))): continue
                checks+=1
                if g.derive(((0,1,2),),(p,),E,False):
                    escaping.append((ds,p,E))
    print("root degree-feasible tests",checks,"escaping",len(escaping),flush=True)
    for s in escaping[:3]: print(s)
    return escaping

if __name__=="__main__":
    g.D=16
    states=g.run(12,3000000)
    Path("separator3_states16.json").write_text(json.dumps(sorted(states),indent=1)+"\n")
    root(states)
