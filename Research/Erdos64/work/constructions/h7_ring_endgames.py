from h7_ring_collision import *
from h7_single_active_ring import E,candidates
from quotient_network import path_list
from itertools import combinations
def reduc(e,ab,r):
 # r_0 t+r_1 w=0, r_1=+-1, so w= k t
 q=-r[0]//r[1]
 edges=[*E,ab]
 for f in edges:
  for c in [1,-1]:
   pot={0:0};todo=[0];ok=True
   for u in todo:
    for aa,bb in edges:
     if u not in (aa,bb):continue
     s=(1 if u==aa else -1);v=bb if u==aa else aa
     z=pot[u]+s*(int((aa,bb)==e)+q*int((aa,bb)==ab)-c*int((aa,bb)==f))
     if v not in pot:pot[v]=z;todo.append(v)
     elif pot[v]!=z:ok=False;break
    if not ok:break
   if ok:return f,c,pot
def spans(h,f,ab):
 graph=graph6(LIB['A7']);a,b=ab;graph[a]|=1<<b;graph[b]|=1<<a
 a,b=f;graph[a]^=1<<b;graph[b]^=1<<a
 opts=set()
 for P in path_list(graph,set(range(7)),a,b):
  has= f==ab or ab in [tuple(sorted((a,b)))for a,b in zip(P,P[1:])]
  if not has:opts.add(len(P))
  else:opts.update(len(P)-1+x for x in range(4*(h-1)+1,7*(h-1)+2))
 return opts
if __name__=='__main__':
 for path in Path(__file__).parent.glob('h7_ring_collision_4_*.json'):
  d=json.loads(path.read_text());e=tuple(d['edge']);ab=tuple(d['ports'])
  for R in d['unknown']:
   if R==[[2,0]]:continue
   f,sgn,pot=reduc(e,ab,R[0]);S=spans(4,f,ab);print(e,ab,R,'→',f,sorted(S))
