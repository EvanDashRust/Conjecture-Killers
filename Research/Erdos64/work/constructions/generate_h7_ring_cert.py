from pathlib import Path
import itertools,json,sys
from h7_single_active_ring import candidates,E,bits_ok
from h7_active_clean_ring import g,V,path_list,ports,ring_turn
BASE=Path(__file__).resolve().parent
P=list(itertools.combinations(ports,2))
theta=[]
for h in [3,5,6,7]:
 for e in E:
  for a,b in P:
   T=[]
   for sig,ct,arms in candidates(a,b,e)[1]:
    k=next(i for i,(_,s)in enumerate(sig)if s);i,j=[i for i in range(3)if i!=k]
    if abs(sig[i][0]-sig[j][0])!=1:continue
    if all(bits_ok(4*(h-1)+1+m,7*(h-1)+1+m)for m in (ct,ct-len(arms[i])+1,ct-len(arms[j])+1)):
     T.append([list(arms[x])for x in (i,j,k)])
   assert T
   theta.append(min(T,key=lambda ar:(sum(map(len,ar)),ar)))
active=[]
for e in E:
 u,v=e;cut=g.copy();cut[u]^=1<<v;cut[v]^=1<<u
 for s in ports:
  t={}
  for c in path_list(cut,V,u,v):
   for z in c:
    if s in c and s!=z:continue
    for q in path_list(g,(V-set(c))|{z},s,z):
     t.setdefault(len(c)+2*(len(q)-1),(list(c),list(q)))
  active.append([t[c] for c in sorted(t)])
attach=[]
for r in ports:
 a,b=[q for q in ports if q!=r]
 d=ring_turn(a,b,r)
 attach.append([[list(p),list(s)]for _,(p,s)in sorted(d.items())])
# Only ordinary routes through clean poles are used, one literal witness for
# each length in [4,7] at each of the three port pairs.
clean=[]
for a,b in P:
 paths=path_list(g,V,a,b)
 clean.append([next(list(p)for p in paths if len(p)==k)for k in [4,5,6,7]])
raw=dict(edges=E,pairs=P,oneSizes=[3,5,6,7],cleanCases=[(3,1),(3,2),(4,1),(5,1)],thetas=theta,stems=active,attachments=attach,cleanTurns=clean)
(BASE/'H7LocalRingWitnesses.json').write_text(json.dumps(raw,separators=(',',':')))
def lst(a,f=str):return '['+','.join(f(x)for x in a)+']'
def pair(x):return '('+','.join(map(str,x))+')'
def route(x):return lst(x)
def pairroute(x):return '('+route(x[0])+','+route(x[1])+')'
def triple(x):return '('+','.join(map(route,x))+')'
def array(a,f):return '#[\n'+',\n'.join('  '+f(x)for x in a)+']'
front="""import Std

namespace H7LocalRings
set_option maxRecDepth 100000
set_option maxHeartbeats 0
abbrev Path := List Nat
abbrev Stem := Path × Path
abbrev Theta := Path × Path × Path
"""
defs=[('edges','Array (Nat × Nat)',array(E,pair)),('pairs','Array (Nat × Nat)',array(P,pair)),('oneSizes','Array Nat','#[3,5,6,7]'),('cleanCases','Array (Nat × Nat)','#[(3,1),(3,2),(4,1),(5,1)]'),('thetas','Array Theta',array(theta,triple)),('stems','Array (List Stem)',array(active,lambda a:lst(a,pairroute))),('attachments','Array (List Stem)',array(attach,lambda a:lst(a,pairroute))),('cleanTurns','Array (List Path)',array(clean,lambda a:lst(a,route)))]
body=(BASE/'h7_ring_verifier.lean.inc').read_text(encoding='utf-8-sig')
(BASE/'H7LocalRings.lean').write_text(front+'\n'.join(f'def {n} : {ty} := {v}\n'for n,ty,v in defs)+'\n'+body,encoding='utf-8')
