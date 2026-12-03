from pathlib import Path
from itertools import product,combinations,combinations_with_replacement
import json
from verify_mixed_local_rings import *
D=Path(__file__).resolve().parent
def ls(xs,f=str):return '['+','.join(f(x)for x in xs)+']'
def ar(xs,f):return '#[\n'+',\n'.join('  '+f(x)for x in xs)+']'
def pr(p):return '('+','.join(map(str,p))+')'
def tr(rs):return '('+','.join(ls(p)for p in rs)+')'
def struc(fields):return '⟨'+','.join(fields)+'⟩'
def pathrows(xs):return ls(xs,ls)
def data(kind,fields,values):
 return f'def {kind} : Array {fields} := '+ar(values,lambda s:s)+'\n'
vals=[]
# Neutral ranges and full connectors: validating literal paths and a potential.
turns=[]
for n,E in [(7,E7),(15,E15)]:
 for a,b in P:
  ps=paths(E,a,b);special=n==15 and (a,b)==(0,1)
  mask=21842 if special else 0
  def pot(p):
   if n==7:return True
   return all((mask>>v&1)-(mask>>u&1)==(int((u,v)==(5,6))-int((v,u)==(5,6)))for u,v in zip(p,p[1:]))
  l=(6 if special else 4)if n==15 else(4 if (a,b)==(1,2)else 3)
  u=(14 if special else 8)if n==15 else 7
  big=15 if n==15 else 7
  nom=[next(p for p in ps if len(p)==k and pot(p))for k in range(l,u+1)]
  full=[next(p for p in ps if len(p)==k)for k in range(l,big+1)]
  turns.append(struc([str(n),pr((a,b)),str(mask),str(l),str(u),str(big),pathrows(nom),pathrows(full)]))
vals.append(data('turnTable','TurnRow',turns))
# Fixed-transport attachment route length and route+2*stem length witnesses.
ats=[];indices={}
for n,E in [(7,E7),(15,E15)]:
 for r in range(3):
  a,b=[x for x in range(3)if x!=r]
  dd={}
  for P0 in paths(E,a,b):
   k=charge(P0,(5,6))if n==15 else 0
   R,S=dd.setdefault(k,({},{}));R.setdefault(len(P0),P0)
   for q in anchored(E,P0,r):S.setdefault(len(P0)+2*(len(q)-1),(P0,q))
  indices[n,r]=[]
  for k,(R,S) in sorted(dd.items()):
   indices[n,r].append(len(ats))
   ats.append(struc([str(n),str(r),str(k),ls(sorted(R)),pathrows([R[j]for j in sorted(R)]),ls(sorted(S)),ls([S[j]for j in sorted(S)],lambda o:'('+','.join(ls(p)for p in o)+')')]))
vals.append(data('attachTable','AttachRow',ats))
vals.append(data('attachIndices','(List Nat)',[ls(indices[n,r])for n in (7,15)for r in range(3)]))
# Condense active length sets to those previously certified by H7LocalRings.
AS=[sorted(active(e,s))for e in E7 for s in range(3)]
vals.append(data('activeCosts','(List Nat)',[ls(r)for r in AS]))
# All mixed signature rows and fixed one-active thetas. Only two charge
# rows and 27 finite-group rows are handled by separate proof branches.
sk=[(h,k)for h in range(3,8)for k in range(h)if h in (5,6)or(h in(3,7)and k!=1)or(h==4 and k>0)]
vals.append(data('singleSignatures','(Nat × Nat)',[pr(c)for c in sk]))
uniform=[];uniRefs=[]
for h,k in sk:
 for e,ab in product(E7,P):
  lo=4*(h-1)+2*k+1;hi=7*(h-1)+7*k+1
  w=choose_uniform(e,ab,lo,hi)
  if w is None:uniRefs.append(-1)
  else:
   if w not in uniform:uniform.append(w)
   uniRefs.append(uniform.index(w))
vals.append(data('uniformPaths','Theta',[tr(q)for q in uniform]))
vals.append(data('uniformIndex','Int',[str(i)for i in uniRefs]))
# Every exceptional symbolic branch. Deduplicate the actual paths and gauge vectors.
walks=[];thetas=[];gauges=[];refs=[]
for e,ab in product(E7,P):
 for m,k in product((2,3,4,0),(None,-2,-1,0,1,2)):
  kind,w=branch(e,ab,k,m)
  if kind in ('grounded','detour'):
   w=tuple(z[0]for z in w)if kind=='detour'else w
   if w not in walks:walks.append(w)
   refs.append((0 if kind=='grounded'else 2,walks.index(w)))
  elif kind=='theta':
   if w not in thetas:thetas.append(w)
   refs.append((1,thetas.index(w)))
  else:
   f,sgn,p=w;w=(f,sgn,tuple(p))
   if w not in gauges:gauges.append(w)
   refs.append((3,gauges.index(w)))
vals.append(data('branchWalks','Path',[ls(w)for w in walks]))
vals.append(data('branchThetas','Theta',[tr(q)for q in thetas]))
vals.append(data('branchGauges','Gauge',[struc([pr(f),str(s),ls(p)])for f,s,p in gauges]))
vals.append(data('branchRefs','(Nat × Nat)',[pr(c)for c in refs]))
# All possible transformed coedges used by any formula; retain only literal
# alternative circuits as needed to certify one low length plus [32,60].
patterns={}
for j,(e,ab)in enumerate(product(E7,P)):
 for kind,i in refs[24*j:24*j+24]:
  if kind!=3:continue
  f,_,_=gauges[i]
  if (ab,f)in patterns:continue
  E=E7+(ab,);to={6,*range(32,61)};qs=[]
  for q in paths(tuple(x for x in E if x!=f),*f):
   n=len(q);has=f==ab or charge(q,ab)!=0
   gives=interval(n-1+29,n-1+57)if has else {n}
   if gives&to:qs.append(q);to-=gives
  assert not to;patterns[ab,f]=qs
vals.append(data('windingRows','Winding',[struc([pr(ab),pr(f),pathrows(qs)])for (ab,f),qs in patterns.items()]))
# One representative set of quotient types for each clean multiset; the verifier
# recomputes the correct bounds from these counts and quantifies all local labels.
sc=[(h,d)for h,d in [(3,1),(3,2),(4,1),(5,1)]]
cleanSigs=[(h,d,tuple(others),I)for h,d in sc for others in combinations_with_replacement(range(4),h-1)for I in ([4]if d==1 else range(4))]
vals.append(data('cleanSigs','CleanSig',[struc([str(h),str(d),ls(others),str(I)])for h,d,others,I in cleanSigs]))
front=(D/'mixed_lean_front.inc').read_text(encoding='utf-8-sig')
back=(D/'mixed_lean_checks.inc').read_text(encoding='utf-8-sig')
(D/'H7MixedLocalRings.lean').write_text(front+'\n'.join(vals)+'\n'+back,encoding='utf-8')
