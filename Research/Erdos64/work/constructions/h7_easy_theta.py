from h7_single_active_ring import candidates,E,bits_ok
from itertools import combinations
for h in [3,5,6,7]:
 counts=[]
 for e in E:
  for a,b in combinations(range(3),2):
   options=[]
   for sig,k,ar in candidates(a,b,e)[1]:
    ext=next(i for i,(_,c)in enumerate(sig)if c);loc=[i for i in range(3)if i!=ext];i,j=loc
    if abs(sig[i][0]-sig[j][0])!=1:continue
    if all(bits_ok(4*(h-1)+1+m,7*(h-1)+1+m)for m in (k,k-(len(ar[j])-1),k-(len(ar[i])-1))):options.append((sig,k,ar))
   counts.append(len(options))
 print(h,'all',min(counts),max(counts),'missing',[(E[u//3],list(combinations(range(3),2))[u%3])for u,x in enumerate(counts)if not x])
