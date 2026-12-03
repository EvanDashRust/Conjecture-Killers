from h7_single_active_ring import *
for e in E:
 for ab in combinations(range(3),2):
  graph=[0]*14
  for z in range(2):
   for v,r in enumerate(g):
    for w in bits(r) if False else [b for b in range(7)if r>>b&1]:
     j=z ^ int(tuple(sorted((v,w)))==e)
     graph[7*z+v] |= 1<<(7*j+w)
  a,b=ab;out=[]
  for z in range(2):
   paths=path_list(graph,set(range(14)),a,7*z+b)
   s={len(p)-1 for p in paths};out.append((min(s),max(s),tuple(sorted(s))))
  if e==(0,5): print(e,ab,out)
