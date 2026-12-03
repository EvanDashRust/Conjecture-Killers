"""Exact independent-set encoding of a cycle permutation graph with no dyadic on up to four spokes."""
from itertools import combinations, product
from pathlib import Path
import runpy
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'constructions' / 'rotation_deps'))
from pysat.solvers import Solver
rim = runpy.run_path(str(here / '2026-11-29_two_rims.py'))


def check(n):
    if rim['dyadic'](n):
        print(n, 'zero-spoke dyadic', flush=True)
        return
    def var(i, j): return 1 + (i % n)*n + j % n
    s = Solver(name='cadical195')
    for axis in range(n):
        for line in ([var(axis, k) for k in range(n)], [var(k, axis) for k in range(n)]):
            s.add_clause(line)
            for a, b in combinations(line, 2): s.add_clause([-a, -b])
    s.add_clause([var(0, 0)])
    # Independent reversal of the y-axis retains a normalized graph.
    for j in range(n // 2 + 1, n): s.add_clause([-var(1,j)])
    for i, k in combinations(range(n), 2):
        outside = (k-i, n-k+i)
        for j in range(n):
            for l in range(n):
                if j != l and any(rim['dyadic'](2+a+b) for a in outside for b in ((l-j)%n, (j-l)%n)):
                    s.add_clause([-var(i,j), -var(k,l)])
    iters=0; patterns=set()
    while s.solve():
        pi = [0]*n
        for v in s.get_model():
            if v>0: i,j=divmod(v-1,n); pi[i]=j
        if not iters: print(n, 'two-spoke-free', pi, flush=True)
        iters += 1
        found = False
        for length, pts, _ in rim['cycles4'](pi):
            if not rim['dyadic'](length): continue
            found = True
            # Ban the entire orbit under independent dihedral actions and rail swapping.
            near = sorted((i,pi[i]) for i in pts)
            for swap, rx, ry in product((0,1), (1,-1), (1,-1)):
                xy = [(rx*x,ry*y) for x,y in ([(j,i) for i,j in near] if swap else near)]
                for x0, y0 in xy:
                    pat=tuple(sorted(((x-x0)%n,(y-y0)%n) for x,y in xy))
                    if pat in patterns: continue
                    patterns.add(pat)
                    for a in range(n):
                        for b in range(n):
                            # π(0)=0 holds at every query, so omit incompatible translates.
                            if any(((x+a)%n==0) != ((y+b)%n==0) for x,y in pat): continue
                            s.add_clause([-var(x+a,y+b) for x,y in pat])
                    break
            break
        if not found:
            print(n, 'OBSTRUCTION', pi, flush=True)
            return
    print(n, 'UNSAT', iters, len(patterns), flush=True)
    s.delete()


if __name__ == '__main__':
    for n in map(int, sys.argv[1:]): check(n)
