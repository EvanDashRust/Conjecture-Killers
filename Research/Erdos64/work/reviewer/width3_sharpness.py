"""Replay the existing width-3 Klee graph, including its exact cycle counts."""
import json
from itertools import combinations
from pathlib import Path


root=Path(__file__).resolve().parents[1]/"constructions"
graph=[set(row) for row in json.loads((root/"tw3_avoid8.json").read_text())]
order=json.loads((root/"tw3_avoid8_order.json").read_text())
assert len(graph)==38 and set(order)==set(range(38)) and len(order)==38
assert all(len(row)==3 and i not in row and all(i in graph[j] for j in row) for i,row in enumerate(graph))

for q in range(3):
    for cut in combinations(range(38),q):
        live=set(range(38))-set(cut)
        seen={min(live)}
        fringe=seen.copy()
        while fringe:
            v=fringe.pop()
            more=(live&graph[v])-seen
            seen.update(more)
            fringe.update(more)
        assert seen==live

filled=[row.copy() for row in graph]
live=set(order)
for v in order:
    live.remove(v)
    neighbors=live&filled[v]
    assert len(neighbors)<=3
    for a,b in combinations(neighbors,2):
        filled[a].add(b)
        filled[b].add(a)

def cycles(p, length):
    v=p[-1]
    if len(p)==length:
        if p[0] in graph[v] and p[1]<v:
            yield p
        return
    for w in graph[v]-set(p):
        if w>p[0]:
            yield from cycles((*p,w),length)

for length,expected in [(4,0),(8,0),(16,249)]:
    count=sum(1 for i in range(38) for p in cycles((i,),length))
    assert count==expected

core=dict(enumerate(row.copy() for row in graph))
while len(core)>4:
    i,j,k=next((i,j,k) for i in sorted(core) for j in sorted(core[i]) if j>i
               for k in core[i]&core[j] if k>j)
    bag={i,j,k}
    ends=set.union(*(core[v] for v in bag))-bag
    assert len(ends)==3
    for w in ends:
        core[w]=core[w]-bag|{i}
    core[i]=ends
    del core[j],core[k]
assert all(row==core.keys()-{v} for v,row in core.items())
print("Certified 38-site 3-connected cubic Klee graph, width 3, C4/C8/C16 counts 0/0/249.")
