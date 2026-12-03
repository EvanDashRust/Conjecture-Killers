"""Test whether the peripheral circumference bound can be increased by one.

Fixed inputs are the existing cubNN.g6 lists. Every simple cycle through the
deleted root is enumerated, and every induced cycle in the retained graph
avoiding the two terminals is checked for a connected complement.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
from bead_transfers import graph6, neighbors, three_connected


def process(line, output, first):
    n, edges = graph6(line)
    g = [0]*n
    for a,b in edges:
        g[a] |= 1<<b
        g[b] |= 1<<a
    left = set(range(len(edges)))
    for a,b in combinations(range(n), 2):
        for c,d in combinations(neighbors(g[a]&g[b]), 2):
            square = {tuple(sorted(edge)) for edge in [(a,c),(c,b),(b,d),(d,a)]}
            left &= {i for i in left if edges[i] in square}
            if not left:
                return
    if not three_connected(g):
        return
    edge_id = {e:i for i,e in enumerate(edges)}
    rows = [[] for _ in edges]
    rim = [[] for _ in edges]
    octagons = set()
    full = (1<<n)-1

    def examine(path, sites, labels):
        k = len(path)
        for i in left.intersection(labels):
            rows[i].append(k-1)
        if k == 8:
            octagons.update(left.difference(labels))
        if any((g[v]&sites).bit_count() != 2 for v in path):
            return
        for i in left:
            a,b = edges[i]
            if sites & ((1<<a)|(1<<b)):
                continue
            found = front = 1<<a
            while front:
                spread = 0
                for u in neighbors(front):
                    adj = g[u]
                    if u == a: adj &= ~(1<<b)
                    if u == b: adj &= ~(1<<a)
                    spread |= adj
                front = spread & ~(sites|found)
                found |= front
            if (found|sites) == full:
                rim[i].append((k, tuple(path)))

    def extend(path, mask, labels):
        start, end = path[0], path[-1]
        if len(path)>=3 and path[1] < end and g[end]>>start & 1:
            examine(path, mask, labels|{edge_id[tuple(sorted((end,start)))]})
        for w in neighbors(g[end]&~mask&~((1<<(start+1))-1)):
            extend(path+[w],mask|(1<<w),labels|{edge_id[tuple(sorted((end,w)))]})

    for v in range(n):
        extend([v],1<<v,set())
    for i in sorted(left):
        menu = sorted(set(rows[i]))
        h, cycle = max(rim[i])
        gap = menu[-1]-menu[0]-(h-2)
        assert gap >= 0
        flag = i not in octagons
        output[flag,gap] += 1
        key = (flag,gap)
        if key not in first:
            first[key] = (line,edges[i],menu,cycle)


if __name__ == '__main__':
    folder = Path(__file__).resolve().parents[1]/'reviewer'
    first = {}
    for n in map(int, sys.argv[1:]):
        totals = Counter()
        for line in (folder/f'cub{n:02}.g6').read_text().splitlines():
            process(line,totals,first)
        print(n, sorted(totals.items()), flush=True)
    for flag in (False,True):
        gaps = [q for f,q in first if flag==f]
        if gaps:
            print('no octagon',flag,'minimum excess',min(gaps),first[flag,min(gaps)])
