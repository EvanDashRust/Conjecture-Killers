"""Explicit two-track tests for the ordered wing bill."""
from random import Random
from collections import Counter

rng = Random(630121)
hits = Counter()


def run(n):
    L, R = 3*n, 2*n
    X = sorted(rng.sample(range(L), n))
    pool = rng.sample(sorted(set(range(L))-set(X)), max(1, n//4))
    Y = [rng.choice(pool) for _ in X]
    Z = sorted(rng.randrange(R) for _ in X)
    C = 10
    P = []
    vals = set()
    for x, y, z in zip(X, Y, Z):
        m = C*abs(x-y)
        allowed = [v for v in range(1, m+1) if (z, x+v) not in vals]
        if not allowed:
            return False
        p = rng.choice(allowed)
        P.append(p)
        vals.add((z, x+p))
    A = [rng.randrange(1, 80) for x in X]
    K = len({x+z+p for x, z, p in zip(X, Z, P)})
    U = max(x+z+p for x, z, p in zip(X, Z, P))
    reps = [max((j for j, z in enumerate(Z) if z == t),
                key=lambda j: P[j]) for t in sorted(set(Z))]
    hits["ties omitted"] += n-len(reps)
    hits["same second tip"] += n-len(set(Y))
    for sgn in (1, -1):
        active = [i for i in reps if sgn*X[i] < sgn*Y[i]][::sgn]
        sel = active.copy()
        rng.shuffle(sel)
        for i in sel.copy():
            if all(any(j != i and sgn*X[j] <= sgn*X[k] <= sgn*Y[j]
                       for j in sel) for k in active):
                sel.remove(i)
        live = {i: [] for i in sel}
        for k in active:
            if k not in live:
                i = next(j for j in sel if sgn*X[j] < sgn*X[k] < sgn*Y[j])
                live[i].append(k)
        colors = [[], []]
        for i in sorted(sel, key=lambda j: sgn*X[j]):
            group = next(g for g in colors if not g or sgn*Y[g[-1]] < sgn*X[i])
            group.append(i)
        assert sum(P[i] for i in sel) <= 2*C*L
        for group in colors:
            if not any(live[i] for i in group):
                continue
            for second in (False, True):
                # Sites 0..L on X and L+1..L+R+1 on Z.
                E = {(j, j+1): 1 for j in range(L+R+1)}
                del E[L, L+1]
                E[L, L+R+1] = 3  # guard
                bill = tests = 0

                def drop(a, b):
                    for t in range(min(a,b), max(a,b)):
                        assert E.pop((t, t+1)) == 1

                for i in group:
                    ids = live[i]
                    if not ids:
                        continue
                    if len(ids) % 2 == 0:
                        ids = ids[-1:] if second else ids[:-1]
                    elif second:
                        continue
                    assert len(ids) % 2 == 1
                    tests += 1
                    E[Y[i], L+1+Z[i]] = A[i]
                    old = Z[i]
                    for h, k in enumerate(ids):
                        E[X[k], L+1+Z[k]] = P[k]
                        bill += P[k]
                        if h % 2 == 0:
                            drop(L+1+old, L+1+Z[k])
                            old = X[k]
                        else:
                            drop(old, X[k])
                            old = Z[k]
                    drop(old, Y[i])

                graph = {}
                for (a,b), wt in E.items():
                    graph.setdefault(a, []).append((b,wt))
                    graph.setdefault(b, []).append((a,wt))
                at, prev, cost = 0, -1, 0
                seen = set()
                while at != L+1:
                    assert at not in seen
                    seen.add(at)
                    [(nxt, w)] = [(u, k) for u,k in graph[at] if u != prev]
                    prev, at = at, nxt
                    cost += w
                assert len(graph[at]) == 1 and len(seen) == len(E)
                assert bill <= cost
                U = max(U, cost)
                if tests:
                    hits["forward paths" if sgn == 1 else "reflected paths"] += 1
                    hits["multiple pivots"] += tests > 1
    assert sum(P[j] for j in reps) <= 4*C*L + 8*U
    assert n*n <= 10**5*(1+C)*(1+L+U)*K
    return True


hits["instances"] = sum(run(rng.randrange(8,51)) for _ in range(3500))
for k in sorted(hits):
    print(k, hits[k])
