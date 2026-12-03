"""Exhaust the colored four bridges of two disjoint tight crossing hexagons."""
from collections import Counter
from itertools import combinations, permutations, product


BRANCH = {"222":(0,2,4),"123":(0,1,3)}
RING = [(i,i//6*6+(i+1)%6) for i in range(12)]


def joins(left,right):
    for pair in combinations(left,2):
        for ordered in permutations(right,2):
            yield [(x,6+y) for x,y in zip(pair,ordered)]


def cycles(edges):
    adj = [[] for _ in range(12)]
    for i,(v,w) in enumerate(edges):
        adj[v].append((w,i))
        adj[w].append((v,i))
    for first in range(12):
        def visit(path,mask):
            for w,i in adj[path[-1]]:
                if w==first and len(path)>2 and path[1]<path[-1]:
                    yield path,mask|1<<i
                if w>first and w not in path:
                    yield from visit((*path,w),mask|1<<i)
        yield from visit((first,),0)


def run():
    for l,r in (("222","222"),("222","123"),("123","123")):
        U,V = BRANCH[l],BRANCH[r]
        M,N = sorted(set(range(6))-set(U)),sorted(set(range(6))-set(V))
        counts = Counter()
        residual = []
        for unit,mate,phase in product(joins(U,V),joins(M,N),(0,1)):
            if any((x+y+phase)%2!=1 for x,y in unit):
                continue
            if any((x+y+phase)%2!=0 for x,y in mate):
                continue
            counts["colored"] += 1
            edges = RING+unit+mate
            all_cycles = list(cycles(edges))
            hits = [(len(p),(mask>>14).bit_count()) for p,mask in all_cycles
                    if len(p) in (4,8)]
            if any(len(p)==3 for p,_ in all_cycles):
                counts["triangle"] += 1
            if not hits:
                residual.append((unit,mate,phase))
            else:
                best = min(hits)
                counts[best] += 1
        print(l,r,dict(counts),"residual",residual)
        assert not residual


if __name__ == "__main__":
    run()
