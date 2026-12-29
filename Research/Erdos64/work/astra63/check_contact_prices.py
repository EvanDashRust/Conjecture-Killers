"""Check the contact-passage calculation on small undirected graph models."""
from random import Random
from collections import defaultdict


def passages(adj, inside, tips):
    # Paths with distinct ends and a nonempty open part in inside.
    def generate(path):
        for j in sorted(adj[path[-1]]-set(path)):
            if j in inside:
                yield from generate(path+(j,))
            elif len(path) >= 2 and j in tips:
                yield path+(j,)
    for i in sorted(tips):
        yield from generate((i,))


def cc(adj, left):
    pool = set(left)
    while pool:
        comp = {min(pool)}
        while True:
            nxt = {y for x in comp for y in adj[x] if y in pool}
            if nxt <= comp:
                break
            comp.update(nxt)
        yield comp
        pool -= comp


def test():
    rng = Random(44801)
    trials = body = prefixes = other = 0
    for rep in range(3200):
        n = rng.randint(1, 8)
        adj = defaultdict(set)
        def join(v, w):
            adj[v].add(w)
            adj[w].add(v)
        U = set(range(n))
        for j in range(1, n):
            join(j, rng.randrange(j))
        for _ in range(2):
            i, j = rng.randrange(n), rng.randrange(n)
            if i != j:
                join(i, j)
        B = set(range(n, n+rng.randint(2, 7)))
        for v in sorted(B):
            for _ in range(rng.randint(1, 2)):
                join(v, rng.randrange(n))
        paths = list(passages(adj, U, B))
        prices = defaultdict(set)
        for path in paths:
            prices[path[0], path[-1]].add(len(path)-1)
        x, y = n, n+1
        T = max((path for path in paths if path[0] == x and path[-1] == y), key=len)
        mid = set(T[1:-1])
        m = len(T)-1
        # The two original end-groups are distinguished by parity.
        longest = 1
        for D in cc(adj, U-mid):
            N = {y for a in D for y in adj[a]}-D
            I, J = N & mid, N & B
            assert I and I | J == N
            assert len(I) <= len(prices[x, y])+1
            for p in passages(adj, D, N):
                a, b = p[0], p[-1]
                if a in I and b in I:
                    assert len(p)-1 <= abs(T.index(a)-T.index(b))
                elif a in I and b in J:
                    s = y if b == x else x if b == y or (b-x)%2 == 0 else y
                    dist = abs(T.index(s)-T.index(a))
                    assert dist + len(p)-1 in prices[s, b]
                    prefixes += 1
                    longest = max(longest, len(p)-1)
            body += 1
        for path in paths:
            hits = [j for j, a in enumerate(path) if a in mid]
            if hits:
                assert hits[0] <= longest and len(path)-1-hits[-1] <= longest
                for i, j in zip(hits, hits[1:]):
                    assert j-i <= abs(T.index(path[i])-T.index(path[j]))
            else:
                assert len(path)-1 <= 2*longest
            other += 1
        trials += 1
    return trials, body, prefixes, other


if __name__ == "__main__":
    print("interiors, residual components, lifts, arbitrary passages", *test())
