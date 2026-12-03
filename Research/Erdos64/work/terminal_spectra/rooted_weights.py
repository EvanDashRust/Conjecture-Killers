"""Physical link weights of the literal first maximum cut."""
from collections import Counter
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
d=json.loads((HERE/'rooted_cubic_6730.json').read_text())
col=d['colors'][0]
adj=[[] for _ in col]
for u,v in d['edges']:
    if col[u]!=col[v]:
        adj[u].append(v)
        adj[v].append(u)
used=set()
weights=Counter()
joins=Counter()
for v,ns in enumerate(adj):
    if len(ns)!=3:
        continue
    for w in ns:
        key=tuple(sorted((v,w)))
        if key in used:
            continue
        used.add(key)
        p,q=v,w
        length=1
        while len(adj[q])==2:
            s=next(u for u in adj[q] if u!=p)
            used.add(tuple(sorted((q,s))))
            p,q=q,s
            length+=1
        weights[length]+=1
        joins[tuple(sorted((v,q)))]+=1
assert len(used)==sum(map(len,adj))//2==sum(k*n for k,n in weights.items())
assert set(weights)<={1,2,3} and weights[3]<=weights[1]-1
out=dict(weights=dict(sorted(weights.items())),branches=sum(len(n)==3 for n in adj),
         kernel_loops=sum(n for (u,v),n in joins.items() if u==v),
         parallel_excess=sum(n-1 for n in joins.values()))
(HERE/'rooted_weights.json').write_text(json.dumps(out,indent=1)+'\n')
print(out)
