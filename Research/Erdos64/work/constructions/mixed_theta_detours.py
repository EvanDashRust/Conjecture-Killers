from h7_single_active_ring import *
from mixed_theta_cases import fail
from h7_ring_endgames import reduc
from itertools import product,combinations
def explore(e,ab,target,m,limit=15):
 a,b=ab;s=(a,0);used={s};path=[s]
 def dfs(u,g):
  if (u,g)==(b,target if m is None else target%m):
   return list(path)if len(path)>7 else None
  if len(path)>=limit+1:return
  for j in range(7):
   if not (1<<j)&globals()['g'][u]:continue
   v=g+int((u,j)==e)-int((j,u)==e)
   if m:v%=m
   if (j,v) not in used:
    used.add((j,v));path.append((j,v));r=dfs(j,v)
    if r:return r
    used.remove((j,v));path.pop()
 return dfs(*s)
for e,ab in product(E,combinations(range(3),2)):
 D=fail(7,2,e,ab)
 if not D:continue
 m,w=D[-1];k=0 if w==0 else (1 if w==1 else -1)
 if reduc(e,ab,(-k,1)):continue
 p=explore(e,ab,k,m if len(D)==1 else None)
 print(e,ab,k,'path',p)
