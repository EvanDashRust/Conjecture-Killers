"""Small controls for the two-cut argument in far_ear_isolation."""
from random import Random
from collections import Counter
from itertools import combinations

rng = Random(640334)
stats = Counter()


def neighbors(A, G):
    return set().union(*(G[v] for v in A)) - A


def reachable(A, G, avoid):
    C = set(A) - avoid
    stack = list(C)
    while stack:
        v = stack.pop()
        for w in G[v] - C - avoid:
            C.add(w)
            stack.append(w)
    return C


def check(n):
    G = {i: set() for i in range(n)}
    for i in range(1,n):
        j = rng.randrange(i)
        G[i].add(j)
        G[j].add(i)
    for i, j in combinations(G, 2):
        if rng.random() < .2:
            G[i].add(j)
            G[j].add(i)
    C = set(rng.sample(range(n), rng.randint(2,n-1)))
    # Compute core by actual terminal-to-terminal paths.
    core = set(C)

    def walk(v, path):
        if v in C and len(path)>1:
            core.update(path)
            return
        for w in G[v] - path:
            walk(w, path | {w})
    for v in C:
        walk(v,{v})
    H = {v: G[v] & core for v in core}
    inside = core - C
    sides = []
    for k in range(1,len(inside)+1):
        for tup in combinations(inside,k):
            A = set(tup)
            adj = neighbors(A, H)
            assert len(adj) >= 2
            if len(adj)==2:
                sides.append(A)
    maximal = [A for A in sides if not any(A < B for B in sides)]
    for A, B in combinations(maximal, 2):
        assert not A & B and not neighbors(A,H) & B
    for v in inside:
        low = any(not reachable({v},H,set(pair)) & C
                  for pair in combinations(core-{v},2))
        assert low == any(v in A for A in maximal)

    for A in maximal:
        boundary = neighbors(A,H)
        for v in A:
            Q = reachable({v},H,boundary)
            assert Q <= A and neighbors(Q,H)==boundary
            W = reachable({v},G,boundary)
            assert neighbors(W,G)==boundary and W&core==Q
            stats["restored core sides"] += 1
    stats["connected examples"] += 1


for n in range(4,10):
    for _ in range(500):
        check(n)
for key in sorted(stats):
    print(key, stats[key])
