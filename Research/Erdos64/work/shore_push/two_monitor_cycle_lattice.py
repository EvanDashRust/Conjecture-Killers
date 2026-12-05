"""Measure two physical through-paths in a cubic graph capped at two trivalent sites."""
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import sys

from check_primitive_torso import BASE, sites, unpack
from three_cut_substitution import cycles


def proper_small_cuts(g):
    n = len(g)
    return [s for s in range(1, 1 << (n-1)) if 2 <= s.bit_count() <= n-2 and
            sum((g[v] & ~s).bit_count() for v in sites(s)) <= 3]


def three_connected(g):
    full = (1 << len(g))-1
    for u, v in combinations(range(len(g)), 2):
        remaining = full ^ (1 << u) ^ (1 << v)
        reached = remaining & -remaining
        todo = reached
        while todo:
            node = todo & -todo
            todo ^= node
            new = g[node.bit_length()-1] & remaining & ~reached
            reached |= new
            todo |= new
        if remaining != reached:
            return False
    return True


def inspect(g, s, t, rings):
    menus = [[set() for _ in range(3)] for _ in range(3)]
    for c in rings:
        if s not in c or t not in c:
            if s not in c and t not in c and len(c) & (len(c)-1) == 0:
                return None
            continue
        pair = []
        for u in (s,t):
            idx = c.index(u)
            used = {c[idx-1], c[(idx+1) % len(c)]}
            pair.append(next(i for i,v in enumerate(sites(g[u])) if v not in used))
        menus[pair[0]][pair[1]].add(len(c)-4)
    if any(not cell for row in menus for cell in row):
        return 'absent', menus
    a = [[min(cell) for cell in row] for row in menus]
    modulus = 0
    for i,row in enumerate(menus):
        for j,cell in enumerate(row):
            for length in cell:
                modulus = gcd(modulus, length-a[i][0]-a[0][j]+a[0][0])
    return modulus, menus


def run(bound):
    for n in range(6,bound+1,2):
        stats = Counter()
        first = {}
        for line in (BASE / f'cub{n:02}.g6').read_bytes().splitlines():
            g = unpack(line)
            if not three_connected(g):
                continue
            cuts = proper_small_cuts(g)
            rings = list(cycles(g,0))
            for s,t in combinations(range(n),2):
                if g[s] >> t & 1 or any(((mask>>s) ^ (mask>>t)) & 1 for mask in cuts):
                    continue
                res = inspect(g,s,t,rings)
                if res is not None:
                    d, menu = res
                    stats[d] += 1
                    if d not in (1,2):
                        first.setdefault(d,(line.decode(),s,t,[[sorted(c) for c in row] for row in menu]))
        print(n, dict(stats), first, flush=True)


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv)>1 else 12)
