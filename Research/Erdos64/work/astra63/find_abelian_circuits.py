"""Generate a finite contradiction tree for each abelian-voltage motif.

Run with Python 3.10+ and assertions. The final checker does not import this
search code or use its quotient arithmetic. No dependency on a graph package.
"""

import json
from collections import defaultdict
from functools import lru_cache
from pathlib import Path


def prism(d, twist=0):
    return (
        [(i, d + i) for i in range(d)]
        + [(s * d + i, s * d + i + 1) for s in range(2) for i in range(d - 1)]
        + [(s * d + d - 1, (s ^ twist) * d) for s in range(2)]
    )


frames = {
    "K4": [(i, j) for i in range(4) for j in range(i + 1, 4)],
    "theta": [(0, 1)] * 3,
    "double_pair": [(0, 1)] * 2 + [(1, 2)] * 2,
    "parallel": prism(2),
    "prism3": prism(3),
    "mob3": prism(3, 1),
    "cube": prism(4),
    "mob4": prism(4, 1),
    "line2": [(i, i + j) for j in (1, 2) for i in range(7 - j)],
    "line4": [(i, i + j) for j in (1, 4) for i in range(8 - j)],
    "ladder5": prism(5)[:-2],
}


def row_basis(cols, n):
    """Integer row elimination. Extra coordinates carry certificates."""
    B = list(cols)
    out = []
    for j in range(n):
        while any(X[j] for X in B):
            P = min((X for X in B if X[j]), key=lambda X: abs(X[j]))
            if P[j] < 0:
                P = tuple(-x for x in P)
            B = [tuple(a - (X[j] // P[j]) * b for a, b in zip(X, P)) for X in B]
            if not any(X[j] for X in B):
                out.append(P)
    return tuple(out)


def reducer(B):
    data = [(j, X[j], X) for X in B for j in [next(i for i, a in enumerate(X) if a)]]

    @lru_cache(None)
    def proj(v):
        for j, m, X in data:
            if a := v[j] // m:
                v = tuple(x - a * y for x, y in zip(v, X))
        return v

    return proj


def find_walk(edges, basis):
    n = len(edges)
    A = [[] for _ in range(1 + max(max(e) for e in edges))]
    for i, (u, v) in enumerate(edges, 1):
        A[u].append((i, v))
        A[v].append((-i, u))
    proj = reducer(basis)

    @lru_cache(None)
    def step(V, e):
        w = list(V)
        w[abs(e) - 1] += 1 if e > 0 else -1
        return proj(tuple(w))

    for length in (1, 2, 4, 8, 16):
        for root in range(len(A)):
            first = (root, (0,) * n)
            todo = [((first,), ())]
            pairs = defaultdict(list)
            while todo:
                P, word = todo.pop()
                if len(word) < length:
                    u, V = P[-1]
                    for e, v in A[u]:
                        if v < root or word and word[-1] == -e:
                            continue
                        x = v, step(V, e)
                        if x not in P:
                            todo.append((P + (x,), word + (e,)))
                else:
                    d = P[-1]
                    for R, other in pairs[d]:
                        if word[0] == other[0]:
                            continue
                        if all(x not in P for x in R[1:-1]):
                            return word + tuple(-x for x in other[::-1])
                    pairs[d].append((P, word))
    raise RuntimeError("No short contradiction at this node", basis)


def trace(edges, word):
    V = [0] * len(edges)
    C = set()
    prev = defaultdict(list)
    for e in word:
        src = edges[abs(e) - 1][int(e < 0)]
        for X in prev[src]:
            z = tuple(a - b for a, b in zip(V, X))
            C.add(max(z, tuple(-u for u in z)))
        prev[src].append(tuple(V))
        V[abs(e) - 1] += 1 if e > 0 else -1
    return tuple(V), sorted(C)


def proof(edges):
    n = len(edges)

    def grow(anc):
        a = len(anc)
        B = row_basis(
            [x + tuple(-int(i == j) for j in range(a)) for i, x in enumerate(anc)], n
        )
        word = find_walk(edges, [r[:n] for r in B])
        V, C = trace(edges, word)
        res = reducer(B)(V + (0,) * a)
        assert not any(res[:n])
        return [word, res[n:], [grow(anc + (x,)) for x in C]]

    return grow(())


if __name__ == "__main__":
    data = {}
    for name, E in frames.items():
        print(name, flush=True)
        data[name] = [E, proof(E)]
    Path(__file__).with_name("abelian_circuit_witnesses.json").write_text(
        json.dumps(data, separators=(",", ":")) + "\n", encoding="ascii"
    )
