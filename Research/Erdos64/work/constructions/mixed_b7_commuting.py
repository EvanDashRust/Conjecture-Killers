import sys;sys.path.insert(0,'work/parity')
from winding_all_poles import *
D={}
for typ in ['A7','H15','B7']:
 g=graph6(LIB[typ]);es=[(u,v)for u,row in enumerate(g)for v in bits(row)if u<v] if typ!='H15' else [(5,6)]
 if typ=='B7':es=[(0,3),(1,4),(2,5),(3,4),(3,5),(4,5)]
 for e in es:
  w=tuple(sorted({c for c,h in rooted(typ,e,e[0])if h==0}))
  for s in range(3):D.setdefault((w,tuple(sorted(rooted(typ,e,s)))),[]).append((typ,*e,s))
bad=[]
for r in range(4):
 for s in range(r+1):
  for (u,a),(v,b) in combinations_with_replacement(D,2):
   rr=set(opts(a,b,5,r,s))
   failures=[name for name,O in models(5,u,v)if not rr&O]
   if failures:bad.append((D[u,a],D[v,b],r,s,len(failures),failures[:6]))
print('types',len(D),'total',len(D)*(len(D)+1)*5,'fails',len(bad));print(*bad[:16],sep='\n')
