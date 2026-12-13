from common import *
import itertools
for l in open('full.out'):
 if 'miss 1 ' not in l and 'miss 0 ' not in l:continue
 a,b=read(list(map(int,l.split(' B ')[1].split())))
 print('order',len(a))
 for i,j in itertools.combinations(range(2,len(a)-1),2):
  if j not in a[i] or len(a[i])!=2 or len(a[j])!=2:continue
  u,=a[i]-{j};w,=a[j]-{i}
  if u in [1,len(a)-1] or w in [1,len(a)-1] or u==w:continue
  print('clone',u,i,j,w,'lengths',set(len(p)-1 for p in paths(b,u,w) if i not in p))
  for X in [a,b]:
   X=[s.copy() for s in X]
   for t in range(2):
    z=len(X);X+=[{u,z+1},{z,w}];X[u].add(z);X[w].add(z+1)
   R=range(0 if X[0] else 1,len(X))
   P={(i,j):set(len(p)-1 for p in paths(X,i,j)) for i,j in itertools.combinations(R,2)}
   for subset in [{8},{7}]:
    missing=[(i,j) for (i,j),xs in P.items() if not xs&subset and (subset!={7} or i not in X[j]) and (subset!={8} or not X[i]&X[j])]
    print(subset,len(missing),missing[:25])
