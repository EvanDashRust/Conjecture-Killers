"""Independent finite checks for mixed H7A/H15 quotient rings.
Run with standard CPython, no local dependencies. Every enumerated path
is derived afresh from the explicitly listed undirected edges."""
from collections import Counter
from functools import lru_cache
from itertools import product,combinations,combinations_with_replacement
from pathlib import Path
import json
E7=((0,5),(0,6),(1,3),(1,5),(2,4),(2,6),(3,4),(3,5),(4,6))
E15=((0,9),(0,13),(1,10),(1,14),(2,11),(2,12),(3,7),(3,9),(3,11),(4,8),(4,10),(4,12),(5,6),(5,7),(5,13),(6,8),(6,14),(7,13),(8,14),(9,11),(10,12))
P=tuple(combinations(range(3),2))
CENTRAL={(0,5),(0,6),(3,4)}
TYPES={'7g':(3,7),'7b':(4,7),'15n':(4,8),'15s':(6,14)}
def hit(l,u):return l<=u and 1<<(l-1).bit_length()<=u
def interval(a,b):return set(range(a,b+1))
def charge(path,e):
 return sum(int((a,b)==e)-int((b,a)==e) for a,b in zip(path,path[1:]))
@lru_cache(None)
def paths(E,start,end,forbidden=frozenset()):
 adj={}
 for a,b in E:
  adj.setdefault(a,[]).append(b);adj.setdefault(b,[]).append(a)
 def grow(path):
  v=path[-1]
  if v==end:yield path;return
  for w in adj.get(v,()):
   if w not in path and w not in forbidden:yield from grow(path+(w,))
 return tuple(grow((start,)))
def anchored(E,path,r):
 for z in path:
  for q in paths(E,r,z,frozenset(path)-{z}):
   if set(q)&set(path)=={z}:yield q
@lru_cache(None)
def active(e,s):
 D=set()
 for p in paths(tuple(x for x in E7 if x!=e),*e):
  for q in anchored(E7,p,s):D.add(len(p)+2*(len(q)-1))
 return D
@lru_cache(None)
def attach(N,r):
 E=E7 if N==7 else E15;a,b=[x for x in range(3)if x!=r]
 D={}
 for p in paths(E,a,b):
  c=charge(p,(5,6))if N==15 else 0
  lengths,stems=D.setdefault(c,(set(),set()))
  lengths.add(len(p))
  for q in anchored(E,p,r):stems.add(len(p)+2*(len(q)-1))
 return tuple(D.values())
def check_ranges():
 for ab in P:
  d={len(p)for p in paths(E7,*ab)}
  assert d==interval(4 if ab==(1,2)else 3,7)
  ps=paths(E15,*ab); is_special=ab==(0,1); mask=21842 if is_special else 0
  def valid(p):
   return all((mask>>b&1)-(mask>>a&1)==int((a,b)==(5,6))-int((b,a)==(5,6))for a,b in zip(p,p[1:]))
  assert {len(p)for p in ps if valid(p)}==interval(6 if is_special else 4,14 if is_special else 8)
  assert {len(p)for p in ps}==interval(6 if is_special else 4,15)
def clean_rings():
 summaries={}
 for h,d in [(3,1),(3,2),(4,1),(5,1)]:
  hist=Counter()
  intermediates=('none',)if d==1 else TYPES
  for others in combinations_with_replacement(TYPES,h-1):
   lo=sum(TYPES[x][0]for x in others);hi=sum(TYPES[x][1]for x in others)
   for (N,r),inter,e,s in product(product((7,15),range(3)),intermediates,E7,range(3)):
    own=('7b'if r==0 else'7g')if N==7 else('15s'if r==2 else'15n')
    l,u=TYPES[own]
    if hi+u>=2*(lo+l):
     hist['all_orders_ring']+=1;continue
    if inter=='none':il=iu=0
    else:
     il,iu=TYPES[inter]
     if inter.startswith('15'):iu=15  # any one base joining path suffices
    A=active(e,s)
    def barbell(o):
     B,R=o
     return any(hit(lo+b,hi+b)for b in B) and any(hit(a+b+2+2*j+lo,a+b+2+2*j+hi)for a,b,j in product(A,R,range(il,iu+1)))
    if any(barbell(o)for o in attach(N,r)):
     hist['one_lap_or_barbell']+=1;continue
    if h==5 and d==1 and others.count('15s')+int(N==15 and r!=2)==1:
     hist['allowed_d7_k1']+=1;continue
    # Actual unblocked mark state of the unique tight configuration.
    assert h==3 and d==2 and others==('7b','7b') and N==7 and r==0 and inter=='15s' and e in CENTRAL and s in (1,2),(h,d,others,N,r,inter,e,s)
    assert 6 in A
    assert (1,3,4,2)in paths(E7,1,2) and (0,5,1)in anchored(E7,(1,3,4,2),0)
    assert 6+2+2*14+2*2+2*12==64
    # Every H7A central coedge has all circuit lengths 5,6,7 through it.
    assert interval(5,7)<={len(p)for p in paths(tuple(x for x in E7 if x!=e),*e)}
    hist['two_lap_barbell']+=1
  summaries[f'{h},{d}']=dict(hist)
 return summaries
