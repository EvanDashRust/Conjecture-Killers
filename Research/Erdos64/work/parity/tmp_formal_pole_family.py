from itertools import combinations
from pole_covers import graph6,LIB,bits
from quotient_network import path_list
g=graph6(LIB['A7']);E=[(v,w) for v,r in enumerate(g)for w in bits(r)if v<w]
for e in E:
 vals=[];full=[]
 for a,b in combinations(range(3),2):
  ps=path_list(g,set(range(7)),a,b);best=(-100,())
  for mask in range(1,1<<len(ps)):
   pot={};ls=set();ok=True
   for j,P in enumerate(ps):
    if mask>>j&1:
     z=0;ls.add(len(P))
     for i,v in enumerate(P):
      if i:z+=int((P[i-1],v)==e)-int((v,P[i-1])==e)
      if v in pot and pot[v]!=z:ok=False;break
      pot[v]=z
     if not ok:break
   if ok:
    ls=sorted(ls)
    if all(y-x<=4 for x,y in zip(ls,ls[1:])):best=max(best,(ls[-1]-2*ls[0],tuple(ls)))
  vals.append(best[0]);full.append(best[1])
 print(e,vals,'sum',sum(vals),'families',full)
