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

# Subdivisions with all strands of length 1, 2 or 3 on five explicit cores.
# In the path search b holds the used vertices and l is one shifted by path length.
# A bit for the same path length twice is never sufficient.
from itertools import product

def test(g):
 E=list(g.edges())
 n=g.number_of_nodes()
 cycles=[set(frozenset(ee) for ee in zip(c,c[1:]+c[:1])) for c in nx.simple_cycles(g)]
 cycles=[[i for i,e in enumerate(E) if frozenset(e) in c] for c in cycles]
 counters=[0,0]
 for p in product((1,2,3),repeat=len(E)):
  if sum(p)<len(p)+2:continue
  if any((k:=sum(p[i] for i in c))&(k-1)==0 for c in cycles):continue
  adj=[[] for _ in range(n+sum(p)-len(p))]
  j=n
  for ((x,y),d) in zip(E,p):
   for t in list(range(j,j+d-1))+[y]:
    adj[x].append(t);adj[t].append(x);x=t
   j+=d-1
  counters[0]+=1
  for s in range(j):
   if j-n-(s>=n)<2:continue
   seen=[0]*j
   new=[(s,1<<s,1)]
   good=set()
   while new and len(good)<2:
    u,b,l=new.pop()
    if u>=n:
     if seen[u] & ((l<<1)|(l<<2)|(l>>1)|(l>>2)):
      good.add(u)
     seen[u]|=l
    new.extend((v,b|(1<<v),l<<1) for v in adj[u] if not (b>>v)&1)
   if len(good)<2:
    raise AssertionError((E,p,s,good))
   counters[1]+=1
 print(n,len(E),counters)
for g in [nx.complete_graph(4),nx.wheel_graph(5),nx.circular_ladder_graph(3),nx.complete_bipartite_graph(3,3),nx.wheel_graph(6)]:
 test(g)
