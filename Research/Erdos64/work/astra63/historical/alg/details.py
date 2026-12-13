from common import *
import itertools
for f in ["family.out"]:
 for l in open(f):
  if "18 it 121694" not in l:continue
  n=int(l.split()[0])
  b=[set()]+[{j for j in range(n+4) if m>>j&1} for m in map(int,l.split(' B ')[1].split())]
  a=[s.copy() for s in b]
  a[0]={1,n-1};a[1].add(0);a[n-1].add(0)
  print(l,'angles')
  for v in range(2,len(b)):
   if v in (1,n-1) or b[v]&a[0]:continue
   p,q=[[x for x in paths(b,s,v) if len(x)==8] for s in (1,n-1)]
   print(v,len(p),len(q),set.intersection(*(set(x[:-1]) for x in p+q)),min(len(set(x)&set(y))-1 for x in p for y in q if x[-2]!=y[-2]))
  print('pair test')
  for X in [a,b]:
   R=range(0 if X[0] else 1,len(X))
   print('missing 8',[(i,j) for i,j in itertools.combinations(R,2) if not any(len(p)==9 for p in paths(X,i,j))])
   print('missing 7',[(i,j) for i,j in itertools.combinations(R,2) if j not in X[i] and not any(len(p)==8 for p in paths(X,i,j))])
   cuts=[]
   for v in R:
    comp={next(x for x in R if x!=v)}
    for k in R:comp|=set.union(*[X[x] for x in comp])-{v}
    if len(comp)!=len(R)-1:cuts.append(v)
   print('cuts',cuts)
  print('terminals',sorted(set(len(p)-1 for p in paths(b,1,n-1))))
  print('q−sites 7',[(i,sum(len(p)==8 for p in paths(a,0,i)))for i in range(1,len(a))])
  high={i for i in range(len(a))if len(a[i])>=4}
  for i in range(len(a)):
   if a[i]&high:
    print('high',i,{v for v in range(2,len(b)) if v not in (i,n-1) and not any(i not in p and len(p) in [3,7,15] for r in [1,n-1] for p in paths(b,r,v))})
  for v in [7,8]:
   for i in (1,n-1):
    ps=[p for p in paths(b,i,v)if len(p)==8]
    print(i,v,ps)
  for v in range(2,len(b)):
   if v in (1,n-1) or b[v]&a[0]:continue
   p,q=[[x for x in paths(b,s,v) if len(x)==8] for s in (1,n-1)]
   hs=[set(x[:-1])&set(y[:-1]) for x in p for y in q if x[-2]!=y[-2]]
   print('match',v,len(hs),set.intersection(*hs))
  for v in [6,9,10,12]:
   p,q=[[x for x in paths(b,s,v) if len(x)==8] for s in (1,n-1)]
   hs=[set(x[:-1])&set(y[:-1]) for x in p for y in q if x[-2]!=y[-2]]
   print(v,hs)
