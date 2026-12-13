from common import *
import itertools
for l in open('family.out'):
 if not any('miss '+str(i)+' ' in l for i in [0,1,2,3]):continue
 n=int(l.split()[0])
 b=[set()]+[{j for j in range(n+4) if m>>j&1} for m in map(int,l.split(' B ')[1].split())]
 a=[s.copy() for s in b]
 a[0]={1,n-1};a[1].add(0);a[n-1].add(0)
 print(l,'adj',a)
 for X in [a,b]:
  R=range(0 if X[0] else 1,len(X))
  P={(i,j):set(len(p)-1 for p in paths(X,i,j)) for i,j in itertools.combinations(R,2)}
  for subset in [{8},{7}]:
   missing=[(i,j,P[(i,j)]) for (i,j),xs in P.items() if not xs&subset and (subset!={7} or i not in X[j]) and (subset!={8} or not X[i]&X[j])]
   print(subset,len(missing),missing[:6])
