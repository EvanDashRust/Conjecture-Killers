"""Finite controls for the DFS and fold interface. No asymptotic tests."""
from collections import Counter
from random import Random
from itertools import combinations

rng = Random(640075)
C = Counter()


def grow(n, shared):
    # A forest of trees and triangles. Optionally add a wide branch.
    g = {i: set() for i in range(n)}
    for i in range(1, n):
        if rng.random() < .014:
            continue
        j = (0 if shared and rng.random() < .65 else rng.randrange(i))
        g[i].add(j)
        g[j].add(i)
    children = {u: [v for v in sorted(g[u]) if v > u] for u in g}
    for u in g:
        a = children[u]
        rng.shuffle(a)
        for i in range(1, len(a), 2):
            if rng.random() < .5:
                x, y = a[i-1], a[i]
                g[x].add(y)
                g[y].add(x)
    return g


def partition(g, D, v):
    seen, anc, order = set(), {}, []
    def dfs(x, stack):
        anc[x] = stack
        seen.add(x)
        order.append(x)
        for y in sorted(g[x] & D):
            if y not in seen:
                dfs(y, stack + [x])
    for x in sorted(D):
        if x not in seen:
            dfs(x, [])
    h = max((len(a)+1 for a in anc.values()), default=0)
    sub = {x: {x} for x in D}
    out, rem = [], set()
    for x in reversed(order):
        if len(sub[x]) >= v:
            out.append((sub[x], set(anc[x])))
            sub[x] = set()
        if not anc[x]:
            rem.update(sub[x])
            if len(rem) >= v:
                out.append((rem, set()))
                rem = set()
            continue
        p = anc[x][-1]
        sub[p].update(sub[x])
        if len(sub[p]) > v:
            out.append((sub[p] - {p}, set(anc[x])))
            sub[p] = {p}
    if rem:
        out.append((rem, set()))
    a = set()
    marked = set()
    assert len(out) <= len(D)//v+1
    for W, S in out:
        assert W and len(W) < 2*v and len(S) <= h
        assert not (W & a or S & (a | W))
        assert all((g[x] & D) <= (W | S) for x in W - marked)
        a.update(W)
        marked.update(S)
    assert a == D
    return out, h, marked


def hits(g, K, lim):
    # Enumerate short simple paths between different terminals.
    rows = {}
    def search(path):
        x = path[-1]
        j = len(path)
        if j > lim:
            return
        for y in sorted(g[x]):
            if y in path:
                continue
            if y in K:
                if y > path[0] and j >= 2 and (j & (j-1)) == 0:
                    rows.setdefault(j, []).append(set(path[1:]))
            else:
                search(path + [y])
    for x in sorted(K):
        search([x])
    layer = set()
    for s in rows.values():
        rng.shuffle(s)
        used = set()
        for P in s:
            if not (P & used):
                used.update(P)
        assert all(P & used for P in s)
        layer.update(used)
    return layer


def check_fold(g, S, K):
    # Enumerate cycles through the new exterior by counting paths off it.
    contacts = {x for x in S if g[x] & K}
    assert all(len(g[x] & K) == 1 for x in contacts)
    def visit(path):
        if len(path) >= 2 and path[-1] in contacts:
            L = len(path)+1
            assert (L & (L-1)) != 0
            C['external cycle traversals'] += 1
        for y in g[path[-1]] & S:
            if y not in path:
                visit(path+[y])
    for x in contacts:
        visit([x])


for test in range(700):
    n = rng.randint(16, 57)
    g = grow(n, test % 2)
    K0 = set(rng.sample(range(n), rng.randint(1, 4)))
    D = set(g) - K0
    v = rng.randint(2, 7)
    rows, l, marks = partition(g, D, v)
    freq = Counter(x for W, S in rows for x in S)
    C['groups'] += len(rows)
    C['shared ancestors'] += sum(q > 1 for q in freq.values())
    C['graphs'] += 1
    K = K0.copy()
    stages = []
    for i in range(l+1):
        T = hits(g, K, 4*v+l)
        assert not K & T
        stages.append((K.copy(), T))
        K.update(T)
        if not T:
            break
    marked = K0 | marks
    for W, S in rows:
        if W & K:
            marked.update(W)
    keep = set()
    for W, S in rows:
        if W & K:
            C['discarded private hits'] += 1
            continue
        j = next(j for j, (_, T) in enumerate(stages) if not S & T)
        assert j <= len(S)
        Q, hit = stages[j]
        F = W | (S - Q)
        assert not F & (Q | hit)
        check_fold(g, F, Q)
        C['accepted groups'] += 1
        C['changed depths'] += int(j > 0)
        for x in W-marked:
            assert g[x] <= (F | Q)
            assert (g[x]-W) <= marked
            assert len(g[x]) == len(g[x] & F) + int(bool(g[x] & Q))
            keep.add(x)
            C['verified stars'] += 1
    assert set(g) == keep | marked and not keep & marked

# Exhaust a worst case for fixed ancestor lists, with all but one layer hit.
for q in range(1, 11):
    for taken in combinations(range(q+1), q):
        j = next(j for j in range(q+1) if j not in taken)
        assert j <= q
        C['last available layers'] += 1
assert C['changed depths'] and C['shared ancestors']
for name in sorted(C):
    print(name, C[name])
