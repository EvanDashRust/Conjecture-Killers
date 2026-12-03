from h7_active_clean_ring import *
from itertools import product
import json
H=graph6(LIB['H15']);w=set(range(15));edge=(5,6)
def balanced(a,b,p):
 if set((a,b))!={0,1}:return not any(set((u,v))==set(edge)for u,v in zip(p,p[1:]))
 sign=lambda z:21842>>z&1
 return all(sign(v)-sign(u)==int((u,v)==edge)-int((v,u)==edge)for u,v in zip(p,p[1:]))
def h15_ring(a,b,r):
 out={}
 for route in path_list(H,w,a,b):
  if not balanced(a,b,route):continue
  for z in route:
   if r in route and r!=z:continue
   for stem in path_list(H,(w-set(route))|{z},r,z):
    out.setdefault(len(route)+2*(len(stem)-1),(route,stem))
 return out
def fixed(h,d,r,za,K,J,creg=0,ireg=0):
 a,b=[i for i in ports if i!=r];T=stems();A=(ring_turn if za=='7' else h15_ring)(a,b,r)
 special= za=='15' and r==2
 lo=4*h+2*(K+special);hi=7*h+7*(K+special)+creg+int(za=='15' and not special)
 dOK=bool(powers(range(lo,hi+1)))
 L=4*(h-1)+2*K;U=7*(h-1)+7*K+creg
 p=4*(d-1)+2*J;q=7*(d-1)+7*J+ireg
 misses=[]
 for (e,s),options in T.items():
  if not any(any(v in powers([v])for v in range(t+cost+2+2*i+L,t+cost+2+2*i+U+1))for t,cost,i in product(options,A,range(p,q+1))):misses.append((e,s))
 return dOK,misses
if __name__=='__main__':
 for h,d in [(3,1),(3,2),(4,1),(5,1)]:
  fail=[]
  for r,att,K,J in product(ports,['7','15'],range(h),range(d)):
   ok,miss=fixed(h,d,r,att,K,J)
   if not ok or miss:fail.append((r,att,K,J,len(miss)))
  print(h,d,'all',3*2*h*d,'deficient',fail)
 print('H15 attachment spectra',[sorted(h15_ring(*[j for j in ports if j!=r],r))for r in ports])
