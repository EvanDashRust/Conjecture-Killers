"""Cross-check marked.cpp against a literal path enumeration on small instances."""
from pathlib import Path
import re
import subprocess
import sys


def direct(d, rem):
    m = d - 1
    first = 1 + 3*m
    bound = first + rem
    g = [set() for _ in range(bound)]
    counts = dict(nodes=0, dead=0, at_cap=0, w_chosen=0)

    def add(i, j):
        g[i].add(j)
        g[j].add(i)

    def legal(i, j):
        if j in g[i] or i == j:
            return False
        q = [[i]]
        while q:
            path = q.pop()
            if path[-1] == j:
                if len(path) in (3, 4, 8):
                    return False
            elif len(path) < 8:
                q.extend(path+[k] for k in g[path[-1]] if k not in path)
        return True

    def visit(n, mark=None):
        counts['nodes'] += 1
        choices = []
        for i in range(1+m, n):
            k = 3 - (mark == i) - len(g[i])
            if k <= 0:
                continue
            spare = mark is None and i >= first and min(g[i]) > m
            old = [j for j in range(1, n) if legal(i, j)]
            if len(old) + bound - n + spare < k:
                counts['dead'] += 1
                return
            choices.append((len(old) + spare, i, spare, old))
        assert choices
        _, i, allow_w, endpoints = min(choices)
        counts['at_cap'] += n == bound
        if allow_w and len(g[i]) == 2:
            counts['w_chosen'] += 1
            visit(n, i)
        if n < bound:
            endpoints.append(n)
        for j in endpoints:
            add(i, j)
            visit(max(n, 1+j), mark)
            g[i].remove(j)
            g[j].remove(i)

    for u in range(1, m+1):
        add(0, u)
        add(u, m+2*u-1)
        add(u, m+2*u)
    visit(first)
    return counts


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    program = str(Path(sys.argv[1]).resolve())
    for d in range(3, 7):
        for r in range(5):
            expected = direct(d, r)
            for sym in ('0', '1'):
                out = subprocess.check_output([program, str(d), str(r), '0', sym], text=True)
                assert out.startswith('CLOSED ')
                row = dict(re.findall(r'(\w+)=(\d+)', out))
                if sym == '0':
                    assert {k:int(row[k]) for k in expected} == expected
        print('d', d, 'rem 0..4 both versions closed, unsymmetrized counts match')
