"""Replay low-price tree cases. Pass the compiled program as the first argument
to regenerate the side tables, or run without arguments for the recorded trees.
Python 3.10+, assertions on, standard library only.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import re
import subprocess
import sys

ROWS = ('100', '101', '110', '200', '201', '210', '211', '220')
HERE = Path(__file__).resolve().parent


def decode(expr, dual, rank):
    """The implicit upper leaf is D. Add the owner after parsing all children."""
    word = 'D[' + expr + ']'
    pos = 0
    edges = []
    lab = []
    lost = []

    def visit():
        nonlocal pos
        v = len(lab)
        assert word[pos] in 'XAVDZ'
        lab.append(word[pos])
        pos += 1
        start = pos
        while pos < len(word) and word[pos] == '~':
            pos += 1
        lost.append(pos-start)
        while pos < len(word) and word[pos] == '[':
            pos += 1
            child = visit()
            edges.append((v, child))
            assert word[pos] == ']'
            pos += 1
        return v

    visit()
    assert pos == len(word) and len(edges) == len(lab)-1
    assert lab.count('D') == dual and 'Z' in lab and sum(lost) == 2*rank
    owner = len(lab)
    adj = [set() for _ in range(owner+1)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    for j, t in enumerate(lab):
        n = len(adj[j])+lost[j]
        if t == 'Z':
            assert n == 3
        elif t == 'D':
            assert n == 1
        else:
            assert n in (1, 2)
        if t in 'DV':
            adj[j].add(owner)
            adj[owner].add(j)
    lab.append('O')
    return lab, adj


def available(lab, adj, target):
    """One concrete route packing per endpoint support. Stop after target pairs."""
    routes = []

    def walk(path):
        if len(path) == 7:
            if path[-1] > path[0] and lab[path[-1]] in 'AD':
                routes.append((sum(1 << i for i in path), path))
            return
        for j in sorted(adj[path[-1]]):
            if j not in path:
                walk(path+(j,))
    for i, c in enumerate(lab):
        if c in 'AD':
            walk((i,))
    states = {(): ()}

    def extend(start, chosen, mask, ends):
        for i in range(start, len(routes)):
            region, path = routes[i]
            if region & mask:
                continue
            pack = chosen+(path,)
            support = tuple(sorted(ends+(path[0], path[-1])))
            states.setdefault(support, pack)
            if len(pack) == target:
                return pack
            found = extend(i+1, pack, mask | region, support)
            if found:
                return found
        return None
    return extend(0, (), 0, ()), states


def low_moments(support, j):
    for degree in range(j):
        yield from combinations(support, degree)


def dependence(states, j):
    """Recover a binary dependence explicitly, remembering the original rows."""
    basis = {}
    columns = {(): 0}
    for support in states:
        if not support:
            continue
        row = 0
        for key in low_moments(support, j):
            row |= 1 << columns.setdefault(key, len(columns))
        used = {support}
        while row > 1:
            pivot = row.bit_length()-1
            if pivot not in basis:
                basis[pivot] = (row, used)
                break
            v, history = basis[pivot]
            row ^= v
            used ^= history
        if row == 1:
            return {()} | used
    raise ValueError("No required dependence found")


def verify(lab, adj, target):
    direct, states = available(lab, adj, target)
    if direct:
        # Product of ordinary edge labels.
        use = {}
        for m in range(target+1):
            for pack in combinations(direct, m):
                support = tuple(sorted(x for p in pack for x in (p[0], p[-1])))
                use[support] = pack
    else:
        selected = dependence(states, target)
        use = {s: states[s] for s in selected}

    # Recheck the recovered solution without any linear algebra.
    counts = Counter()
    assert use[()] == ()
    for support, packing in use.items():
        assert support == tuple(sorted(v for p in packing for v in (p[0], p[-1])))
        seen = set()
        for p in packing:
            assert len(p) == len(set(p)) == 7 and not seen.intersection(p)
            assert lab[p[0]] in 'AD' and lab[p[-1]] in 'AD'
            assert all(b in adj[a] for a, b in zip(p, p[1:]))
            seen.update(p)
        counts.update(low_moments(support, target))
    assert all(k % 2 == 0 for k in counts.values())
    return bool(direct)


def check(case, lines):
    d, g, r = map(int, case)
    assert lines[0] == f'D G R {d} {g} {r} threshold {5*d-2-4*g-6*r}'
    trans = re.fullmatch(r'transitions (\d+) accepted (\d+)', lines[1])
    assert trans
    for j in range(d+1):
        assert re.fullmatch(rf'mode {j} keep \d+/\d+', lines[2+j])
    last = re.fullmatch(r'sides (\d+) examples (\d+)', lines[-1])
    assert last and int(last[2]) == len(lines) - 4 - d
    total = direct = 0
    worst = 0
    for line in lines[3+d:-1]:
        tag, expr = line.split()
        assert tag == "literal"
        lab, adj = decode(expr, d, r)
        worst = max(worst, len(lab)-1)
        direct += int(verify(lab, adj, g+1))
        total += 1
    print(case, 'tested', trans[1], 'inserted', trans[2], 'sides', last[1],
          'trees', total, 'disjoint', direct, 'other parity', total-direct,
          'largest tree', worst)


def main():
    records = (HERE / 'half_mixed_trees.txt').read_text(encoding='ascii').splitlines()
    offsets = [i for i, s in enumerate(records) if s.startswith('D G R ')] + [len(records)]
    assert len(offsets) == len(ROWS)+1 and offsets[0] == 0
    for case, i, j in zip(ROWS, offsets, offsets[1:]):
        lines = records[i:j]
        if len(sys.argv) == 2:
            exe = str(Path(sys.argv[1]).resolve(strict=True))
            generated = subprocess.check_output([exe, *case], text=True).splitlines()
            assert generated == lines, case
        check(case, lines)


if __name__ == "__main__":
    assert __debug__ and len(sys.argv) in (1, 2)
    main()
