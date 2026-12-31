"""Finite matched-tree checks, with exact fair-branch probabilities."""
from collections import Counter
from random import Random

if not __debug__:
    raise RuntimeError("enable assertions")
rng = Random(1701)
totals = Counter()


def dyadic(d):
    return d >= 4 and d & (d-1) == 0


def trial(h):
    forks, rails, leaves = set(), {}, []
    # Both copies of a tree are represented by the word of the vertex.
    def grow(w):
        if len(w)==h:
            leaves.append(w)
        elif len(w)%2==0 and rng.randrange(4)==0:
            rails[w] = {1}
            grow(w+'0')
        else:
            forks.add(w)
            grow(w+'0')
            grow(w+'1')
    grow('')
    def distance(u,v):
        i=0
        while i<min(len(u),len(v)) and u[i]==v[i]:
            i+=1
        return len(u)+len(v)-2*i
    rng.shuffle(leaves)
    for w in leaves:
        ban=set()
        for v,Y in rails.items():
            sep=2*distance(w,v)
            for y in Y:
                for k in range(2,12):
                    ban.add((1<<k)-sep-y)
        opts=set(range(4,551))-ban
        assert len(opts)>=4
        rails[w]=set(rng.sample(sorted(opts),4))
    for v,X in rails.items():
        for u,Y in rails.items():
            if v<u:
                delta=2*distance(v,u)
                assert all(not dyadic(a+b+delta) for a in X for b in Y)
    T={}
    for v,X in rails.items():
        for i in range(len(v)+1):
            T.setdefault(v[:i],set()).update(2*len(v)+a for a in X)
    denom=1<<h
    mass=Counter()
    events=Counter()
    for v in leaves:
        binary=[i for i in range(h) if v[:i] in forks]
        wt=1<<(h-len(binary))
        totals["rays"]+=1
        for a in T[v]:
            nforced=0
            nref=0
            for i in binary:
                sib=v[:i]+str(1-int(v[i]))
                has=a in T[sib]
                nforced+=not has
                if any((1<<k)+4*i-a in T[v[:i]] for k in range(2,12)):
                    assert not has
                    nref+=1
            for l in range(1,nforced+1):
                mass[a,l]+=wt
            totals["reflected binary levels"]+=nref
            assert nref<=nforced
            for b in T[v]:
                if (a+b)%4: continue
                hits=0
                for i in range(h):
                    inc=(a+b)//4-i
                    if not dyadic(4*inc):
                        continue
                    if i in binary:
                        hits+=1
                    else:
                        assert all((a+b)//2-u not in T[v] for u in rails[v[:i]])
                for l in range(1,hits+1):
                    events[a,b,l]+=wt
    for (x,l),m in mass.items():
        assert m*(1<<l)<=denom
    for (x,y,l),m in events.items():
        assert m*(1<<l)<=denom
    totals["positive probability tests"]+=len(mass)+len(events)
    totals["trees"]+=1

for h in range(2,8):
    for _ in range(20):
        trial(h)

for i in range(5,80):
    for u in range(1,120):
        for p in [u,u+35,200]:
            D=1<<((u+i-1).bit_length())
            a=min(p,max(0,D-u-2*i))
            assert i<=D-u-a<=2*i
            totals["clamped targets"]+=1
for k in sorted(totals): print(k,totals[k])
print("Finite controls only")
