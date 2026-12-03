"""Build a 3-connected finite min-degree-three witness against every
ordinary split at the only degree-four vertex for the C4/C8 cutoff.
The original has other dyadic cycles, which are also explicitly checked.
"""
from collections import deque
from itertools import combinations
from pathlib import Path
import json
import random
from rung_paths import findcycle


def add(g,a,b):g[a].add(b);g[b].add(a)
def rm(g,a,b):g[a].remove(b);g[b].remove(a)


def dist(g,s,exclude=frozenset()):
    d={s:0};q=deque([s])
    while q:
        v=q.popleft()
        for w in g[v]:
            if w not in d and w not in exclude:d[w]=d[v]+1;q.append(w)
    return d


def connected3(g):
    return all(len(dist(g,next(v for v in range(len(g)) if v not in (a,b)),{a,b}))==len(g)-2
               for a,b in combinations(range(len(g)),2))


def original():
    lines=(Path(__file__).parents[1]/'reviewer/cage0.dr').read_text().strip().rstrip('.').splitlines()
    return [set(map(int,line.rstrip(';').split(','))) for line in lines[1:]]


def theta():
    g=[set() for _ in range(12)];add(g,0,1)
    for chain in ((0,2,3,4,5,6,1),(0,7,8,9,10,11,1)):
        for a,b in zip(chain,chain[1:]):add(g,a,b)
    return g


def allocate(C,T):
    rng=random.Random(64004);rows=[dist(C,i) for i in range(len(C))]
    td=[dist(T,i) for i in range(len(T))];tokens=[0]+list(range(2,12))
    es=[(v,w) for v,row in enumerate(C) for w in row if v<w]
    cache={(e,f):min(rows[i][j] for i in e for j in f) for e in es for f in es}
    def solve(assigned,options):
        if not options:return assigned
        u=min(options,key=lambda i:len(options[i]));choices=options[u][:];rng.shuffle(choices)
        for e in choices:
            nxt={v:[f for f in ds if e!=f and cache[e,f]+td[u][v]>=5] for v,ds in options.items() if v!=u}
            if any(not l for l in nxt.values()):continue
            if ans:=solve(assigned|{u:e},nxt):return ans
        return None
    return solve({}, {v:es for v in tokens})


def materialize(core,T,alloc):
    g=[row.copy() for row in core]+[{w+len(core) for w in row} for row in T]
    for v,(a,b) in alloc.items():
        rm(g,a,b);x=len(g);g.append(set());add(g,a,x);add(g,b,x);add(g,x,len(core)+v)
    return g,len(core)


def masks(g):return [sum(1<<w for w in row) for row in g]


def run():
    core=original();T=theta();alloc=allocate(core,T);assert alloc
    g,v=materialize(core,T,alloc)
    assert all(len(row)==3+(i==v) and i not in row and all(i in g[w] for w in row) for i,row in enumerate(g))
    assert connected3(g)
    assert all(findcycle(masks(g),d) is None for d in (4,8))
    other=findcycle(masks(g),16)
    assert other
    neighbors=sorted(g[v]);splits=[]
    for w in neighbors[1:]:
        h=[row.copy() for row in g];j=len(h);h.append(set())
        kept={neighbors[0],w}
        for y in neighbors:
            if y not in kept:rm(h,v,y);add(h,j,y)
        add(h,v,j)
        cycle=findcycle(masks(h),8);assert cycle
        splits.append(dict(kept=sorted(kept),moved=sorted(set(neighbors)-kept),cycle=cycle))
    out=dict(order=len(g),degree_four=v,adj=[sorted(r) for r in g],allocation=alloc,
             checked_short_exclusions=[4,8],base_cycle16=other,splits=splits)
    Path(__file__).with_name('degree_four_81.json').write_text(json.dumps(out,indent=2))
    print('verified',len(g),'vertices, 3-connected, all 3 splits create C8; input C16',other)


if __name__=='__main__':run()
