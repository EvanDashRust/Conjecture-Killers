"""Finite controls for two_loss_supports. Pure Python 3, no files needed."""
from itertools import combinations
from math import log
from random import Random

rng = Random(732917)
checks = dict(hosts=0, tests=0, second_folds=0, collisions=0, restrictions=0,
              transfer=0, forest_trials=0, payment_cases=0)


def parts(s):
    s = tuple(sorted(s))
    for h in range(len(s) + 1):
        for z in combinations(s, h):
            yield set(z)


def induce(G, S):
    return {i: G[i] & S for i in S}


def ispow(l):
    return l >= 4 and l & (l - 1) == 0


def dyadic(G):
    for s in G:
        paths = [(s, {s})]
        while paths:
            v, V = paths.pop()
            if ispow(len(V)) and s in G[v]:
                return True
            for u in G[v] - V:
                if u > s:
                    paths.append((u, V | {u}))
    return False


def addedge(G, i, j):
    G[i].add(j)
    G[j].add(i)


def exposures(G, H, vertices, forbidden):
    return {v for v in vertices if v in forbidden or len(H[v]) < len(G[v])}


def folds(G, S, forbidden):
    elig = {v for v in S if G[v] - S}
    for a in parts(elig):
        H = induce(G, S)
        if a:
            H[-1] = set()
            for i in a:
                addedge(H, -1, i)
        if not dyadic(H):
            yield H, exposures(G, H, S, forbidden)


def has_power(H, U, K):
    paths = [(i, {i}) for i in K]
    while paths:
        x, used = paths.pop()
        for u in H[x] - used:
            if u in U:
                paths.append((u, used | {u}))
            elif u in K and (ispow(len(used)) or len(used) == 2):
                return True
    return False


def exercise(G):
    checks["hosts"] += 1
    V = set(G)
    forbidden = {v for v in V if len(G[v]) < 3 or not (v % 4)}
    for S in parts(V):
        if len(S) < 3:
            continue
        for H, E in folds(G, S, forbidden):
            checks["tests"] += 1
            for _ in range(3):
                U = {v for v in S if rng.randrange(2)}
                if not U or U == S:
                    continue
                N = set.union(*(H[v] & S for v in U)) - U
                L = U | N
                R = S - U
                HL, HR = induce(H, L | {-1} & set(H)), induce(H, R | {-1} & set(H))
                assert len(exposures(G, HL, L, forbidden)) + len(
                    exposures(G, HR, R, forbidden)) <= len(E) + 2 * len(N)
                checks["restrictions"] += 1
                if not U & E and len(N) == 2 and not N & E and all(-1 not in H[v] for v in U):
                    assert all(G[v] <= L and G[v] == H[v] for v in U)
                    assert N == set.union(*(G[v] for v in U)) - U
                    assert not L & forbidden
                    checks["transfer"] += 1

                # Merge all outside sites except up to two selected poles.
                poles = set(rng.sample(sorted(N), min(2, len(N))))
                K = set(H) - U - poles
                if not K:
                    continue
                H0 = induce(H, U | poles | K)
                for p in poles:  # Omit contacts of poles with the merger.
                    for k in K & H0[p]:
                        H0[p].remove(k)
                        H0[k].remove(p)
                duplicate = any(len(H0[v] & K) >= 2 for v in U)
                H1 = induce(H0, U | poles)
                H1[-1] = set()
                for v in U:
                    if H0[v] & K:
                        addedge(H1, v, -1)
                conflict = duplicate or dyadic(H1)
                assert has_power(H0, U | poles, K) == conflict
                checks["second_folds"] += 1
                if conflict:
                    checks["collisions"] += 1
                    continue
                EE = exposures(G, H1, U | poles, forbidden)
                assert EE <= (E & U) | poles
                assert all(G[v] - (U | poles) for v in H1[-1])


