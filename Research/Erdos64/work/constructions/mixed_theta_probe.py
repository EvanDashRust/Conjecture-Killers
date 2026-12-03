from h7_single_active_ring import *
from itertools import combinations,product
for h in range(3,8):
 for k in range(h):
  if not (h in [5,6] or (h in [3,7] and k!=1) or h==4 and k>0):continue
  lo=4*(h-1)+2*k+1;hi=7*(h-1)+7*k+1;ok=0
  for e,(a,b) in product(E,combinations(range(3),2)):
   for sig,ct,arms in candidates(a,b,e)[1]:
    s=next(i for i,(_,s)in enumerate(sig)if s);i,j=[v for v in range(3)if v!=s]
    if abs(sig[i][0]-sig[j][0])==1 and all(bits_ok(lo+m,hi+m)for m in (ct,ct-len(arms[i])+1,ct-len(arms[j])+1)):ok+=1;break
  print(h,k,lo,hi,ok)
