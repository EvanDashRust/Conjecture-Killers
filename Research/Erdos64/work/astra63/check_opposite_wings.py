"""Independent finite tests for the opposite-wing and bottleneck calculations."""
from itertools import product, combinations
from collections import Counter
from random import Random
rng=Random(640080)
c=Counter()
for lengths in product((3,4,5),repeat=4):
    costs=set()
    for a,b in product(lengths[:2],lengths[2:]):
        for i,j in product((0,1),repeat=2):
            tails=[1+(4 if t==0 else 5)+int(t==0) for t in (i,j)]
            assert tails==[6,6]
            for q in range(2,8):
                costs.add(a+b+sum(tails)+4+q)
                c['cycle prices']+=1
    assert (32 in costs)==(max(lengths[:2])+max(lengths[2:])>8)
    if 32 not in costs:
        c['arithmetic survivors']+=1

for trial in range(2500):
    n=rng.randrange(2,6)
    sets=[[(i,j) for i in range(n)] for j in range(5)]
    adj={}
    for l in range(4):
        for v in sets[l]:
            adj[v]=rng.sample(sets[l+1],rng.randint(1,min(n,3)))
    sources=rng.sample(sets[0],rng.randint(1,n))
    groups=[{sources[0]},{sources[-1]}]
    for v in sources[1:-1]:
        groups[rng.randrange(2)].add(v)
    if rng.randrange(5)==0:
        groups[1].add(sources[0])
    paths={v:[frozenset((v,))] for v in sets[4]}
    dom={v:{v} for v in sets[4]}
    for l in reversed(range(4)):
        for v in sets[l]:
            paths[v]=[p|{v} for w in adj[v] for p in paths[w]]
            dom[v]={v}|set.intersection(*(dom[w] for w in adj[v]))
            assert dom[v]==set.intersection(*map(set,paths[v]))
            c['vertex intersections']+=1
    common=set.intersection(*(dom[b] for b in sources))
    disjoint=any(s.isdisjoint(t) for a in groups[0] for b in groups[1] for s in paths[a] for t in paths[b])
    assert disjoint == (not common)
    c['layered graphs']+=1
for k in sorted(c):
    print(k,c[k])
