"""Exact barbell incompatibility of a twisted H7A and a clean quotient ring.
All ring paths leave every visit on its outgoing connector, charging 1."""
from pathlib import Path
import sys,itertools,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'parity'))
from pole_covers import graph6,LIB,bits
from quotient_network import path_list
g=graph6(LIB['A7']);V=set(range(7));ports=list(range(3))
E=[(v,w)for v in V for w in bits(g[v]) if v<w]
def sumset(a,b):return {x+y for x in a for y in b}
def powers(a):return {n for n in a if n>=4 and n&(n-1)==0}
def stems():
 out={}
 for e in E:
  u,v=e;h=g.copy();h[u]^=1<<v;h[v]^=1<<u;C=path_list(h,V,u,v)
  for s in ports:
   out[e,s]={len(c)+2*(len(q)-1) for c in C for z in c if s not in c or s==z for q in path_list(g,(V-set(c))|{z},s,z)}
 return out
def ring_turn(a,b,r):
 # The ring uses p between a and b; the stem from remaining port r meets p only at z.
 out={}
 for p in path_list(g,V,a,b):
  for z in p:
   if r in p and r!=z:continue
   for q in path_list(g,(V-set(p))|{z},r,z):
    out.setdefault(len(p)+2*(len(q)-1),(p,q))
 return out
def compatibility(n,bare=0):
 ts=stems();reports={}
 for h in range(3,n+1):
  direct=bool(powers(range(4*h,7*h+1)))
  for k in range(bare+1):
   # k ordinary H7's between target pole and marked ring vertex; their physical path costs 4..7 conservatively.
   intermediate={2*i for i in range(4*k,7*k+1)}
   ringothers=set(range(4*(h-1),7*(h-1)+1))
   bad=[];hits=set()
   for (e,s),T in ts.items():
    for r in ports:
     a,b=[i for i in ports if i!=r]
     H=sumset(sumset(sumset(T,ring_turn(a,b,r)),ringothers),intermediate)
     B=powers(x+2 for x in H)
     if not B:bad.append([e,s,r,min(H)+2,max(H)+2])
     hits|=B
   reports[h,k]=dict(direct=direct,pairBad=bad,powers=sorted(hits))
 return reports
if __name__=='__main__':
 R=compatibility(32,12)
 Path(__file__).with_name('h7_active_clean_ring.json').write_text(json.dumps({f'{h},{k}':x for (h,k),x in R.items()}))
 for h in range(3,33):
  print(h,'base direct',R[h,0]['direct'],'forbidden distances', [k+1 for k in range(13) if R[h,k]['direct'] and not R[h,k]['pairBad']])
 print('ring-attachment local spectra',[sorted(ring_turn(*[x for x in ports if x!=r],r))for r in ports])
