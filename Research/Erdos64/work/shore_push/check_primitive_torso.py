"""Independent graph6 replay of the short parent distances and narrowness tests.

Delete both ends of every possible marked edge of each archived cubic graph.
Allow every nonoverlapping, connected four-port K and use depth-first search
directly for its forbidden cycles and path length bounds.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1] / "reviewer"


def unpack(line):
    n = line[0] - 63
    graph = [0] * n
    for bit, (v,u) in enumerate((v,u) for v in range(n) for u in range(v)):
        if (line[1 + bit//6] - 63) & (32 >> (bit % 6)):
            graph[u] |= 1 << v
            graph[v] |= 1 << u
    return graph


def sites(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def find_cycle(g, banned):
    n = len(g)
    def walk(start, v, depth, used):
        if depth in (4, 8, 16) and (g[v] >> start) & 1:
            return True
        if depth == 16:
            return False
        return any(walk(start, w, depth+1, used | (1<<w))
                   for w in sites(g[v] & ~used))
    return any(walk(start, start, 1, banned | ((2 << start) - 1))
               for start in range(n) if not (banned >> start) & 1)


def path_extremes(g, banned, start, target):
    low, high = len(g), 0
    def walk(v, length, used):
        nonlocal low, high
        if v == target:
            low, high = min(low,length), max(high,length)
            return
        for w in sites(g[v] & ~used):
            walk(w, length+1, used | (1<<w))
    walk(start, 0, banned | (1<<start))
    return low, high


def run(n):
    counts = Counter()
    for line in (BASE / f"cub{n:02}.g6").read_bytes().splitlines():
        g = unpack(line)
        counts["graphs"] += 1
        assert len(g) == n and all(row.bit_count()==3 for row in g)
        for s,t in combinations(range(n),2):
            if not (g[s]>>t)&1 or g[s]&g[t]:
                continue
            banned = (1<<s) | (1<<t)
            left, right = tuple(sites(g[s]&~banned)), tuple(sites(g[t]&~banned))
            counts["separate_stars"] += 1
            if find_cycle(g,banned):
                continue
            counts["no_internal_dyadic"] += 1
            cells = [path_extremes(g,banned,u,v) for u in left for v in right]
            d = [lo for lo,hi in cells]
            if any(not hi or hi>2*lo+2 for lo,hi in cells):
                continue
            counts["cell_bounds"] += 1
            b = [hi for lo,hi in cells]
            if max(b[0]+b[3],b[1]+b[2]) > 2*min(d[0]+d[3],d[1]+d[2])+4:
                continue
            counts["matching_bounds"] += 1
            if sum(d) + min(d[0]+d[3],d[1]+d[2]) <= 12:
                raise AssertionError((line,s,t,cells))
    print(n, dict(counts), flush=True)


if __name__ == "__main__":
    for size in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(6,13,2)):
        run(size)
