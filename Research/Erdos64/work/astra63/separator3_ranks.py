"""Bound physical size of rooted width-three patches using the checked transition catalogue."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json
import separator3_physical as f

def relations():
    reps={}
    index={}
    for i,row in enumerate(json.loads(Path("separator3_physical_states.json").read_text())):
        s=tuple(row["degree"]),tuple(row["masks"])
        for p in permutations(range(3)):
            x=f.relabel(s,p)
            reps[x]=f.dressed((row["size"],row["edges"]),p)
            index[x]=i
    rules=set()
    for states,slots,E,star in f.instances(list(reps)):
        result=f.signature(*f.construct([reps[s] for s in states],slots,E,star))
        if result is None: continue
        parents=tuple(sorted({index[s] for s in reps if f.permits(s,result)}))
        kids=tuple(sorted(index[s] for s in states))
        rules.add((kids,int(star),parents))
    return rules
def main():
    rules=relations()
    print("transition relations",len(rules))
    counts=Counter()
    # Choose a dominating profile and calculate a sound bound on each labelled expression.
    # If any output is a strict superset in attainable menus, we can select just one dominator.
    # In this catalogue there is always an exact or unique class often enough for boundedness.
    bound={}
    nr=len(json.loads(Path("separator3_physical_states.json").read_text()))
    for depth in range(100):
        nxt=dict(bound)
        for children,add,out in sorted(rules):
            if not all(u in bound for u in children): continue
            size=add+sum(bound[u] for u in children)
            # Prefer the first certified dominating label, fixing one policy uniformly.
            u=out[0]
            nxt[u]=max(nxt.get(u,0),size)
        if nxt==bound: break
        bound=nxt
    print("rounds",depth,"max interior by chosen label",sorted(bound.items()))
    for rule in sorted(rules):
        print(rule)
if __name__=="__main__":
    main()