def graphs():
    for n in range(3, 6):
        V = range(n)
        pairs = list(combinations(V, 2))
        for bits in range(1 << len(pairs)):
            G = {i: set() for i in V}
            for e, (u, v) in enumerate(pairs):
                if bits >> e & 1:
                    addedge(G, u, v)
            if not dyadic(G):
                exercise(G)
    # The rooted apex, triangle, and three subdivided spokes.
    G = {i: set() for i in range(7)}
    for i in range(3):
        for j, k in ((i, (i + 1) % 3), (i, i + 3), (i + 3, 6)):
            addedge(G, j, k)
    assert not dyadic(G)
    exercise(G)
    for _ in range(12):
        G = {i: set() for i in range(7)}
        pairs = list(combinations(G, 2))
        rng.shuffle(pairs)
        for u, v in pairs:
            addedge(G, u, v)
            if dyadic(G):
                G[u].remove(v)
                G[v].remove(u)
        exercise(G)
    # Check the transfer of closed supports also on incidence-only inputs.
    # They can contain dyadics. No closure claim uses these inputs.
    for k in range(2, 12):
        V = set(range(k + 4))
        U = set(range(2, k + 2))
        G = {v: set() for v in V}
        for a, b in combinations(sorted(U | {0, 1}), 2):
            addedge(G, a, b)
        for v in (0, 1):
            addedge(G, v, k + 2 + v)
        H = induce(G, U | {0, 1})
        H[-1] = set()
        for v in (0, 1):
            addedge(H, v, -1)
        assert not exposures(G, H, U | {0, 1}, set())
        assert set.union(*(G[v] for v in U)) - U == {0, 1}
        assert set.union(*(H[v] for v in U)) - U == {0, 1}
        assert all(G[v] == H[v] for v in U)
        checks["transfer"] += 1


def prune_trials():
    # Arbitrary input for the bounded-height reduction. No exclusion
    # of short cycles is needed in this test alone.
    for _ in range(400):
        depth = rng.randrange(2, 7)
        n = rng.randrange(4, 210)
        G = {i: set() for i in range(n)}
        ancestors = [[0], [0, 1]]
        addedge(G, 0, 1)
        eligible = [1]
        for i in range(2, n):
            par = rng.choice(eligible)
            ancestors.append(ancestors[par] + [i])
            if len(ancestors[-1]) <= depth:
                eligible.append(i)
            for j in ancestors[i][:-1]:
                if j == par or rng.randrange(5):
                    addedge(G, i, j)
        if min(map(len, G.values())) < 2:
            continue
        # Check a truncated-demand version, including common ancestors.
        kept = {0}
        done = set()
        while kept - done:
            v = min(kept - done)
            done.add(v)
            for w in rng.sample(sorted(G[v]), min(3, len(G[v]))):
                kept.update(ancestors[w])
        for v in kept:
            assert ancestors[v][-1] == v and set(ancestors[v]) <= kept
            assert len(G[v] & kept) >= min(3, len(G[v]))
            assert sum(ancestors[w][-2] == v for w in kept if w) <= 3 * (depth + 1)
        assert len(kept) <= (3 * depth + 6) ** (depth + 2)
        checks["forest_trials"] += 1


def payment():
    # The scale comparison can be tested on log m without rounding m.
    for D in (1, 10, 10**3, 10**6):
        S = 10
        while S / (10 + log(S + 2)) < 20 * D:
            S *= 2
        C = 100 * (D + S + 12)
        for i in range(400):
            s = max(1, (i + 1) * S // 100)
            for q in range(3):
                gm = 1 / (10 + max(200, 1000 * log(s / 4)))
                gs = 1 / (10 + log(s + q))
                assert gs >= 4 * gm
                assert max(C, (s + q) * (1 + gs)) >= (s + D) * (1 + 2 * gm)
                checks["payment_cases"] += 1


if __name__ == "__main__":
    graphs()
    prune_trials()
    payment()
    assert all(checks.values())
    for k, v in checks.items():
        print(f"{k} {v}")
    print("Finite folding, inheritance, pruning and slack checks passed.")
