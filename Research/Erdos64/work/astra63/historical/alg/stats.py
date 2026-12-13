from common import *
import itertools
for f in ['family.out','cover.out']:
 for l in open(f):
  if not any('miss '+str(i)+' ' in l for i in [0,1,2,3,4]):continue
  n=int(l.split()[0])
  b=[set()]+[{j for j in range(n+4) if m>>j&1} for m in map(int,l.split(' B ')[1].split())]
  a=[s.copy() for s in b]
  a[0]={1,n-1};a[1].add(0);a[n-1].add(0)
  print(l,'angles')
  for v in range(2,len(b)):
   if v in (1,n-1) or b[v]&a[0]:continue
   p,q=[[x for x in paths(b,s,v) if len(x)==8] for s in (1,n-1)]
   print(v,len(p),len(q),set.intersection(*(set(x[:-1]) for x in p+q)),min(len(set(x)&set(y))-1 for x in p for y in q if x[-2]!=y[-2]))
