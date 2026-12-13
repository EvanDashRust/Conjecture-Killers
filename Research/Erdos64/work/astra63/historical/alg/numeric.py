from itertools import combinations
import numpy as np
from math import prod
total=tests=zero=refine=0
for n in range(3,7):
 pairs=list(combinations(range(n),2))
 for mask in range(1<<len(pairs)):
  if mask.bit_count()<n:continue
  edge=[e for i,e in enumerate(pairs) if mask>>i&1]
  d=[sum(x in e for e in edge) for x in range(n)]
  if min(d)<2:continue
  total+=1
  m=len(edge)
  b=1+int(any(all(((x>>u)^(x>>v))&1 for u,v in edge) for x in range(1<<(n-1))))
  arcs=edge+[(v,u) for u,v in edge]
  U=np.zeros((2*m,2*m))
  for i,(u,v) in enumerate(arcs):
   for j,(x,y) in enumerate(arcs):
    if x==v and y!=u:U[i,j]=1/(d[v]-1)
  t=[0];A=np.eye(2*m)
  for k in range(1,13):
   A=A@U
   t.append(A.trace())
  g=next(k for k,v in enumerate(t) if v)
  for s in [2,3,4]:
   tests+=1
   w=[min(1.,(h-1)/s) for h in d]
   Q=s*prod(w[v]**(d[v]/m) for v in range(n))
   P=U*np.array([[w[v]] for u,v in arcs])
   z=np.linalg.eigvals(P)
   rho=max(abs(z))
   assert rho**2*s+1e-7>=Q
   C=z[abs(z.imag)>1e-6]
   assert len(C)<=2*(n-b)
   assert np.all(abs(C)**2*s<1+1e-6)
   for k in range(1,7):
    if t[2*k]:continue
    zero+=1
    assert b*Q**k<=2*(n-b)+1e-8
    if g<=k:continue
    refine+=1
    S=[0]+[i for i in range(2,2*k,2) if 2*k-g<i<g]+[2*k]
    R=[[Q**(abs(i-j)//2) for i in S] for j in S]
    assert b*(np.linalg.eigvalsh(R)[-1]-1)<=2*(n-b)+1e-8
print(total,tests,zero,refine)
