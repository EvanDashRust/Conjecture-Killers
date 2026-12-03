"""Universal integer collision proof for arbitrary one-active H7A quotient rings."""
from pathlib import Path
import sys,json
from collections import defaultdict
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'parity'))
from integer_pole_cuts import basis,rem
from pole_covers import graph6,LIB,bits
from abelian_pole_constraints import walk_forms
Z=(0,0)
def search(h,e,port,cap=22):
 a,b=port;g0=graph6(LIB['A7']);g0[a]|=1<<b;g0[b]|=1<<a
 nei=[list(bits(row))for row in g0]
 lo=4*(h-1)+1;hi=7*(h-1)+1
 def dyadic(w,k):
  l=w-k+k*lo;u=w-k+k*hi
  return (1<<(l-1).bit_length())<=u
 labels={(v,w):(int((v,w)==e)-int((w,v)==e),int((v,w)==port)-int((w,v)==port))for v,ns in enumerate(nei)for w in ns}
 def cycle(R):
  @lru_cache(None)
  def step(v,w,xy):
   ei,pi=labels[v,w];x,y=xy
   return rem(R,(x+ei,y+pi))
  loc=[(a,Z),(b,step(a,b,Z))];used=set(loc);best=None
  def dfs(k,target):
   nonlocal best
   v,xy=loc[-1]
   if len(loc)==target:
    if a not in nei[v] or step(v,a,xy)!=Z or not dyadic(target,k+int((min(a,v),max(a,v))==port)):return
    seq=[u for u,z in loc];tot,rows=walk_forms(seq,[e,port])
    assert rem(R,tot)==Z and all(rem(R,w)!=Z for w in rows)
    ext={min(rem(R,w),rem(R,tuple(-x for x in w)))for w in rows}
    if best is None or len(ext)<len(best[1]):best=(seq,ext)
    return
   for w in nei[v]:
    nxt=(w,step(v,w,xy))
    if nxt not in used:
     used.add(nxt);loc.append(nxt);dfs(k+int((min(v,w),max(v,w))==port),target);loc.pop();used.remove(nxt)
     if best is not None and len(best[1])<=2:return
  for target in range(3,cap+1):
   dfs(1,target)
   if best is not None:return best
  return None
 seen={};leaves=[];unknown=[]
 def visit(R):
  if R in seen:return
  seen[R]=None
  if rem(R,(1,0))==Z:leaves.append(R);return
  ans=cycle(R)
  if ans is None:unknown.append(R);return
  seq,ext=ans;seen[R]=seq
  for row in ext:visit(basis([*R,row],2))
 visit(())
 return dict(h=h,edge=e,ports=port,branches=[(R,s)for R,s in seen.items()if s is not None],leaves=leaves,unknown=unknown)
if __name__=='__main__':
 h,x,y,a,b,cap=map(int,sys.argv[1:]);r=search(h,(x,y),(a,b),cap)
 print(len(r['branches']),'branches',len(r['leaves']),'terminals','unknown',r['unknown'])
 Path(__file__).with_name(f'h7_ring_collision_{h}_{x}{y}_{a}{b}.json').write_text(json.dumps(r))
