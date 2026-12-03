"""Exact K5 reduction without SAT or external packages."""
from itertools import combinations,permutations,product
vset=tuple(range(5));cycles=[]
for vs in combinations(vset,4):
    a,*rest=vs
    for p in permutations(rest):
        if p[0]<p[-1]:cycles.append((a,*p))
all_cycles=(1<<len(cycles))-1
orders=[];legal=[]
for v in vset:
    ns=tuple(w for w in vset if w!=v)
    os=[p for p in permutations(ns)if p[0]<p[-1]]
    orders.append(os);masks=[]
    for order in os:
        mask=0
        for i,c in enumerate(cycles):
            if v not in c:mask|=1<<i;continue
            j=c.index(v)
            if abs(order.index(c[j-1])-order.index(c[(j+1)%4]))==1:mask|=1<<i
        masks.append(mask)
    legal.append(masks)
cliques=[sum(1<<i for i,c in enumerate(cycles)if u not in c)for u in vset]
edge_sets=[{tuple(sorted((v,c[i-1])))for i,v in enumerate(c)}for c in cycles]
matching_masks=[sum(1<<i for i,e in enumerate(edge_sets)if not e.intersection((a,b)))
                for a,b in combinations(combinations(vset,2),2)if set(a).isdisjoint(b)]
need_matching=0;total=0
for b,c,d,e in product(*legal[1:]):
    possible=legal[0][0]&b&c&d&e
    total+=1
    if all(clique&possible for clique in cliques):
        need_matching+=1
        assert any(not (m&possible)for m in matching_masks)
assert (total,need_matching)==(20736,1)
print(total,'rotations after fixing one vertex; precisely',need_matching,'need a spanning K5 minus matching.')
