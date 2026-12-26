"""Small direct tests of terminal_disagreement.md. No external packages."""
from functools import lru_cache
from itertools import combinations, permutations, product


def pairs(n):
    return combinations(range(n), 2)


@lru_cache(maxsize=None)
def shapes(n):
    def rec(size, lo):
        if size == 0:
            yield ()
        for k in range(1, size + 1):
            for child in shapes(k):
                key = k, child
                if key >= lo:
                    for tail in rec(size-k, key):
                        yield (child,) + tail
    return tuple(rec(n-1, (0, ())))


def parents(shape):
    par = []

    def add(v, p):
        i = len(par)
        par.append(p)
        for child in v:
            add(child, i)

    add(shape, -1)
    return par


def path(par, a, b):
    route = []
    while a != b:
        if a < b:
            a, b = b, a
        route.append(a)
        a = par[a]
    return tuple(route + [a])


def partition(par, sites, terminals):
    active = set(terminals)
    for v in reversed(range(1, len(par))):
        if v in active:
            active.add(par[v])
    child = {v: [u for u in active if par[u] == v] for v in active}
    marked = terminals | {v for v in active if len(child[v]) > 1}
    choices = sorted(marked - terminals)
    for fav in product(*(child[v] for v in choices)):
        part = list(sites)
        pick = dict(zip(choices, fav))
        for v in sorted(marked):
            for u in child[v]:
                chain = []
                t = u
                while t not in marked:
                    chain.append(t)
                    t, = child[t]
                if pick.get(v) == u:
                    for w in chain + [t]:
                        part[w] = part[v]
                else:
                    for w in chain:
                        part[w] = u
        yield part


@lru_cache(maxsize=None)
def colors(k):
    # One bit per coloring, fixing first terminal to color zero.
    return {(a, b): sum(1 << i for i in range(1 << (k-1))
                        if ((i*2 >> a) ^ (i*2 >> b)) & 1)
            for a, b in pairs(k)}


def tree_test(n):
    cases = 0
    minpair = (1, 1)
    for shape in shapes(n):
        par = parents(shape)
        sites = range(n)
        paths = {(u, v): path(par, u, v) for u, v in pairs(n)}
        for mask in range(1, 1 << n, 2):
            ts = [i for i in sites if mask >> i & 1]
            routes = [(paths[ts[a], ts[b]], bits)
                      for (a, b), bits in colors(len(ts)).items()]
            faves = list(partition(par, sites, set(ts)))
            for c in sites:
                aim = 0
                good = [0]*len(faves)
                for route, bits in routes:
                    if c in route:
                        continue
                    aim |= bits
                    for j, part in enumerate(faves):
                        use = {part[x] for x in route}
                        if part[c] not in use and len(use) <= 5:
                            good[j] |= bits
                cases += aim.bit_count()
                if any(b != aim for b in good):
                    while aim:
                        bit = aim & -aim
                        aim -= bit
                        num = sum(bool(b & bit) for b in good)
                        den = len(faves)
                        assert 2*num >= den, (shape, ts, c, bit, num, den)
                        if num*minpair[1] < den*minpair[0]:
                            minpair = num, den
    print("tree", n, "shapes", len(shapes(n)), "eligible colorings with hole",
          cases, "minimum favorite fraction", "%s/%s" % minpair, flush=True)


def comps(adj, sites):
    todo = set(sites)
    while todo:
        s = todo.pop()
        stack = [s]
        group = {s}
        while stack:
            v = stack.pop()
            for w in adj[v] & todo:
                todo.remove(w)
                stack.append(w)
                group.add(w)
        yield group


def ordered_trees(adj, sites, r, trees):
    if len(sites) <= 1:
        return
    for c in sorted(sites):
        cs = list(comps(adj, sites - {c}))
        if len(cs) > 1:
            for a in cs:
                ordered_trees(adj, a | {c}, r if r in a else c, trees)
            return
    t = min(sites & adj[r])
    for p in permutations(sorted(sites - {r, t})):
        seq = [r, *p, t]
        if all(adj[v].intersection(seq[:i]) and adj[v].intersection(seq[i+1:])
               for i, v in enumerate(seq) if v in p):
            break
    else:
        raise AssertionError("st order")
    for i, v in enumerate(seq[1:], 1):
        left = min(adj[v].intersection(seq[:i])) if v != t else r
        right = max(adj[v].intersection(seq[i+1:])) if v != t else r
        for x, tr in zip((left, right), trees):
            tr[x].add(v)
            tr[v].add(x)


def forests(n):
    sites = set(range(n))
    graphs = holes = 0
    # Fix r = 0 without loss: all labeled graphs are used.
    r = 0
    edges = list(pairs(n))
    for e in range(1 << len(edges)):
        if e.bit_count() < n-1:
            continue
        adj = [set() for _ in sites]
        for i, (x, y) in enumerate(edges):
            if e >> i & 1:
                adj[x].add(y)
                adj[y].add(x)
        if len(next(comps(adj, sites))) != n:
            continue
        trees = [[set() for _ in sites] for _ in range(2)]
        ordered_trees(adj, sites, r, trees)
        assert all(sum(map(len, tr)) == 2*(n-1) and
                   len(next(comps(tr, sites))) == n for tr in trees)
        graphs += 1
        for c in sites:
            rest = sites - {c}
            cs = [list(comps(tr, rest)) for tr in trees]
            for a in comps(adj, rest):
                if r not in a:
                    assert a in cs[1]
                else:
                    assert a == set.union(*(b for d in cs for b in d if r in b))
            holes += 1
    print("forests", n, "connected labeled graphs", graphs, "holes", holes, flush=True)


if __name__ == "__main__":
    assert __debug__
    for n in range(2, 7):
        forests(n)
    for n in range(2, 10):
        tree_test(n)
