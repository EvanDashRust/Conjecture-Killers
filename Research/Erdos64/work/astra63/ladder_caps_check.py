"""Finite check for ladder_caps.md. No conjecture or growing-order test."""
from itertools import combinations,product
from collections import Counter

def matchings(S):
    if not S:
        yield set()
        return
    x,*R=S
    for y in R:
        for M in matchings([z for z in R if z!=y]):
            yield M|{(x,y)}

names=('A','B','C','E')
AA,BB,CC,EE=({(0,4),(1,5),(2,3)}, {(0,4),(3,5),(1,2)},
             {(0,3),(4,5),(1,2)}, {(0,3),(1,5),(2,4)})
local=[AA,BB,CC,EE]
outside=list(matchings(list(range(6))))
assert len(outside)==15
choices=Counter()
for M in outside:
    cnt=0
    for L in local:
        if M & L:
            continue
        seen={0}
        for _ in range(6):
            seen.update(b for a,b in M|L if a in seen)
            seen.update(a for a,b in M|L if b in seen)
        assert len(seen)==6
        cnt+=1
    assert cnt>0
    choices[cnt]+=1
print('exterior matchings',len(outside),'available counts',sorted(choices.items()))

def routed(n,i,j,sa,sb):
    # Physical path and edge check. X has rung sockets at 4*t and both
    # neighboring sockets available, simple short edges stand for long arms.
    a,b=4*i+sa,4*j+sb
    hi=4*(n+1)
    X=lambda k: ('X',k)
    Y=lambda k: ('Y',k)
    ends=[X(0),X(hi),Y(hi),Y(0),'a','b']
    def rail(R,p,q):
        step=1 if q>=p else -1
        return [R(v) for v in range(p,q+step,step)]
    x=lambda p,q:rail(X,p,q)
    y=lambda p,q:rail(Y,p,q)
    def via(p,r,q):
        return x(p,4*r)+y(4*r,q)
    L,R=i-1,j+1
    edges={frozenset([V(k),V(k+1)]) for k in range(hi) for V in (X,Y)}
    edges|={frozenset([X(4*r),Y(4*r)]) for r in range(1,n+1) if r not in (i,j)}
    edges|={frozenset([X(a),'a']),frozenset([X(b),'b'])}
    f=x(0,a)+['a']
    g=x(hi,b)+['b']
    routes=[[f,g,y(0,hi)],
            [f,['b']+via(b,j-1,0),via(hi,R,hi)],
            [via(0,L,0),['a']+x(a,b)+['b'],via(hi,R,hi)],
            [via(0,L,0),g,['a']+via(a,i+1,hi)]]
    for paths,M in zip(routes,local):
        sites=[v for p in paths for v in p]
        assert len(set(sites))==len(sites)
        assert {tuple(sorted([ends.index(p[0]),ends.index(p[-1])])) for p in paths}==M
        assert all(frozenset([u,v]) in edges for p in paths for u,v in zip(p,p[1:]))
count=0
for n in range(11,31):
    for i,j in combinations(range(4,n-2),2):
        if j-i<4:
            continue
        for sa,sb in product((-1,0,1),repeat=2):
            routed(n,i,j,sa,sb)
            count+=1
print('rail placements checked',count,'disjoint local systems',4*count)
