"""Local obstruction at a saturated chart. See tight_chart.md."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import sys
from small_matching import add, lengths, pairs


# Input marks c,d have numbers 0,1. Exits x,w have numbers 2,3.
def permitted(g, i, j, a, b, k):
    jump = (i, j)
    m = a + 2*b + 4-k
    lo = 2 if j in g[i] or jump in ((0,1), (2,3)) else 1
    hi = m
    bad = {l-d for d in lengths(g,i,j,limit=7) for l in (4,8)}
    bad.update(l-d for d in lengths(g,0,1,limit=6,jump=jump) for l in (2,6))
    for s, t in pairs:
        for d in lengths(g,s,t,jump=jump):
            hi = min(hi, m-d)
            if hi < lo:
                return ()
        for d in lengths(g,s,t,avoid=1 << (5-t),jump=jump):
            lo = max(lo, (a if t==2 else b)-d)
            if t == 2:
                hi = min(hi, a + k - d)
            if hi < lo:
                return ()
    return tuple(t for t in range(lo, hi+1) if t not in bad)


def moves(g, i, ears):
    rest = sorted(set(range(len(g))) - {i})
    def get(u,v):
        return ears(*sorted((u,v)))
    for j in rest:
        ls = get(i,j)
        if 1 in ls:
            yield ((i,j), (1,))
        for h in ls:
            if h>=2 and max(ls)>=max(2*h,h+9,14):
                yield ((i,j), (h,))
    for j,k in combinations(rest, 2):
        ij = get(i,j)
        ik = get(i,k)
        if not ij or not ik:
            continue
        for l, m, n in product(ij,ik,get(j,k)):
            twice = l+m-n
            if twice%2 == 0 and 0 < twice < 2*min(l,m):
                x = twice//2
                yield ((i,j,k), (x,l-x,m-x))

def search(a,b,k,extra,audit=False):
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
            options = permitted(g,i,j,a,b,k)
            if audit:
                assert options == separate(g,i,j,a,b,k)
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
            raise RuntimeError(('degree complete',a,b,g))
        for opt in best:
            counts['extensions'] += 1
            visit(add(g,opt))
    g = add(((),)*4, ((2,1),(a+extra[0],)), ((1,3),(b+extra[1],)), ((3,0),(b+extra[2],)))
    visit(g)
    return [counts[k] for k in ('states','pairs','extensions','order')]

if __name__=='__main__' and '--audit' in sys.argv:
    import ctypes
    import subprocess
    import tempfile
    from pathlib import Path
    scratch = tempfile.TemporaryDirectory()
    lib = str(Path(scratch.name) / 'test.so')
    subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC','tight_physical.cpp',
                    '-o',lib],check=True)
    method = ctypes.CDLL(lib).allowed
    method.argtypes = [ctypes.c_int,ctypes.POINTER(ctypes.c_int)] + [ctypes.c_int]*5
    method.restype = ctypes.c_uint64

    @lru_cache(maxsize=128)
    def matrix(g):
        n = len(g)
        return (ctypes.c_int*(n*n))(*(int(j in row) for row in g for j in range(n)))

    def separate(g,i,j,a,b,k):
        mask = method(len(g),matrix(g),i,j,a,b,k)
        return tuple(l for l in range(64) if (mask>>l)&1)


def rows():
    for k in (4,3):
        for b in range(4,11):
            for a in range(1,b+5-k):
                if a+2*b+4-k>=13:
                    for e in product(range(5-k),repeat=3):
                        if sum(e) <= 4-k:
                            yield a,b,k,e


if __name__=='__main__':
    assert __debug__
    print('a b k extra nodes queries extensions order')
    for a,b,k,e in rows():
        print(a,b,k,''.join(map(str,e)),*search(a,b,k,e,'--audit' in sys.argv),flush=True)
