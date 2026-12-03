"""Independent replay of literal H7 ring lemmas using just the standard library."""
from itertools import combinations, product
from pathlib import Path
import json
D=json.loads(Path(__file__).with_name('H7LocalRingWitnesses.json').read_text())
edges=[(0,5),(0,6),(1,3),(1,5),(2,4),(2,6),(3,4),(3,5),(4,6)]
pairs=list(combinations(range(3),2))
assert D['edges']==list(map(list,edges)) and D['pairs']==list(map(list,pairs))
assert D['oneSizes']==[3,5,6,7] and D['cleanCases']==[[3,1],[3,2],[4,1],[5,1]]
def steps(p):
 return [tuple(sorted(x))for x in zip(p,p[1:])]
def path(p,extra=()):
 return bool(p) and len(set(p))==len(p) and all(x in edges or x in extra for x in steps(p))
def dyadic(lo,hi):return any(4<=2**k and lo<=2**k<=hi for k in range(16))
def stem(route,q,s):
 return path(route) and path(q) and q[0]==s and set(route)&set(q)=={q[-1]}
def cost(a):return len(a[0])+2*(len(a[1])-1)
assert len(D['thetas'])==108
for j,(h,e,ab)in enumerate(product(D['oneSizes'],edges,pairs)):
 x,y,z=D['thetas'][j]
 assert path(x) and path(y) and path(z,[ab]) and len(x)>1 and len(y)>1 and len(z)>1
 assert x[0]==y[0]==z[0] and x[-1]==y[-1]==z[-1] and x[0]!=x[-1]
 assert all(set(m[1:-1]).isdisjoint(n[1:-1])for m,n in combinations((x,y,z),2))
 assert (e in steps(x))!=(e in steps(y)) and steps(z).count(ab)==1
 l=4*(h-1)+1+len(z)-2;u=7*(h-1)+1+len(z)-2
 for add in (len(x)-1,len(y)-1,len(x)+len(y)-2):assert dyadic(l+add,u+add)
assert len(D['stems'])==27 and len(D['attachments'])==3 and len(D['cleanTurns'])==3
for j,(e,s)in enumerate(product(edges,range(3))):
 for r,q in D['stems'][j]:
  assert len(r)>=3 and (r[0],r[-1])==e and stem(r,q,s)
for s,options in enumerate(D['attachments']):
 for r,q in options:
  assert {s,r[0],r[-1]}==set(range(3)) and stem(r,q,s)
for ab,options in zip(pairs,D['cleanTurns']):
 assert [(p[0],p[-1])for p in options]==[ab]*4 and list(map(len,options))==[4,5,6,7] and all(map(path,options))
count=0
for (h,d),active,attach in product(D['cleanCases'],D['stems'],D['attachments']):
 assert dyadic(4*h,7*h)
 intervals=[(cost(x)+cost(y)+2+2*t+4*(h-1),cost(x)+cost(y)+2+2*t+7*(h-1))
 for x in active for y in attach for t in range(4*(d-1),7*(d-1)+1)]
 assert any(dyadic(lo,hi)for lo,hi in intervals)
 count+=1
assert count==324
print('verified 108 three-arm thetas and 324 clean-ring barbell cases')
