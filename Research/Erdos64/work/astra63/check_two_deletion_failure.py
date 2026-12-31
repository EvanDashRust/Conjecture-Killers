"""Two-deletion check using the induced orders and the actual two rails."""
from collections import Counter
from itertools import combinations, permutations


def components(q):
    p = sorted(q)
    adj = {x: set() for x in q}
    for u, v in list(zip(p[1::2], p[2::2]+[p[0]]))+list(zip(q[::2], q[1::2])):
        adj[u].add(v)
        adj[v].add(u)
    groups = []
    while adj:
        todo = [next(iter(adj))]
        part = set()
        while todo:
            v = todo.pop()
            if v in adj:
                part.add(v)
                todo.extend(adj.pop(v))
        groups.append(sorted(part))
    return sorted(groups)


def direct(q):
    # DFS on both actual rails. Direct rungs join corresponding names.
    n = len(q)
    graph = {i: [] for i in range(2*n)}
    def edge(a, b, rung):
        graph[a].append((b, rung))
        graph[b].append((a, rung))
    for i in range(n-1):
        edge(i, i+1, None)
        edge(n+i, n+i+1, None)
    for j, x in enumerate(q):
        edge(x, n+j, x)
    gotten = set()
    def visit(x, seen, rungs):
        if x == n-1:
            gotten.add(tuple(sorted(rungs)))
            return
        for y, rung in graph[x]:
            if y not in seen:
                visit(y, seen | {y}, rungs if rung is None else rungs+[rung])
    visit(0, {0}, [])
    return gotten


q = (0, 5, 6, 7, 8, 9, 1, 4, 2, 3)
results = direct(q)
print('Q', q, 'components', components(q))
for k in range(0, 10, 2):
    row = Counter()
    for omit in combinations(range(10), k):
        s = tuple(x for x in q if x not in omit)
        c = len(components(s))
        assert (c == 1) == (tuple(sorted(s)) in results)
        row[c] += 1
    print('omissions', k, 'counts', sorted(row.items()))
    if k == 2:
        assert row == {2: 36, 3: 6, 4: 3}
    if k == 4:
        assert row[1] == 61
assert max(map(len, results)) == 6
assert (2, 3, 6, 7, 8, 9) in results
print('greatest number on an actual P-end path', max(map(len, results)))
tested = 0
for n in range(2, 10, 2):
    bad = 0
    for order in permutations(range(n)):
        c = len(components(order))
        if c <= 1:
            continue
        assert any(len(components(tuple(x for x in order if x not in t))) < c
                   for t in combinations(order, 2))
        bad += 1
    print(n, 'disconnected, all improve by deleting two', bad)
    tested += bad
assert tested == 22232
