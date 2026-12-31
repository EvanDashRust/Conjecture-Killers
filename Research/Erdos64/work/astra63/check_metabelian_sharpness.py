"""Explicit vertex check of a 1,560-vertex sharpness example. Python 3.10+."""

from collections import Counter
from itertools import product
from math import gcd

n, q, r = 65, 12, 43
assert pow(r, q, n) == 1 and gcd(r - 1, n) == 1


def neighbors(V):
    a, i, f = V
    return (
        (a, (i + 1) % q, f),
        (a, (i - 1) % q, f),
        ((a + (-1) ** f * pow(r, i, n)) % n, i, 1 - f),
    )


V = set(product(range(n), range(q), range(2)))
adj = {v: neighbors(v) for v in V}
for v, N in adj.items():
    assert v not in N and len(set(N)) == 3
    assert all(v in adj[w] for w in N)

origin = (0, 0, 0)
reach = {origin}
todo = [origin]
while todo:
    for w in adj[todo.pop()]:
        if w not in reach:
            reach.add(w)
            todo.append(w)
assert reach == V
print("Connected cubic, order", len(reach))

count = Counter()


def close(P):
    N = adj[P[-1]]
    if len(P) >= 3 and origin in N:
        count[len(P)] += 1
    if len(P) == 16:
        return
    for x in N:
        if x not in P:
            close(P + (x,))


if not __debug__:
    raise RuntimeError("Use assertions")
close((origin,))
assert all(count[d] == 0 for d in (4, 8, 16))
print(
    "Oriented simple cycles through identity through length 16", sorted(count.items())
)

seen = {}


def visit(P):
    if len(P) == 17:
        z = P[-1]
        for S in seen.get(z, ()):
            if set(P[1:-1]).isdisjoint(S[1:-1]):
                return P + S[-2::-1]
        seen.setdefault(z, []).append(P)
        return
    for w in adj[P[-1]]:
        if w not in P and (res := visit((*P, w))):
            return res


tour = visit((origin,))
assert len(set(tour)) == 32 and len(tour) == 33 and tour[0] == tour[-1]
assert all(x in adj[tour[i]] for i, x in enumerate(tour[1:]))
print("Physical C32", tour)
