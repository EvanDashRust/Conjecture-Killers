"""Ordinary two-move prefix, as in two_moves_ordinary.md."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

from small_matching import add, lengths, pairs
from check_tight_chart import moves


def ear_lengths(graph, i, j, a, b, k):
    # 0,1 are the inputs and 2,3 are the exits x,w. A compulsory
    # jump represents the ear and costs zero in each call to lengths.
    jump = (i, j)
    cap = a + 2*b + 4-k
    low = 2 if j in graph[i] or jump in ((0, 1), (2, 3)) else 1
    high = cap
    forbidden = {q-d for d in lengths(graph, i, j, limit=7) for q in (4, 8)}
    # The fixed exterior supplies input-to-input paths of lengths 3 and 4.
    forbidden.update(q-d for d in lengths(graph, 0, 1, limit=4, jump=jump)
                     for q in (4, 5))
    for start, end in pairs:
        for d in lengths(graph, start, end, jump=jump):
            high = min(high, cap-d)
            if high < low:
                return ()
        for d in lengths(graph, start, end, avoid=1 << (5-end), jump=jump):
            low = max(low, (a if end == 2 else b)-d)
            if end == 2:
                high = min(high, a+k-d)
            if high < low:
                return ()
    return tuple(h for h in range(low, high+1) if h not in forbidden)


def physical_auditor():
    # Reuse the physical insertion checker, replacing just the fixed
    # exterior. Every new cycle using it passes through corner u.
    import ctypes
    import subprocess
    import tempfile
    source = Path(__file__).with_name('tight_physical.cpp').read_text()
    old = """        int s=g.add();
        g.link(0,s);
        g.link(1,s);
        if(g.cycles(i,i,0) && g.cycles(s,s,0))"""
    new = """        int u=g.add(), v=g.add(), s=g.add();
        g.link(0,u); g.link(1,v);
        g.link(u,v); g.link(u,s); g.link(v,s);
        if(g.cycles(i,i,0) && g.cycles(u,u,0))"""
    assert source.count(old) == 1
    with tempfile.TemporaryDirectory() as scratch:
        lib = str(Path(scratch) / 'audit.so')
        subprocess.run(['g++', '-std=c++17', '-O3', '-shared', '-fPIC',
                        '-x', 'c++', '-', '-o', lib], check=True,
                       input=source.replace(old, new), text=True)
        method = ctypes.CDLL(lib).allowed
    method.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_int)] + [ctypes.c_int]*5
    method.restype = ctypes.c_uint64

    @lru_cache(maxsize=128)
    def matrix(g):
        n = len(g)
        return (ctypes.c_int*(n*n))(*(int(j in row) for row in g for j in range(n)))

    def audit(g, i, j, a, b, k):
        mask = method(len(g), matrix(g), i, j, a, b, k)
        return tuple(h for h in range(64) if (mask >> h) & 1)

    return audit


def run(a, b, k, extra, audit):
    seen = set()
    queries = extensions = largest = 0

    def visit(g):
        nonlocal queries, extensions, largest
        if g in seen:
            return
        seen.add(g)
        largest = max(largest, len(g))

        @lru_cache(None)
        def allowed(i, j):
            nonlocal queries
            queries += 1
            options = ear_lengths(g, i, j, a, b, k)
            if audit is not None:
                assert options == audit(g, i, j, a, b, k), (g, i, j, a, b, k)
            return options

        best = None
        for i, row in enumerate(g):
            if len(row) < (2 if i < 4 else 3):
                candidates = list(moves(g, i, allowed))
                if not candidates:
                    return
                if best is None or len(candidates) < len(best):
                    best = candidates
        if best is None:
            raise RuntimeError(('degree complete', a, b, k, extra, g))
        for move in best:
            extensions += 1
            visit(add(g, move))

    visit(add(((),)*4, ((2, 1), (a+extra[0],)),
              ((1, 3), (b+extra[1],)), ((3, 0), (b+extra[2],))))
    return len(seen), queries, extensions, largest


def rows(k):
    for b in range(1, (1, 2, 3, 9, 10)[k]+1):
        for a in range(1, b+5-k):
            if a + 2*b + 4-k < 11:
                continue
            for e in product(range(5-k), repeat=3):
                if e[0] <= k and sum(e) <= 4-k and 2*b + e[1] + e[2] not in (4, 5):
                    yield a, b, e


if __name__ == '__main__':
    assert __debug__
    audit = physical_auditor() if '--audit' in sys.argv else None
    print('spread starts states queries extensions order')
    for k in range(5):
        totals = [0]*5
        for a, b, extra in rows(k):
            n, q, r, largest = run(a, b, k, extra, audit)
            totals = [totals[0]+1, totals[1]+n, totals[2]+q, totals[3]+r,
                      max(totals[4], largest)]
        print(k, *totals, flush=True)
