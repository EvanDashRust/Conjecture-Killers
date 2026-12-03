"""Physical obstruction to longest-spine ear shortcuts; no external packages."""

from collections import Counter
import argparse
import json
from pathlib import Path


def is_dyadic(n):
    return n >= 4 and n & (n - 1) == 0


def shore(scale):
    adj = [set() for _ in range(4)]
    s, t, x, y = range(4)
    for a, b, length in [(s, x, 3), (s, y, 1), (x, t, 1), (y, t, 8), (x, y, 5)]:
        for _ in range(length * scale - 1):
            v = len(adj)
            adj.append({a})
            adj[a].add(v)
            a = v
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    return adj


def paths(adj, a, b):
    todo = [(a, (a,), {a})]
    while todo:
        v, path, seen = todo.pop()
        if v == b:
            yield path
            continue
        for w in sorted(adj[v] - seen):
            todo.append((w, path + (w,), seen | {w}))


def physical_cycles(adj):
    found = []
    for a in range(len(adj)):
        for first in adj[a]:
            if first <= a:
                continue
            todo = [(first, (a, first), {a, first})]
            while todo:
                v, p, seen = todo.pop()
                if a in adj[v] and v > first:
                    found.append(p)
                for w in adj[v] - seen:
                    if w > a:
                        todo.append((w, p + (w,), seen | {w}))
    return found


def audit_small():
    adj = shore(1)
    n = len(adj)
    terminal_paths = list(paths(adj, 0, 1))
    b = max(len(p) - 1 for p in terminal_paths)
    spines = [p for p in terminal_paths if len(p) - 1 == b]
    assert len(spines) == 1
    pos = {v: i for i, v in enumerate(spines[0])}
    def monotone(p):
        seen = [pos[v] for v in p if v in pos]
        return seen == sorted(seen)
    m = sorted(len(p) - 1 for p in terminal_paths if monotone(p))
    assert m == [4, 9, 16]
    host = [set(row) for row in adj] + [{v + n for v in row} for row in adj]
    for a in (0, 1):
        host[a].add(a + n)
        host[a + n].add(a)
    degrees = Counter(map(len,host))
    cycles = physical_cycles(host)
    short = [p for p in cycles if is_dyadic(len(p))]
    assert len(short) == 1 and len(short[0]) == 16
    assert {len(p) for p in physical_cycles(adj)} == {9, 13, 14}
    assert not any(is_dyadic(a + b + 2) for a in m for b in m)
    # Block connectivity on the literal, unweighted example, including seam edges.
    for gone in range(len(host)):
        start = (gone + 1) % len(host)
        seen = {gone, start}
        stack = [start]
        while stack:
            for w in host[stack.pop()] - seen:
                seen.add(w)
                stack.append(w)
        assert len(seen) == len(host)
    return dict(order=len(host), degree_counts=dict(sorted(degrees.items())),
                edges=[[u,v] for u,row in enumerate(host) for v in sorted(row) if u<v],
                left_paths=sorted(terminal_paths), left_longest=spines[0],
                monotone_left_lengths=m, vertices_per_shore=n, seam=[[0,n],[1,n+1]],
                cycle_counts=dict(sorted(Counter(map(len,cycles)).items())),
                dyadic_cycles=short)


def digit_check(m):
    weights = [9 * m * 64**j for j in range(m)]
    # Keep all digit sequences, including multiplicity. This is only a bounded
    # numerical check of the general uniqueness proof in the accompanying note.
    choices = [(a, b) for a in (4,7,9,16) for b in (4,7,9,16)]
    totals = Counter({2*m: 1})
    for t in weights:
        nxt = Counter()
        for v, count in totals.items():
            for a,b in choices:
                nxt[v + (a + b)*t] += count
        totals = nxt
    dyadics = {v: n for v, n in totals.items() if is_dyadic(v)}
    assert dyadics == {2*m*64**m: 1}
    return dict(sectors=m, range=[min(totals),max(totals)],
                longest_terminal_path=m-1+16*sum(weights),
                winding_choices=sum(totals.values()), dyadics=dyadics)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check",type=Path)
    args = ap.parse_args()
    report = {"physical":audit_small(), "scaled":[digit_check(m) for m in [1,2,4]]}
    if args.check:
        assert json.loads(json.dumps(report)) == json.loads(args.check.read_text(encoding="utf-8"))
        print("Verified the 34-vertex edge list, all simple cycles, unique longest spines, "
              "and exact winding counts for 1, 2, 4 sectors per shore.")
    else:
        print(json.dumps(report, indent=2))
