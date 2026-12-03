from pathlib import Path
from math import gcd
from itertools import product,combinations_with_replacement
from collections import Counter
from verify_odd_winding import *
D=Path(__file__).resolve().parent
ss=spectra();sv=sorted({a for a,b in ss},key=lambda a:tuple(sorted(a)))
def xs(vals,f=str):return '['+','.join(f(v)for v in vals)+']'
def pr(q):return '('+','.join(map(str,q))+')'
def ar(vals,f):return '#[\n'+',\n'.join('  '+f(v)for v in vals)+']'
def row(*v):return '⟨'+','.join(v)+'⟩'
def put(n,t,d,f=str):return 'def '+n+' : Array '+t+' := '+ar(d,f)+'\n'
data=[]
data.append(put('spectra','(List Nat)',sv,lambda s:xs(sorted(s))))
data.append(put('types','Lobe',ss,lambda q:row(str(sv.index(q[0])),xs(sorted(q[1]),pr))))
# Certify each claimed frequency and rooted (cycle,stem) for each raw pole label.
proofs=[]
for E,es,n in ((E7,E7,7),(E15,[(5,6)],15)):
 for e in es:
  cs=list(paths(tuple(x for x in E if x!=e),*e))
  for s in range(3):
   options={};cycles={}
   for c in cs:
    cycles[len(c)]=c
    for p in anchored(E,c,s):options[len(c),len(p)-1]=(c,p)
   tag=ss.index((frozenset(cycles),frozenset(options)))
   proofs.append(row(str(tag),xs([cycles[k]for k in sorted(cycles)],xs),xs([options[k]for k in sorted(options)],lambda z:'('+xs(z[0])+','+xs(z[1])+')')))
data.append(put('lobeEvidence','LobeEvidence',proofs))
# Common connector ranges at clean intermediate poles, one path per length.
media=[]
for E in (E7,E15):
 for ab in ((0,1),(0,2),(1,2)):
  l,u=(6,14)if E==E15 and ab==(0,1)else (4,7)
  opts=list(paths(E,*ab));media.append([next(p for p in opts if len(p)==x)for x in range(l,u+1)])
data.append(put('mediaPaths','(List Path)',media,lambda v:xs(v,xs)))
# The orders in marked invariant-factor models independently determine the
# representatives. Rounding line/free axial orders down to zero is conservative.
def mask(z):return sum(1<<index[p]for p in z)
S=sorted(signatures(),key=lambda x:mask(x[0]))
zindex={z:i for i,(z,m,n)in enumerate(S)}
def bitij(k,j):return (k-1)*K+j-1
V=[usable(z)for z,m,n in S]
data.append(put('reps','Rep',zip(S,V),lambda a:row(str(mask(a[0][0])),str(a[0][1]),str(a[0][2]),str(sum(1<<bitij(*w)for w in a[1])))))
raw=[(0,0,0,0)]
for x in range(6):
 for y in range(-5,6):
  if (x>0 or x==0 and y>0)and gcd(x,y)%2:raw.append((1,x,y,0))
for i in range(1,51,2):
 for j in range(1,50//i+1,2):
  for r in range(i):raw.append((2,i,r,j))
rawmap=[]
for kind,x,y,j in raw:
 if kind==0:z=frozenset({(0,0)});m=n=0
 elif kind==1:
  z=frozenset((u,v)for u,v in box if u*y==v*x and ((u%x==0)if x else v%y==0));m=x if y==0 else 0;n=y if x==0 else 0
 else:
  z=frozenset((u,v)for u,v in box if v%j==0 and (u-v//j*y)%x==0);m=x;n=j*x//gcd(x,y)
 if (1,0)in z or(0,1)in z:rawmap.append(999);continue
 rep=zindex[z];_,mm,nn=S[rep];assert mm in [0,m]and nn in [0,n];rawmap.append(rep)
data.append(put('rawMap','Nat',rawmap))
# Exact witnesses for the local ordinal exclusions. We only need the attained
# sums, never an assertion that a missing sum is impossible.
local=[]
for t in sv:
 for m in range(51):
  vals={0:()}
  for j in range(m):
   temp={}
   for v,seq in vals.items():
    for x in t:temp.setdefault(v+x,seq+(x,))
   vals=temp
  seq=next((seq for v,seq in vals.items()if v>=4 and v&(v-1)==0),None)
  if seq is None:local.append([])
  else:local.append([seq.count(x)for x in sorted(t)])
data.append(put('localCounts','(List Nat)',local,xs))
# Use a small hitting set of k,j options; each one carries literal route
# lengths for both lobes and the two independently tunable media.
sigs=[];weights=Counter()
for aidx,(ca,A) in enumerate(ss):
 for bidx,(cb,B) in enumerate(ss):
  if aidx>bidx:continue
  for r in range(4):
   for sp in range(r+1):
    cases={i for i,(z,m,n) in enumerate(S)if not local[51*sv.index(ca)+m]and not local[51*sv.index(cb)+n]}
    opts={}
    for k,j in product(range(1,6),repeat=2):
     minp=4*r+2*sp;maxp=7*r+7*sp
     found=None
     for (c,h),(f,d)in product(sorted(A),sorted(B)):
      base=k*c+j*f+2*(h+d+1)
      for power in (4,8,16,32,64,128,256,512,1024,2048):
       dif=power-base
       if dif%2==0 and 2*minp<=dif<=2*maxp:
        p1=p2=dif//2
        found=(k,j,c,h,f,d,p1,p2);break
      if found:break
     if found:opts[k,j]=found
    selected=[]
    while cases:
     kj=max(opts,key=lambda p:sum(p in V[i]for i in cases))
     rem={i for i in cases if kj not in V[i]};assert len(rem)<len(cases)
     selected.append(opts[kj]);cases=rem
    weights[len(selected)]+=1
    sigs.append(row(str(aidx),str(bidx),str(r),str(sp),xs(selected,lambda z:row(*map(str,z)))))
data.append(put('routes','RouteCase',sigs))
front=(D/'odd_winding_lean_front.inc').read_text(encoding='utf-8-sig')
back=(D/'odd_winding_lean_checks.inc').read_text(encoding='utf-8-sig')
(D/'OddWindingChecks.lean').write_text(front+'\n'.join(data)+'\n'+back,encoding='utf-8')
print('raw',len(rawmap),'rep',len(S),'choice histogram',dict(weights))
