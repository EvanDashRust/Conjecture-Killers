"""Exact certification for small three-edge splice templates and marked deletions.

First use orientation-independent inner intervals to prune type assignments.
Then try every actual ordering of sockets and compute outer path spectra exactly.
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from triangle_grammar import BARE, canon, closure, interval


CATALOG = closure({BARE: 1, canon([interval(2, 6)]*3): 7})
ORDERS = (1, 3, 7, 15)
# +1 accounts for the leaving edge of the base circuit.
ROBUST = ((1, 1), (2, 3), (4, 7), (6, 15))


def seqs(adj, start, end=None):
    def visit(p):
        v = p[-1]
        if end is not None and v == end:
            yield p
            return
        for w in adj[v]:
            if end is None:
                if w == start and len(p) >= 3 and p[1] < v:
                    yield p
                if w <= start:
                    continue
            if w not in p:
                yield from visit((*p, w))
    yield from visit((start,))


def hits(a,b):
    power = max(4, 1 << (a-1).bit_length())
    return power if power <= b else 0


@cache
def options(n):
    return tuple({p for k in CATALOG if CATALOG[k]==n for p in permutations(k)})


def test(base, kind, report=False):
    adj = [tuple(sorted(ns)) for ns in base]
    sites = [x for x,ns in enumerate(adj) if len(ns)==2]
    assert all(len(ns) in (2,3) for ns in adj)
    cycles = [c for v in range(len(adj)) for c in seqs(adj, v)]
    order=[]
    while len(order)<len(adj):
        allowed = set(range(len(adj)))-set(order)
        def priority(v):
            left = [len(set(c)-set(order)-{v}) for c in cycles if v in c]
            return tuple(left.count(j) for j in range(len(adj)))
        order.append(max(sorted(allowed), key=priority))
    finish=[[] for v in order]
    for c in cycles:
        finish[max(order.index(v) for v in c)].append(c)
    counts=Counter()
    profiles=Counter()
    reps={}
    types=[-1]*len(adj)
    def turn(v,a,b):
        # The third index at a deficient site is its exterior socket.
        slots=(*adj[v],-1) if len(adj[v])==2 else adj[v]
        return 3-slots.index(a)-slots.index(b)
    def annotate(p,ring):
        return [(v,turn(v,p[i-1] if ring or i>0 else -1,
                         p[(i+1)%len(p)] if ring or i+1<len(p) else -1)) for i,v in enumerate(p)]
    rings=[annotate(c,True) for c in cycles]
    routes={pair:[annotate(p,False) for p in seqs(adj,*pair)] for pair in combinations(sites,2)}
    def inspect():
        counts['coarse']+=1
        for labels in product(*(options(ORDERS[i]) for i in types)):
            def bounds(ann,shift):
                a = sum(labels[v][i][0] for v,i in ann)+len(ann)+shift
                b = sum(labels[v][i][-1] for v,i in ann)+len(ann)+shift
                return a,b
            if any(hits(*bounds(c,0)) for c in rings):
                continue
            outer=[]
            for paths in routes.values():
                menu=set()
                for p in paths:
                    a,b=bounds(p,-1)
                    menu.update(range(a,b+1))
                outer.append(menu)
            key=canon(outer)
            n=sum(ORDERS[i] for i in types)
            profiles[(n,key)]+=1
            reps.setdefault((n,key),(tuple(types),labels))
    def choose(k):
        if k==len(order):
            inspect()
            return
        for i in range(4):
            types[order[k]]=i
            for c in finish[k]:
                a=sum(ROBUST[types[v]][0] for v in c)
                b=sum(ROBUST[types[v]][1] for v in c)
                if hits(a,b):break
            else:choose(k+1)
    choose(0)
    if report:
        print(kind,'coarse',counts['coarse'],'exact',sum(profiles.values()),flush=True)
        for (n,key),count in sorted(profiles.items()):
            print(n,[(p[0],p[-1],len(p)) for p in key],count,flush=True)
    return profiles,reps


def puncture(adj,z):
    return [set(x-(x>z) for x in ns if x!=z) for y,ns in enumerate(adj) if y!=z]


def cut_edge(adj,u,v):
    g=[set(ns) for ns in adj]
    g[u].remove(v)
    g[v].remove(u)
    return g


def atoms():
    yield 'K4',[set(range(4))-{i} for i in range(4)]
    yield 'K33',[set(range(3,6)) if i<3 else set(range(3)) for i in range(6)]
    yield 'cube',[{i^1,i^2,i^4} for i in range(8)]
    yield 'Wagner',[{(i-1)%8,(i+1)%8,i^4} for i in range(8)]
    yield 'Petersen',[{(i-1)%5,(i+1)%5,i+5} if i<5 else
                      {5+(i-5-2)%5,5+(i-5+2)%5,i-5} for i in range(10)]


if __name__=='__main__':
    for name,g in atoms():
        roots=[0]
        edges=[(0,min(g[0]))]
        if name=='Wagner':edges.append((0,4))
        for v in roots:
            profiles,_=test(puncture(g,v),name+' vertex',True)
            for (n,k) in profiles: assert CATALOG.get(k)==n,(name,n,k)
        for u,v in edges:
            profiles,_=test(cut_edge(g,u,v),name+' edge '+str((u,v)),True)
            assert not profiles,(name,profiles)
