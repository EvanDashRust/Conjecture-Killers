"""Optional bounded deterministic search for the words in nil_lift_tiles.json.

The random choices propose connecting paths. The independent verification
does not rely on those choices or import any of the routines below.
"""

import json
import time
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from random import Random


def frames():
    cases = {}

    def single(name, d, twist):
        if twist:
            V = range(2 * d)
            add = lambda a, b: (a + b) % (2 * d)
            g = [1, d]
        else:
            V = range(2 * d)
            add = lambda a, b: ((a % d + b % d) % d) + ((a // d + b // d) % 2) * d
            g = [1, d]
        cases[name] = (list(V), add, g, [False, True])

    for d in range(2, 7):
        single("p" + str(d), d, False)
        single("m" + str(d), d, True)
    cases["par"] = (list(range(4)), lambda a, b: a ^ b, [1, 1, 2], [True] * 3)
    cases["cube"] = (list(range(8)), lambda a, b: a ^ b, [1, 2, 4], [True] * 3)
    cases["k4"] = (list(range(4)), lambda a, b: a ^ b, [1, 2, 3], [True] * 3)
    cases["c4"] = quartic(4, 1, 2)
    return cases


def quartic(d, e, s):
    def add(a, b):
        i, j = a % d, a // d
        k, l = b % d, b // d
        return (i + k + s * ((j + l) // e)) % d + d * ((j + l) % e)

    return list(range(d * e)), add, [1, (d if e > 1 else s)], [False, False]


def data(case):
    V, add, g, I = case
    steps = tuple(j for k, inv in enumerate(I, 1) for j in ([k] if inv else [k, -k]))

    def rev(k):
        return k if I[abs(k) - 1] else -k

    e = {}
    edge = []
    for i in V:
        for j, t in enumerate(g, 1):
            v = add(i, t)
            if I[j - 1] and i > v:
                continue
            edge.append((i, v, j))
            e[i, j] = (v, len(edge))
            e[v, rev(j)] = (i, -len(edge))
    tree = list(V)
    Co = []
    adj = defaultdict(list)
    for k, (u, v, j) in enumerate(edge, 1):
        if tree[u] == tree[v]:
            Co.append(k)
        else:
            tree = [tree[v] if a == tree[u] else a for a in tree]
            adj[u].append((v, k))
            adj[v].append((u, -k))
    n = len(Co)
    (0,) * n

    def inc(k):
        return tuple((1 if k > 0 else -1) if abs(k) == a else 0 for a in Co)

    def path(u, v, prev=-1):
        if u == v:
            return []
        for a, j in adj[u]:
            if a == prev:
                continue
            L = path(a, v, u)
            if L != None:
                return [j] + L

    def tr(k, b):
        if k < 0:
            return -tr(-k, b)
        u, _v, j = edge[k - 1]
        return e[add(u, b), j][1]

    def action(b, k):
        u, v, _j = edge[k - 1]
        return tuple(sum(x) for x in zip(*(inc(tr(i, b)) for i in [k] + path(v, u))))

    all_actions = [[action(b, k) for k in Co] for b in V]
    return (
        V,
        n,
        steps,
        {(v, j): (w, inc(k)) for (v, j), (w, k) in e.items()},
        all_actions,
    )


def elim(rows, p, primes):
    B = {}

    def factors(a):
        a = abs(a)
        d = 2
        while d * d <= a:
            while a % d == 0:
                primes.add(d)
                a //= d
            d += 1
        if a > 1:
            primes.add(a)

    for row in rows:
        x = tuple(int(a % p) if p else Fraction(a) for a in row)
        for j, y in sorted(B.items()):
            if x[j]:
                x = tuple(
                    (a - x[j] * b) % p if p else a - x[j] * b for a, b in zip(x, y)
                )
        if not any(x):
            continue
        j = next(i for i, c in enumerate(x) if c)
        if p:
            y = tuple((a * pow(x[j], -1, p)) % p for a in x)
        else:
            factors(x[j].numerator)
            factors(x[j].denominator)
            y = tuple(a / x[j] for a in x)
        for i, z in list(B.items()):
            if z[j]:
                B[i] = tuple(
                    (a - z[j] * b) % p if p else a - z[j] * b for a, b in zip(z, y)
                )
        B[j] = y
    return tuple(z for _, z in sorted(B.items()))


def state_graph(G, H, p):
    _V, n, _steps, E, A = G
    zero = 0, (0,) * n

    def reduce(x):
        for y in H:
            i = next(j for j, a in enumerate(y) if a)
            if x[i]:
                x = tuple(
                    (a - x[i] * b) % p if p else a - x[i] * b for a, b in zip(x, y)
                )
        return x

    # integer scaled coordinates sufficient to identify quotient vertices
    from math import lcm

    scale = 1 if p else lcm(*(x.denominator for y in H for x in y))
    A = {
        (u, i): (v, tuple(int(scale * y) for y in reduce(x)))
        for (u, i), (v, x) in E.items()
    }

    @lru_cache(None)
    def step(x, i):
        u, c = x
        v, e = A[u, i]
        return v, tuple((a + b) % p if p else a + b for a, b in zip(c, e))

    return zero, step


def vertices(z, step, word):
    for letter in word:
        yield z
        z = step(z, letter)
    yield z


def cycles(G, H, p, howmany=10, horizon=16, first_only=True):
    _V, _n, steps, E, _A = G
    root, step = state_graph(G, H, p)
    for L in (1, 2, 4, 8, 16):
        if L > horizon:
            return
        got = set()
        states = defaultdict(list)
        todo = [((root,), ())]
        while todo:
            P, W = todo.pop()
            if len(W) < L:
                for j in steps:
                    z = step(P[-1], j)
                    if z in P:
                        continue
                    todo.append((P + (z,), W + (j,)))
            else:
                for S, T in states[P[-1]]:
                    if W[0] == T[0]:
                        continue
                    if not set(S[1:-1]).isdisjoint(P[1:-1]):
                        continue

                    word = W + tuple(i if (0, -i) not in E else -i for i in T[::-1])
                    if word not in got:
                        got.add(word)
                        yield word
                    if len(got) >= howmany:
                        break
                states[P[-1]].append((P, W))
                if len(got) >= howmany:
                    break
        if got and first_only:
            return


def extended(G, H, p):
    V, n, steps, _E, _A = G
    start, step = state_graph(G, H, p)
    C = defaultdict(list)
    rng = Random(6346)
    for z in cycles(G, H, p, 32, first_only=False):
        C[len(z)].append(z)
    orders = sorted(
        (l, a, b)
        for a in C
        for b in C
        if a >= b
        for l in range(1, 51)
        if (a + b + 2 * l).bit_count() == 1
    )
    for l, a, b in orders:
        if p and l + a + b - 1 > len(V) * p ** (n - len(H)):
            continue
        choices = [(w, set(list(vertices(start, step, w))[:-1])) for w in C[a]]
        for trial in range(1500 if l > 6 else 100):
            W, used = rng.choice(choices)
            v = start
            seen = used.copy()
            path = []
            while len(path) < l:
                good = [(i, x) for i in steps if (x := step(v, i)) not in seen]
                if not good:
                    break
                i, v = rng.choice(good)
                seen.add(v)
                path.append(i)
            if len(path) == l:
                for B in C[b]:
                    v1 = list(vertices(v, step, B))
                    assert v1[0] == v1[-1] and len(set(v1)) == b
                    if seen.isdisjoint(v1[1:-1]):
                        return W, tuple(path), B
    return None


def locate(G, H, p):
    _V, _n, steps, _E, _A = G
    start, step = state_graph(G, H, p)
    rng = Random(33)
    C = list(cycles(G, H, p, 7))
    if not C:
        return
    n0 = len(C[0])

    # try one cycle translated from an endpoint
    for A0 in C:
        v0 = set(list(vertices(start, step, A0))[:-1])
        for r in range(4):
            for w in steps:
                v = step(start, w)
                if v in v0:
                    continue
                seen = v0.copy()
                seen.add(v)
                path = [w]
                while len(path) < n0:
                    choices = [(i, x) for i in steps if (x := step(v, i)) not in seen]
                    if not choices:
                        break
                    i, v = rng.choice(choices)
                    seen.add(v)
                    path.append(i)
                if len(path) == n0:
                    for B in C:
                        v1 = list(vertices(v, step, B))
                        if v1[0] != v1[-1]:
                            raise RuntimeError("translation bad")
                        if len(set(v1)) == n0 and seen.isdisjoint(v1[1:-1]):
                            return A0, tuple(path), B
    return


def checks(G, ans):
    _V, n, _steps, E, _A = G

    def step(x, i):
        u, w = x
        v, t = E[u, i]
        return v, tuple(a + b for a, b in zip(w, t))

    root = 0, (0,) * n
    W, M, Y = ans
    L = list(vertices(root, step, W))
    R = list(vertices(root, step, M))
    T = list(vertices(R[-1], step, Y))
    assert L[0][0] == L[-1][0] and T[0][0] == T[-1][0]
    path = L[:-1] + R[1:-1] + T[:-1]
    cond = [L[-1][1], tuple(b - a for a, b in zip(T[0][1], T[-1][1]))]
    C = set()
    for (a, x), (b, y) in combinations(path, 2):
        if a == b:
            d = tuple(a - b for a, b in zip(x, y))
            C.add(max(d, tuple(-u for u in d)))
    return cond, sorted(C)


def proof(name, lim=500):
    cfg = frames()[name]
    G = data(cfg)
    _V, n, _S, _E, M = G
    primes = set()
    tree = {}
    issues = []
    now = time.monotonic()

    def nextG(B, p, x):
        return elim(
            [
                *B,
                *(tuple(sum(a * b for a, b in zip(x, C)) for C in zip(*A)) for A in M),
            ],
            p,
            primes,
        )

    def rec(p, H):
        if n - len(H) < 2:
            return
        if (p, H) in tree:
            return
        if len(tree) > lim or time.monotonic() - now > 120:
            raise TimeoutError
        ans = locate(G, H, p) or extended(G, H, p)
        tree[p, H] = ans
        if not ans:
            issues.append((p, H))
            print("issue", name, p, H, flush=True)
            return
        cond, C = checks(G, ans)
        assert all(nextG(H, p, x) == H for x in cond)
        for x in C:
            nxt = nextG(H, p, x)
            assert nxt != H, (p, H, nxt, x)
            rec(p, nxt)

    rec(0, ())
    for p in sorted(primes - {2}):
        rec(p, ())
    print(
        name,
        "nodes",
        len(tree),
        "issues",
        len(issues),
        "primes",
        sorted(primes),
        round(time.monotonic() - now, 2),
        flush=True,
    )
    return tree, issues


def export():
    out = {}
    for name in (
        "c4",
        "k4",
        "cube",
        "par",
        "p2",
        "p3",
        "p4",
        "p5",
        "p6",
        "m2",
        "m4",
        "m5",
        "m6",
    ):
        T, F = proof(name)
        assert not F and T
        candidates = list(dict.fromkeys(T.values()))
        print(name, "tiles", len(candidates), flush=True)
        out[name] = candidates
    with (
        Path(__file__).with_name("nil_lift_tiles.json").open("w", encoding="ascii") as f
    ):
        json.dump(out, f, separators=(",", ":"))
        print(file=f)


if __name__ == "__main__":
    export()
