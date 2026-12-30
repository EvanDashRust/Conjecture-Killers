"""Small independent checks using NetworkX. No assumption of a girth bound beyond C4 exclusion."""
import networkx as nx
from collections import Counter
out=Counter()
for n in range(2,12):
 for g in nx.nonisomorphic_trees(n):
  out['trees']+=1
  for v in g:
   leaves=[u for u in g if u!=v and g.degree(u)==1]
   middle=[u for u in g if u!=v and g.degree(u)==2]
   for m in range(1<<len(middle)):
    k=len(leaves)+m.bit_count()
    unmarked=set(w for i,w in enumerate(middle) if not m>>i&1)
    if any(len(unmarked.intersection(g[u]))>1 for u in unmarked):continue
    out['admissible']+=1
    assert n-1<=6*k-1
print(dict(out))

# Exploratory only. Can the movable site always avoid one forbidden bivalent?
cases=0
failures=0
for g in nx.graph_atlas_g():
    if len(g)<3 or not nx.is_biconnected(g):
        continue
    if any(len(set(g[u]) & set(g[v]))>=2 for u in g for v in g if u<v):
        continue
    for s in g:
        targets=[w for w,d in g.degree if d==2 and w!=s]
        if len(targets)<2:
            continue
        count=0
        for w in targets:
            lengths={len(p)-1 for p in nx.all_simple_paths(g,s,w)}
            if any(i+1 in lengths or i+2 in lengths for i in lengths):
                count+=1
        cases+=1
        failures+=int(count<2)
print("Exploratory rooted atlas cases and failures", cases, failures)
