"""Independent finite search for exceptions to AvailablePortGcd.md.

All simple biconnected graphs through six vertices by edge masks, additional
random subdivisions/ears and arithmetic checks. No third-party packages.
"""
from itertools import combinations
from math import gcd
from random import Random


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    return adj


def biconnected(adj):
    n = len(adj)
    if min(map(len, adj)) < 2:
        return False
    for v in range(n):
        todo = [(v+1) % n]
        seen = {v, todo[0]}
        while todo:
            x = todo.pop()
            for y in adj[x] - seen:
                seen.add(y)
                todo.append(y)
        if len(seen) != n:
            return False
    return True


def lengths(adj, x, y):
    ans = set()
    seen = {x}

    def walk(v):
        if v == y:
            ans.add(len(seen)-1)
            return
        for w in adj[v] - seen:
            seen.add(w)
            walk(w)
            seen.remove(w)

    walk(x)
    return ans


def check_graph(adj, rng=None):
    n = len(adj)
    if not biconnected(adj):
        return 0
    if any(3 in (p := lengths(adj, x, y)) or 7 in p
           for x, ns in enumerate(adj) for y in ns if x < y):
        return 0
    permitted = set()
    for x, y in combinations(range(n), 2):
        prices = lengths(adj, x, y)
        d = gcd(*(p-min(prices) for p in prices))
        if d and not (d & (d-1)):
            permitted.add((x, y))
    tests = 0
    masks = range(1 << n) if rng is None else [
        *[rng.randrange(1 << n) for _ in range(32)], (1 << n)-1]
    for mask in masks:
        A = [i for i in range(n) if mask >> i & 1]
        if len(A) < 2:
            continue
        B = {i for i in range(n) if not mask >> i & 1 and len(adj[i]) == 2}
        if any(len(t & B) >= 2 for t in adj):
            continue
        assert any(pair in permitted for pair in combinations(A, 2)), (adj, A)
        tests += 1
    return tests


def exhaustive():
    gr = tests = 0
    for n in range(3, 7):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            if mask.bit_count() < n:
                continue
            adj = graph(n, [e for i, e in enumerate(edges) if mask >> i & 1])
            c = check_graph(adj)
            tests += c
            gr += c > 0
    return gr, tests


def random_ears(rng):
    gr = tests = 0
    for _ in range(2400):
        n = rng.choice([3, 5, 6, 7, 9, 10, 11, 12])
        edges = [(i, (i+1) % n) for i in range(n)]
        for _ in range(rng.randrange(1, 5)):
            u, v = rng.sample(range(n), 2)
            extra = rng.randint(1, 5)
            path = [u] + list(range(n, n+extra)) + [v]
            edges.extend(zip(path, path[1:]))
            n += extra
            if n >= 16:
                break
        c = check_graph(graph(n, edges), rng)
        tests += c
        gr += c > 0
    return gr, tests


def arithmetic():
    shortest = 0
    for h in range(5, 250, 2):
        for l in range(h, 300):
            eligible = {t for t in range(1, l) if gcd(h, l-2*t) == 1}
            assert any(t+2 in eligible for t in eligible), (h, l)
            shortest += 1
    mod_three = []
    for l in range(2, 300):
        must_be_marked = {t for t in range(1, l) if (l-2*t) % 3}
        if (len(must_be_marked) < l-1
                and not any(t+2 in must_be_marked for t in must_be_marked)):
            mod_three.append(l)
    assert mod_three == [2, 5]
    return shortest, mod_three


def projection(rng):
    tested = 0
    for d in (1, 2, 4, 8, 16, 32, 64):
        for _ in range(500):
            r = rng.randint(1, 50)
            B = rng.randint(1, 500)
            rho = rng.randint(1, 512)
            p = rng.randint(2*r, 2*r+100)
            M = 8*d*(rho+B+1)
            T = 16*d*M*p
            s = 128*d*M
            t = 1600*d*d*r*(s+1)*M
            assert 2*d*3*M*p + (2*d-1)*2*d*rho + 4*d*rho <= 8*d*M*p
            assert (s+1)*p-3*T >= 5*T
            assert (t-d+1)*5 > 4*t+4
            assert 2*d*(2*t+1)*p > 2*r*d*(2*s+3)*T
            a, b, c = [rng.randrange(d) for _ in range(3)]
            assert (2*d*a + d*c + (d-1)*b + b) % d == 0
            tested += 1
    return tested


if __name__ == "__main__":
    assert __debug__
    rng = Random(20261229)
    print("retained labeled graphs through six, available sets", exhaustive())
    print("random retained ear graphs, available sets", random_ears(rng))
    print("coprime positions, residual module-three lengths", arithmetic())
    print("projection constants and alternating residues", projection(rng))
