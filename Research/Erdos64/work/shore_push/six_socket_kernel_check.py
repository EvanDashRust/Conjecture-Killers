"""Check three-pair closures directly on the labelled physical graph."""
from collections import Counter
from itertools import combinations


def profiles(edges, left, prefix=()):
    if not edges:
        if not left:
            yield prefix
        return
    for size in range(max(0, left - 2 * (edges - 1)), min(2, left) + 1):
        yield from profiles(edges - 1, left - size, prefix + (size,))


def matchings(tips):
    if not tips:
        yield ()
        return
    first, *rest = tips
    for i, partner in enumerate(rest):
        for suffix in matchings(rest[:i] + rest[i+1:]):
            yield ((first, partner),) + suffix


def subdivide(core, counts):
    order = 1 + max(max(edge) for edge in core)
    adj = [[] for _ in range(order + 6)]
    owners = {}
    next_site = order
    for index, ((a, b), count) in enumerate(zip(core, counts)):
        chain = [a]
        for _ in range(count):
            owners[next_site] = index
            chain.append(next_site)
            next_site += 1
        chain.append(b)
        for u,v in zip(chain, chain[1:]):
            adj[u].append(v)
            adj[v].append(u)
    return adj, owners


def closes(adj, pairs):
    # Traverse the first external edge, then search a simple return with the
    # other two labelled edges. A virtual edge can parallel a physical one.
    start, first = pairs[0]
    extra = {}
    for flag, (x,y) in zip((1,2), pairs[1:]):
        extra[x] = (y, flag)
        extra[y] = (x, flag)

    def dfs(u, seen, flags):
        for v in adj[u]:
            if v == start:
                if flags == 3:
                    return True
            elif not seen >> v & 1 and dfs(v, seen | (1 << v), flags):
                return True
        if u in extra:
            v, flag = extra[u]
            if not seen >> v & 1 and dfs(v, seen | (1 << v), flags | flag):
                return True
        return False

    return dfs(first, (1 << first) | (1 << start), 0)


def cut(core, removed):
    reached = {core[0][0]}
    while True:
        before = len(reached)
        for i,(a,b) in enumerate(core):
            if i not in removed and (a in reached or b in reached):
                reached.update((a,b))
        if len(reached) == before:
            return len(reached) < 1 + max(max(edge) for edge in core)


def check(name, core):
    totals = Counter()
    for counts in profiles(len(core), 6):
        adj, owners = subdivide(core, counts)
        for pairs in matchings(tuple(owners)):
            self_pairs = {owners[x] for x,y in pairs if owners[x] == owners[y]}
            predicted_failure = len(self_pairs) == 3 and cut(core, self_pairs)
            succeeded = closes(adj, pairs)
            assert succeeded != predicted_failure, (name, counts, pairs)
            totals['closed' if succeeded else 'failed cut'] += 1
    print(name, dict(totals), flush=True)


if __name__ == '__main__':
    check('triple link', [(0,1)] * 3)
    check('tetrahedron', list(combinations(range(4),2)))
    check('K3,3', [(a,b) for a in range(3) for b in range(3,6)])
