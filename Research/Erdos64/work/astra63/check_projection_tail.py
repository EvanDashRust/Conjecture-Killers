"""Enumerate simple 2-degenerate C4,C8-free graphs up to a deficiency limit.

Use a complete degree 0/1/2 extension and an isomorphism-invariant canonical
tuple by equitable partition refinement and exhaustive individualization.
No omitted longer dyadic is used for the upper bound.
"""
from itertools import combinations


def verts(mask):
    while mask:
        x = mask & -mask
        yield x.bit_length() - 1
        mask ^= x


def canonical(graph):
    n = len(graph)

    def rec(parts):
        while True:
            more = []
            for cell in parts:
                if cell & (cell-1) == 0:
                    more.append(cell)
                    continue
                classes = {}
                for v in verts(cell):
                    key = tuple((graph[v] & row).bit_count() for row in parts)
                    classes[key] = classes.get(key, 0) | (1<<v)
                more += [classes[key] for key in sorted(classes)]
            if len(more) == len(parts):
                break
            parts = more
        if len(parts) == n:
            perm = [v.bit_length()-1 for v in parts]
            return tuple(sum(1<<j for j,v in enumerate(perm) if graph[u] >> v & 1)
                         for u in perm)
        i = min((i for i, x in enumerate(parts) if x & (x-1)),
                key=lambda j: parts[j].bit_count())
        cell = parts[i]
        twins = set()
        best = None
        for v in verts(cell):
            # Skip only when swapping two vertices fixes the entire rest.
            if any(graph[v] & ~((1<<v)|(1<<w)) == graph[w] & ~((1<<v)|(1<<w))
                   for w in twins):
                continue
            twins.add(v)
            result = rec(parts[:i] + [1<<v, cell ^ (1<<v)] + parts[i+1:])
            if best is None or result < best:
                best = result
        return best
    return rec([(1<<n)-1])


def extend(graph, slack):
    n = len(graph)
    for k in range(max(0, 2-slack), min(2,n)+1):
        for nbs in combinations(range(n), k):
            if k == 2:
                u,v = nbs
                if graph[u] & graph[v]:
                    continue
                def long_path(k, x, visited):
                    if k == 1:
                        return (graph[x] >> v) & 1
                    return any(long_path(k-1, z, visited | (1<<z)) for z in verts(graph[x] & ~visited))
                if n >= 7 and long_path(6, u, (1<<u)|(1<<v)):
                    continue
            new = list(graph)
            for u in nbs:
                new[u] |= 1 << n
            new.append(sum(1<<u for u in nbs))
            yield tuple(new)


def run(cap, max_n):
    from collections import Counter
    current = {(): 0}
    for n in range(1,max_n+1):
        nxt = {}
        tries = 0
        for graph, d in current.items():
            for next_graph in extend(graph, cap-d):
                tries += 1
                nxt[canonical(next_graph)] = d+2-next_graph[-1].bit_count()
        current = nxt
        print(n, tries, sorted(Counter(current.values()).items()), flush=True)
        if not current:
            break
    return current


if __name__ == "__main__":
    assert __debug__
    assert not run(6, 11)
    print("No eleven-vertex example of deficit at most six.")
