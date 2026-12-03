from collections import defaultdict
from itertools import combinations
from pathlib import Path
from fold import find_cycles
HERE=Path(__file__).parent
def encode(graph):
    return sum(1<<(v*(v-1)//2+u) for u,row in enumerate(graph)for v in row if u<v)
def subset(xs):return (tuple(xs[i] for i in range(len(xs))if mask>>i&1)for mask in range(1<<len(xs)))
def data():
    init=(0,());levels=[{init:([],())}];hints={}
    for sizes in range(11):
        nxt={}
        for (mask,_),(g,act) in levels[-1].items():
            x=len(g)
            for chosen in subset(act):
                new=[row.copy()for row in g]+[set(chosen)]
                for v in chosen:new[v].add(x)
                available=act+(x,)
                must=set(v for v in available if len(new[v])<3)
                if len(must)>3:continue
                edges=encode(new)
                found=next((c for d in (4,8) for c in find_cycles(new,d,1)),None)
                if found:
                    hints[edges]=found
                    continue
                for kept in subset(available):
                    if len(kept)>3 or not must.issubset(kept):continue
                    state=(edges,tuple((i,len(new[i])) for i in kept))
                    nxt[state]=new,kept
        levels.append(nxt)
    return levels,hints
if __name__=='__main__':
    levels,hints=data()
    print([len(x)for x in levels],len(hints),len(set(hints.values())))
