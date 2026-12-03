"""Check the aperiodic four-in/four-out auxiliary example and its exact winding obstruction."""
from collections import Counter
from itertools import combinations
from math import gcd

shifts=(0,1,3,9)
sizes=(193,195)
w=13
vertices=[(p,i,j) for p,n in enumerate(sizes) for i in range(n) for j in range(w)]
arcs={v:{(p,(i+1)%sizes[p],(j+s)%w) for s in shifts} for v in vertices for p,i,j in [v]}
for p in range(2):
    arcs[p,0,0].remove((p,1,0))
    arcs[p,0,0].add((1-p,1,0))
assert set(map(len,arcs.values()))=={4}
assert set(Counter(q for ns in arcs.values() for q in ns).values())=={4}
pairs=Counter(tuple(sorted(j)) for ns in arcs.values() for j in combinations(ns,2))
assert max(pairs.values())==1
assert {(a-b)%w for a in shifts for b in shifts if a!=b}==set(range(1,w))
for p,n in enumerate(sizes):
    h=[];v=(p,0,0)
    for _ in range(n*w):
        h.append(v)
        _,i,j=v
        nxt=p,(i+1)%n,(j+(i==0))%w
        assert nxt in arcs[v]
        v=nxt
    assert v==h[0] and len(set(h))==n*w
    assert all((p,(i+1)%n,1) in arcs[p,i,1] for i in range(n))
assert gcd(*sizes)==1
assert all(s>1 and s%2==1 for s in sizes)
for i in range(1,w+1):
    for j in range(1,w+1):
        L=sizes[0]*i+sizes[1]*j
        assert L>64 and L%64==i+3*j and L&(L-1)
print(len(arcs),'sites, two spanning ring cycles, period one, no one-way rectangle;',
      w*w,'possible mixed winding sums exclude dyadics')
