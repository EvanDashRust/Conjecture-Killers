"""Finite controls for weighting, cyclic price profiles, and the height potential."""
from random import Random
from collections import Counter
rng = Random(7604)
C = Counter()


def witnesses(col, J):
    weight = [1]*len(col)
    for i in range(0,len(col)-J+1,J):
        v = next(x for x in range(i+1,i+J) if col[x]!=col[i])
        weight[i] += J
        weight[v] += J
    assert sum(weight)<=3*len(col)
    return weight


for J in range(2,13):
    for _ in range(22):
        d=rng.choice(range(2,J+1))
        prefix=list(range(d))
        if d>2:
            prefix[2:] = rng.choices(range(d), k=d-2)
        n = 8*J+rng.randrange(J)
        col = (prefix*(n//d+1))[:n]
        wt=witnesses(col,J)
        for i in range(n-4*J+1):
            counts=Counter()
            total=0
            for j in range(i,n):
                counts[col[j]]+=wt[j]
                total+=wt[j]
                if j-i+1>=4*J:
                    assert 2*(total-max(counts.values()))>=j-i+1
                    C['weighted intervals']+=1

def profile(r):
    b = 1 << (8*r*r+30).bit_length()
    h = [rng.randint(1,r) for _ in range(rng.randrange(2,2*r+1))]
    # Force a child containing all the labels in this control.
    quota = Counter({level:min(h.count(level),2) for level in set(h)})
    H=sum(a*z for a,z in quota.items())
    d=4*b-H
    assert 3*b<=d<4*b
    a = rng.randrange(len(h))
    z = rng.randrange(len(h))
    length = d if a!=z else 2*d
    need=quota.copy()
    for x in {a,z}:
        need[h[x]]-=1
    middle=[]
    # Child [b,2b) is strictly inside [0,d].
    order=list(range(len(h)))
    rng.shuffle(order)
    for i,x in enumerate(order):
        if x in {a,z} or not need[h[x]]:
            continue
        need[h[x]]-=1
        middle.append((i+b,x))
    assert not any(need.values())
    stations=[(0,a)]+middle+[(length,z)]
    if a!=z:
        stations.append((0,a))
    names=[x for i,x in stations[:-1]]
    assert len(names)==len(set(names))==sum(quota.values())
    assert 2<=len(names)<=2*r
    transition=[]
    for (i,x),(j,y) in zip(stations,stations[1:]):
        assert x!=y
        transition.append(abs(j-i)+h[x]+h[y])
    assert sum(transition)==8*b
    coords=[i for i,x in stations[:-1]]
    levels=[h[x] for x in names]
    if a==z:
        coords.append(length)
        levels.append(levels[0])
    else:
        coords.append(0)
        levels.append(levels[0])
    assert transition==[abs(j-i)+x+y for i,j,x,y in
                        zip(coords,coords[1:],levels,levels[1:])]
    C['closed repeat' if a==z else 'distinct extremes']+=1

for r in range(1,65):
    for _ in range(60):
        profile(r)
    for k in range(1,r+1):
        D=1<<(2*k).bit_length()
        d=D-2*k
        assert 1<=d<=2*r
        C['shift bounds']+=1
for key in sorted(C):
    print(key,C[key])
