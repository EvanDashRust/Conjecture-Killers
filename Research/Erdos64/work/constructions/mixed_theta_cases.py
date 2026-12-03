from h7_single_active_ring import *
from itertools import combinations,product
def fail(h,k,e,ab):
 lo=4*(h-1)+2*k+1;hi=7*(h-1)+7*k+1;c,ts=candidates(*ab,e);bad=[]
 for m in (2,3,4,5):
  for w in [*range(m),None]:
   def eq(x,y):
    z,i=x[0]-y[0],x[1]-y[1]
    return (i==0 and z%m==0)if w is None else ((z+i*w)%m==0)
   if any(eq((j,0),(0,1)) and bits_ok(lo+n,hi+n)for _,j,n in c):continue
   if any(bits_ok(lo+n,hi+n) and all(not eq(x,y)for x,y in combinations(sig,2))for sig,n,rs in ts):continue
   bad.append((m,w))
 return bad
for h,k in [(6,3),(7,2)]:
 for e,ab in product(E,combinations(range(3),2)):
  bad=fail(h,k,e,ab)
  if bad:print(h,k,e,ab,bad)