@lru_cache(None)
def theta(e,ab):
 g=E7+(ab,);L=[]
 for s,t in combinations(range(7),2):
  for arms in combinations(paths(g,s,t),3):
   if any(set(x[1:-1])&set(y[1:-1])for x,y in combinations(arms,2)):continue
   sig=[(charge(q,e),charge(q,ab))for q in arms]
   if sum(abs(j)for i,j in sig)!=1:continue
   outer=next(i for i,(_,j)in enumerate(sig)if j)
   x,y=[i for i in range(3)if i!=outer];z=outer
   ar=tuple(arms[i]for i in (x,y,z))
   si=tuple(sig[i]for i in (x,y,z))
   k=sum(len(q)-1 for q in ar)-1
   L.append((ar,si,k))
 return L
def choose_uniform(e,ab,lo,hi):
 for ar,sig,k in theta(e,ab):
  if abs(sig[0][0]-sig[1][0])==1 and all(hit(lo+x,hi+x)for x in (k,k-(len(ar[0])-1),k-(len(ar[1])-1))):return ar
def coedge(e,ab,k,m):
 # A vertex potential presents all voltages as a signed single-edge shift.
 E=E7+(ab,)
 for f,sgn in product(E,(-1,1)):
  p={0:0};stack=[0];ok=True
  for u in stack:
   for a,b in E:
    if u not in (a,b):continue
    v=b if u==a else a;sg=1 if u==a else -1
    z=p[u]+sg*(int((a,b)==e)+k*int((a,b)==ab)-sgn*int((a,b)==f))
    if m:z%=m
    if v not in p:p[v]=z;stack.append(v)
    elif p[v]!=z:ok=False;break
   if not ok:break
  if not ok:continue
  # Every physical circuit through f uses f once and the rest of its path
  # in a single sheet. Sumsets across cyclically distinct sheets are simple.
  lengths=set()
  for q in paths(tuple(x for x in E if x!=f),*f):
   if f==ab or charge(q,ab):lengths.update(range(len(q)-1+29,len(q)-1+58))
   else:lengths.add(len(q))
  if {6}|interval(32,60)<=lengths:return [f,sgn,[p[v]for v in range(7)]]
def detour(e,ab,k,m):
 a,b=ab;start=(a,0);target=(b,k%m if m else k);seen={start};seq=[start]
 def dfs():
  v,i=seq[-1]
  if seq[-1]==target:return tuple(seq)if hit(29+len(seq)-1,57+len(seq)-1)else None
  if len(seq)>=16:return
  for s,t in E7:
   if v not in (s,t):continue
   w=t if v==s else s;j=i+int((v,w)==e)-int((w,v)==e)
   if m:j%=m
   elif not -2<=j<=2:continue # at most 4 apart, distinct for every order ≥5
   if (w,j)in seen:continue
   seen.add((w,j));seq.append((w,j));found=dfs()
   if found:return found
   seq.pop();seen.remove((w,j))
 return dfs()
def branch(e,ab,k,m):
 def zero(v):return (v%m if m else v)==0
 def equal(x,y):
  v,i=x[0]-y[0],x[1]-y[1]
  # In comparing the three distinct arms, at most one uses the outer edge.
  assert abs(i)<=1
  return (i==0 and zero(v))if k is None else zero(v+i*k)
 for p in paths(E7,*ab):
  if equal((charge(p,e),0),(0,1))and hit(29+len(p)-1,57+len(p)-1):return 'grounded',p
 for ar,sig,c in theta(e,ab):
  if hit(29+c,57+c)and all(not equal(x,y)for x,y in combinations(sig,2)):return 'theta',ar
 assert k is not None
 c=coedge(e,ab,k,m)
 if c:return 'one_edge',c
 p=detour(e,ab,k,m);assert p,(e,ab,k,m)
 return 'detour',p
def one_active():
 hist=Counter();branches=[]
 for h in range(3,8):
  for ks in range(h):
   if not (h in (5,6) or h in (3,7) and ks!=1 or h==4 and ks>0):continue
   lo=4*(h-1)+2*ks+1;hi=7*(h-1)+7*ks+1
   for e,ab in product(E7,P):
    U=choose_uniform(e,ab,lo,hi)
    if U:hist['uniform']+=1;continue
    if 2*ks-(h-1-ks)-2>=0:hist['balanced_score']+=1;continue
    assert (h,ks)==(7,2)
    for m,k in product((2,3,4,0),(None,-2,-1,0,1,2)):
     kind,witness=branch(e,ab,k,m);hist[kind]+=1
     branches.append((e,ab,m,k,kind,witness))
 return hist,branches
if __name__=='__main__':
 check_ranges();summary=clean_rings();counts,branches=one_active()
 print('clean configurations',json.dumps(summary,sort_keys=True))
 print('one-active cases',sorted(counts.items()))
 out=dict(clean=summary,single=counts,branches=branches)
 Path(__file__).with_name('mixed_local_short_rings.json').write_text(json.dumps(out,separators=(',',':')))
