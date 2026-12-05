"""Physical rank-four checks with rails individually longer than the distance.

Private rail segments/rungs are represented by their positive integer length;
their simple paths expand to paths in the unit-edge subdivision.
"""
from collections import Counter
from itertools import permutations, product


def paths(adj, start, end, allowed):
    pending = [(start, 1 << start, 0)]
    while pending:
        v, vertices, length = pending.pop()
        if v == end:
            yield vertices, length
            continue
        for w, weight in adj[v]:
            if w in allowed and not vertices & (1 << w):
                pending.append((w, vertices | (1 << w), length + weight))


def check(top, bottom, rail_lengths):
    n = 4
    s, t = 0, 9
    base = [[] for _ in range(10)]
    def edge(adj,v,w,l):
        adj[v].append((w,l))
        adj[w].append((v,l))
    for k, (coord,total) in enumerate(zip((top,bottom),rail_lengths)):
        vertices = [s, *range(1+k*n,1+(k+1)*n), t]
        positions = [0,*coord,total]
        for v,w,a,b in zip(vertices,vertices[1:],positions,positions[1:]):
            edge(base,v,w,b-a)
    counts = Counter()
    example = None
    for perm in permutations(range(n)):
        if any(set(perm[:i]) == set(range(i)) for i in range(1,n)):
            continue
        for weights in product((1,2,3,4), repeat=n):
            adj = [list(row) for row in base]
            for i,(j,weight) in enumerate(zip(perm,weights)):
                edge(adj,1+i,1+n+j,weight)
            terminal_paths = list(paths(adj,s,t,set(range(10))))
            endpoints = (1 << s) | (1 << t)
            perimeter = min(a+b for i,(v,a) in enumerate(terminal_paths)
                            for w,b in terminal_paths[i+1:]
                            if v & w == endpoints)
            if perimeter != sum(rail_lengths):
                continue
            distance = min(length for _,length in terminal_paths)
            if distance >= min(rail_lengths):
                continue
            counts["nongeodesic_minimum_pairs"] += 1
            for start, own, other in [(1,top,bottom),(5,bottom,top)]:
                longest = max(length for _,length in paths(
                    adj,start,start+3,set(range(1,9))))
                bonus = longest-(own[-1]-own[0])
                assert bonus >= (other[-1]-other[0])+3
                assert bonus*7 >= 8*(other[-1]-other[0])
            if example is None:
                example = perm,weights,distance
    return dict(counts), example


if __name__ == "__main__":
    for case in [((1,2,3,4),(4,5,6,7),(9,9)),
                 ((2,3,5,6),(4,5,7,8),(8,10))]:
        print(case, check(*case), flush=True)
