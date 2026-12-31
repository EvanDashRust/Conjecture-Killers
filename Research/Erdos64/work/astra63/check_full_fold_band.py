"""Small terminal and repeated-label checks for full_fold_band.md."""
from itertools import product

if not __debug__:
    raise RuntimeError("enable assertions")

def avoid(G, marks):
    def visit(a,x,used,length):
        if length in (2,6) and x in marks:
            return False
        if length==6:
            return True
        return all(visit(a,y,used|{y},length+1) for y in G[x] if y not in used)
    return all(visit(a,a,{a},0) for a in marks)


def chain(items, last, spare):
    G=[set(),set()]
    def path(a,b,k):
        if not k:
            return False
        for _ in range(k-1):
            v=len(G)
            G.append({a})
            G[a].add(v)
            a=v
        if b in G[a]:
            return False
        G[a].add(b)
        G[b].add(a)
        return True
    a,b=0,1
    prices=[]
    overhead=0
    for j,(q,l,r) in enumerate(items):
        if not path(a,b,q):
            return None
        prices.append(overhead+q)
        if l:
            c=len(G)
            G.append(set())
            assert path(a,c,l)
            a=c
        if r:
            c=len(G)
            G.append(set())
            assert path(b,c,r)
            b=c
        overhead+=l+r
    # last branch already includes residual flanks of its series expansion
    prices.append(overhead+last)
    if not path(a,b,last):
        return None
    hole=len(G)-last+spare
    assert hole not in [0,1] and len(G[hole])==2
    marks={0,1}|{x for x in range(len(G)) if x!=hole and len(G[x])==2}
    assert max(prices)<=27
    if avoid(G,marks):
        return max(prices)


# The run lemma already eliminates R and bounds P count by four. Allow
# all P types and all flanks in this range. Check xy pricing independently.
cases=0
active=0
best=0
def build(prefix, paid, allowed):
    global cases,best,active
    for q in ([1] if not prefix else [1,2,3]):
        mods = {m for m in allowed if (paid+q-1)%m==0}
        if not mods:
            continue
        for last in range(2,7):
            if not any((paid+last-1)%m==0 for m in mods):
                continue
            if q+last in [4,8]:
                continue
            for spare in range(1,last):
                cases+=1
                val=chain(prefix+[(q,0,0)],last,spare)
                if val:
                    active+=1
                    best=max(best,val)
        if len(prefix)<3:
            for l,r in product(range(4),repeat=2):
                if l+r and (q==1 or max(l,r)<=1):
                    build(prefix+[(q,l,r)],paid+l+r,mods)

build([],0,set(range(3,28)))
print("chain candidates",cases,"passed partial mark test",active,"maximum",best)

paid=0
assert active == 0
for L in range(4,100):
    C=L*L+2
    for a,b in product([L,L+1,2*L,C-1,C],repeat=2):
        assert L<=a+b<=2*C
        paid+=1
print("long pair extremes",paid)
