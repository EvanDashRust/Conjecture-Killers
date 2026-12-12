"""Ordinary chart after one bare move. See one_move_chart.md."""
from collections import Counter
from functools import lru_cache
from itertools import product
import sys
from check_tight_chart import moves
from small_matching import add, lengths, pairs


# Input marks c,d have numbers 0,1. Exits x,w have numbers 2,3.
def permitted(g, i, j, f, p, jgap, md):
    jump = (i, j)
    m = f + 2*p - jgap
    lo = 2 if j in g[i] or jump in ((0,1), (2,3)) else 1
    hi = m
    bad = {l-d for d in lengths(g,i,j,limit=7) for l in (4,8)}
    bad.update(l-d for d in lengths(g,0,1,limit=6,jump=jump) for l in (2,5,6))
    for s, t in pairs:
        for d in lengths(g,s,t,jump=jump):
            hi = min(hi, m-d)
            if hi < lo:
                return ()
        for d in lengths(g,s,t,avoid=1 << (5-t),jump=jump):
            lo = max(lo, (f if t==2 else p) - (md if s==1 else 3-md) - d)
            if t == 2:
                hi = min(hi, f + jgap - 2 - d)
            if hi < lo:
                return ()
    return tuple(t for t in range(lo, hi+1) if t not in bad)


def search(f,p,jgap,md,extra,audit=False):
    counts = Counter()
    visited = set()
    def visit(g):
        if g in visited:
            return
        visited.add(g)
        counts['states'] += 1
        counts['order'] = max(counts['order'],len(g))

        @lru_cache(None)
        def ears(i,j):
            counts['pairs'] += 1
            options = permitted(g,i,j,f,p,jgap,md)
            if audit:
                assert options == separate(g,i,j,f,p,jgap,md)
            return options

        best = None
        for i, row in enumerate(g):
            if len(row) < 3 - (i < 4):
                options = list(moves(g,i,ears))
                if not options:
                    return
                if best is None or len(options)<len(best):
                    best = options
        if best is None:
            raise RuntimeError(('degree complete',f,p,jgap,md,g))
        for opt in best:
            counts['extensions'] += 1
            visit(add(g,opt))
    g = add(((),)*4, ((2,1),(f-md+extra[0],)), ((1,3),(p-md+extra[1],)), ((3,0),(p-3+md+extra[2],)))
    visit(g)
    return [counts[k] for k in ('states','pairs','extensions','order')]

if __name__=='__main__' and '--audit' in sys.argv:
    import ctypes
    import subprocess
    import tempfile
    from pathlib import Path
    scratch = tempfile.TemporaryDirectory()
    lib = str(Path(scratch.name) / 'test.so')
    subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC','one_move_physical.cpp',
                    '-o',lib],check=True)
    method = ctypes.CDLL(lib).allowed
    method.argtypes = [ctypes.c_int,ctypes.POINTER(ctypes.c_int)] + [ctypes.c_int]*6
    method.restype = ctypes.c_uint64

    @lru_cache(maxsize=128)
    def matrix(g):
        n = len(g)
        return (ctypes.c_int*(n*n))(*(int(j in row) for row in g for j in range(n)))

    def separate(g,i,j,f,p,jgap,md):
        mask = method(len(g),matrix(g),i,j,f,p,jgap,md)
        return tuple(l for l in range(64) if (mask>>l)&1)


def rows():
    for jgap,md in ((4,1),(4,2),(5,2)):
        k = jgap+md-2
        delta = 2*md-3
        excess = 3+md-jgap
        for p in range(5,2*k+4-delta+md):
            for f in range(2,p+7-md-jgap):
                if f+2*p+2-jgap < 14:
                    continue
                for e in product(range(excess+1),repeat=3):
                    if sum(e)<=excess and f-md+e[0]>0:
                        yield f,p,jgap,md,e


if __name__=='__main__':
    assert __debug__
    print('f p j md extra nodes queries extensions order')
    for f,p,j,md,e in rows():
        print(f,p,j,md,''.join(map(str,e)),*search(f,p,j,md,e,'--audit' in sys.argv),flush=True)
