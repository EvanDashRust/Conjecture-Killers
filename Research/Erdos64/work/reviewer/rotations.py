"""Look for longest paths whose endpoint rotations miss all dyadic cycles.

Start with a cycle plus a perfect matching, subdivide a cycle edge to make a
degree-two root, and examine the rotation component of a spanning path from
that root. All other vertices have degree three. Joining the roots of two
copies produces an ordinary cubic graph with a Hamilton path.
"""
from collections import deque
from itertools import combinations
from random import Random


def dyadic(n):
    return n >= 4 and n & (n - 1) == 0


def root_graph(n, matching):
    edges = [(i, i + 1) for i in range(n - 1)] + [(n, 0), (n, n - 1)] + list(matching)
    g = [set() for _ in range(n + 1)]
    for a, b in edges:
        g[a].add(b)
        g[b].add(a)
    return g


def endpoint_lengths(g, path):
    loc = {v: i for i, v in enumerate(path[:-1])}
    positions = sorted(loc[v] for v in g[path[-1]])
    return {j - i + 2 for i, j in combinations(positions, 2)}


def inspect(g, path, exhaust=False):
    queue = deque([path])
    seen = {path}
    lengthset = set()
    while queue:
        p = queue.popleft()
        lengthset.update(endpoint_lengths(g, p))
        if not exhaust and any(map(dyadic, lengthset)):
            break
        for v in g[p[-1]]:
            i = p.index(v)
            if i != len(p) - 2:
                q = p[:i + 1] + p[i + 1:][::-1]
                if q not in seen:
                    seen.add(q)
                    queue.append(q)
    return seen, lengthset


def all_matchings(n, remaining=None):
    if remaining is None:
        remaining = tuple(range(n))
    if not remaining:
        yield ()
        return
    a = remaining[0]
    for i, b in enumerate(remaining[1:], 1):
        if b - a in (1, n - 1):
            continue
        for rest in all_matchings(n, remaining[1:i] + remaining[i + 1:]):
            yield ((a, b),) + rest


def random_matching(n, rng):
    vertices = list(range(n))
    while True:
        rng.shuffle(vertices)
        matching = [(vertices[i], vertices[i + 1]) for i in range(0, n, 2)]
        if all(abs(u - v) not in (1, n - 1) for u, v in matching):
            return matching


def main():
    rng = Random(20261129)
    for n in range(4, 42, 2):
        tested = 0
        options = all_matchings(n) if n <= 12 else (random_matching(n, rng) for _ in range(15000))
        for matching in options:
            tested += 1
            g = root_graph(n, matching)
            states, lengths = inspect(g, (n,) + tuple(range(n)))
            if not any(map(dyadic, lengths)):
                print("FOUND", n, matching, len(states), sorted(lengths), flush=True)
                return
        print(n, tested, "all found a dyadic cycle", flush=True)


def two_ports_search():
    rng = Random(314159)
    for n in range(4, 36, 2):
        tested = 0
        options = all_matchings(n) if n <= 12 else (random_matching(n, rng) for _ in range(5000))
        for matching in options:
            for t in range(1, 1 + n // 2):
                tested += 1
                g = root_graph(n, matching)
                g[t-1].remove(t)
                g[t].remove(t-1)
                g.append({t-1, t})
                g[t-1].add(n+1)
                g[t].add(n+1)
                path = (n,) + tuple(range(t)) + (n+1,) + tuple(range(t,n))
                states, lengths = inspect(g, path)
                if not any(map(dyadic, lengths)) and all(p[-1] != n+1 for p in states):
                    print("FOUND 2 PORTS", n, matching, t, len(states), sorted(lengths), flush=True)
                    return g, path, states
        print(n, tested, "port placements tested", flush=True)


def gadget(n, matching, cuts):
    g = root_graph(n, matching)
    p = [n]
    for v in range(n):
        if v in cuts:
            u = len(g)
            g[v-1].remove(v)
            g[v].remove(v-1)
            g.append({v-1, v})
            g[v-1].add(u)
            g[v].add(u)
            p.append(u)
        p.append(v)
    return g, tuple(p)


def doubled(g):
    b = len(g)
    h = [set(x) for x in g] + [{v+b for v in x} for x in g]
    for v in range(b):
        if len(g[v])==2:
            h[v].add(b+v)
            h[b+v].add(v)
    return h


def three_connected(g):
    for x,y in combinations(range(len(g)),2):
        v = next(i for i in range(len(g)) if i not in (x,y))
        reached = {x,y,v}
        todo = [v]
        while todo:
            u=todo.pop()
            for w in g[u]-reached:
                reached.add(w)
                todo.append(w)
        if len(reached) != len(g):
            return False
    return True


def bipartite(g):
    parity = {0:0}
    todo = [0]
    while todo:
        u=todo.pop()
        for v in g[u]:
            if v in parity:
                if parity[v] == parity[u]:
                    return False
            else:
                parity[v] = 1-parity[u]
                todo.append(v)
    return True


def k_port_search(k, require_bp=False):
    rng = Random(314159)
    for n in range(4, 32, 2):
        tested = 0
        options = all_matchings(n) if n <= 12 else (random_matching(n, rng) for _ in range(5000))
        for matching in options:
            for cuts in combinations(range(1,n),k-1):
                tested += 1
                g, path = gadget(n, matching, cuts)
                if require_bp and not bipartite(g):
                    continue
                states, lengths = inspect(g, path)
                if any(map(dyadic, lengths)) or any(p[-1] > n for p in states):
                    continue
                if three_connected(doubled(g)):
                    print("FOUND", k,n,matching,cuts,len(states),sorted(lengths),flush=True)
                    return g,path,states
        print(n, tested, "port placements tested", flush=True)


if __name__ == "__main__":
    main()
