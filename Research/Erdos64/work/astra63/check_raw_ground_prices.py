"""Labeled edge-token tests on generated coherent maximizing forests."""
from random import Random
from itertools import count
from collections import Counter
rng = Random(253189)
cnt = Counter()


class Node:
    def __init__(self, depth, fresh):
        self.slots = []
        self.children = []
        self.units = []
        for _ in range(rng.randint(2,3)):
            kids = [Node(depth-1,fresh) for _ in range(rng.randrange(3))] if depth else []
            lead = {next(fresh) for _ in range(rng.randint(2,4))}
            chosen = set().union(lead, *(c.chosen for c in kids))
            self.slots.append((kids,lead,chosen))
        self.slots.sort(reverse=True,key=lambda s:len(s[2]))
        self.chosen = self.slots[0][2]
        self.price = len(self.chosen)

    def inspect(self, roots, removed, occ, retained):
        cnt["nodes"] += 1
        occ.append(self.price)
        retained.append((len(self.slots[0][1]),self.price))
        for i,(kids,lead,chosen) in enumerate(self.slots):
            if i:
                removed.append(chosen)
                roots.extend(k.chosen for k in kids)
            for k in kids:
                assert self.price > k.price
                k.inspect(roots,removed,occ,retained)


for _ in range(90):
    next_edge = count()
    root = Node(rng.randint(3,7),next_edge)
    total = next(next_edge)
    roots = [root.chosen]
    removed, occ, retained = [], [], []
    root.inspect(roots,removed,occ,retained)
    for family in (roots, removed):
        assert sum(map(len,family)) == len(set().union(*family)) <= total
    cnt["roots"] += len(roots)
    cnt["omitted"] += len(removed)

    tau = rng.uniform(.01,1)
    mass = sum(len(P)**(1+tau) for P in roots)
    assert sum(u*p**tau for u,p in retained) <= mass*(1+1e-10)
    assert tau*sum(p**tau for p in occ) <= mass*(1+1e-10)
    cnt["trees"] += 1

for key in sorted(cnt):
    print(key,cnt[key])
