from itertools import product
from pole_covers import graph6,LIB,bits
from quotient_network import path_list
g=graph6(LIB['A7']);V=set(range(7))
for e in [(v,w)for v,r in enumerate(g)for w in bits(r)if v<w]:
 h=g.copy();u,v=e;h[u]^=1<<v;h[v]^=1<<u;cy=path_list(h,V,u,v);out=[]
 for s in range(3):
  vs=set()
  for C in cy:
   for z in C:
    if s in C and s!=z:continue
    for p in path_list(g,(V-set(C))|{z},s,z):vs.add(len(C)+2*(len(p)-1))
  out.append(sorted(vs))
 print(e,out)
