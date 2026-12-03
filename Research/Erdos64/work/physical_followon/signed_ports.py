"""Exact all-subsets certification through unit-capacity flow for signed ports."""
from collections import Counter, deque
from itertools import product
from pathlib import Path
import json
from heawood_matching import feasible

def orientation_test(g,ports,balances):
    # Maximize b(S)-|delta_T(S)|. External crossing incidences enter b already.
    n=len(g); s=n; t=n+1
    cap=[{} for _ in range(n+2)]
    for v,adj in enumerate(g):
        for w in adj:cap[v][w]=1
    def add(a,b,k):
        if k:
            cap[a][b]=k
            cap[b][a]=0
    need=0
    for v,b in enumerate(balances):
        b-=ports[v]
        if b>0: add(s,v,b); need+=b
        if b<0: add(v,t,-b)
    sent=0
    while sent<need:
        parent={s:s}
        queue=deque([s])
        while queue and t not in parent:
            v=queue.popleft()
            for w,r in cap[v].items():
                if r and w not in parent:
                    queue.append(w);parent[w]=v
        if t not in parent:
            return sorted(v for v in parent if v<n)
        w=t
        while w!=s:
            v=parent[w]
            cap[v][w]-=1
            cap[w][v]+=1
            w=v
        sent+=1
    return None

def audit(g,marks,branches,mates,details=False):
    ports=[(3 if v<branches else 2)-len(g[v]) for v in range(len(g))]
    for tails in product((0,1),repeat=len(mates)):
        balances=[int(v in marks) for v in range(len(g))]
        for e,i in zip(mates,tails):
            balances[e[i]]-=2
        S=orientation_test(g,ports,balances)
        if S is not None:
            X=set(S)
            boundary=sum(w not in X for v in X for w in g[v])+sum(ports[v] for v in X)
            demand=len(set(marks)&X)-2*sum(a in X and b in X for a,b in mates)
            assert demand>boundary
            return (S,demand-boundary) if details else None
    return dict(mates=mates,orientations=1<<len(mates))

def main():
    base=Path(__file__).resolve().parent
    patch=json.loads((base/'heawood_patch.json').read_text())['[0, 1]']
    potential=json.loads((base/'heawood_mates_0_1.json').read_text())
    tally=Counter();out=[]
    for row in potential:
        if not row['passing']:continue
        c,h=row['color'], row['heavy']
        result=feasible(patch,c,h,exact=audit)
        tally[result is not None]+=row['multiplicity']
        out.append(dict(color=c,heavy=h,multiplicity=row['multiplicity'],realization=result))
    print(len(out),'representatives;',dict(tally),flush=True)
    (base/'signed_ports.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':main()
