"""Small controls for the contracted terminal argument.

No degree or dyadic hypothesis is imposed on these synthetic sockets.
They check the projection to nonbare traversals, transversal accounting
and the bypass disjointness, separately from the asymptotic argument.
"""
from collections import defaultdict
from itertools import combinations
from random import Random

rng = Random(5102026)


def paths(G, x, terminals, forbidden):
    """Enumerate simple paths ending at the next different terminal."""
    def rec(P, edges, seen):
        v = P[-1]
        for w, e in G[v]:
            if w in seen or w in forbidden:
                continue
            if w in terminals:
                yield P + [w], edges + [e]
            else:
                yield from rec(P + [w], edges + [e], seen | {w})
    yield from rec([x], [], {x})


def mask(P):
    return sum(1 << x for x in P)


def packed(family):
    states = {0: []}
    for p in family:
        for used, old in list(states.items()):
            new = used | p
            if not (used & p) and len(states.get(new, ())) <= len(old):
                states[new] = old + [p]
    return max(states.values(), key=len)


def transversal(family, N):
    for k in range(N + 1):
        # Prefer some interior hits so tests also cover cut branches.
        for hits in combinations(range(N - 1, -1, -1), k):
            if all(mask(hits) & p for p in family):
                return set(hits)
    raise AssertionError


def one():
    n = rng.randrange(3, 7)
    ns = rng.randrange(5)
    C = defaultdict(list)
    G = defaultdict(list)
    arms = []
    owner = {}
    active = set()
    ends = {}
    N = 0

    def add(a, b, marked):
        e = len(ends)
        ends[e] = {a, b}
        G[a].append((b, e))
        G[b].append((a, e))
        if marked:
            active.add(e)
        r, s = owner[a], owner[b]
        if r != s:
            C[r].append((s, e))
            C[s].append((r, e))

    for i in range(n):
        arm = list(range(N, N + rng.randrange(2, 5)))
        arms.append(arm)
        N += len(arm)
        for u in arm:
            owner[u] = i
        for a, b in zip(arm, arm[1:]):
            add(a, b, False)
    terminals = set(range(N))
    for i in range(ns):
        owner[N] = n + i
        N += 1
    possible = [(a, b) for a, b in combinations(range(N), 2)
                if not any(w == b for w, _ in G[a])]
    for a, b in rng.sample(possible, min(len(possible), rng.randrange(2, 18))):
        add(a, b, rng.random() < 0.38)

    family = {}
    for i in range(n):
        for P, E in paths(C, i, set(range(n)), set()):
            if active.intersection(E):
                family[mask(P)] = P, E
    M = packed(family)
    H = transversal(family, n + ns)
    assert len(H) <= 2 * len(M)
    used = set()
    # Reconstruct actual crossings. Extend at the first contracted terminal
    # to its first tip, and at the last one to its opposite tip.
    for k in M:
        P, E = family[k]
        W = []
        for e, f, g in zip(E, P, P[1:]):
            x, = [u for u in ends[e] if owner[u] == f]
            y, = [u for u in ends[e] if owner[u] == g]
            if not W:
                W.extend(arms[f][:arms[f].index(x) + 1])
            assert W[-1] == x
            W.append(y)
        last = arms[P[-1]]
        W += last[last.index(W[-1]) + 1:]
        assert len(W) == len(set(W)) and not used.intersection(W)
        used.update(W)
    omit = {u for u in owner if owner[u] in H}
    affected = defaultdict(set)
    for x in terminals - omit:
        for P, E in paths(G, x, terminals, omit):
            if active.intersection(E):
                assert owner[P[0]] == owner[P[-1]]
                affected[owner[x]].update(P)
    for i, j in combinations(affected, 2):
        assert affected[i].isdisjoint(affected[j])
    for i in affected:
        omit.update(arms[i])
    for x in terminals - omit:
        for P, E in paths(G, x, terminals, omit):
            assert not active.intersection(E)
    return len(M), len(H), len(affected), bool(len(affected) > 1)


rows = [one() for _ in range(5000)]
print("synthetic systems checked", len(rows))
print("packed paths, cut size, affected, multi-affected trials",
      *map(sum, zip(*rows)))
