"""Small physical menus used in the prescribed-seam proof. Standard library only."""
from itertools import combinations, combinations_with_replacement, product


def polygon(graph, vertices):
    for i, v in enumerate(vertices):
        edge(graph, v, vertices[(i + 1) % len(vertices)])


def edge(graph, u, v):
    graph[u].add(v)
    graph[v].add(u)


def prices(graph, u, v, visited=frozenset()):
    if u == v:
        return {len(visited)}
    used = visited | {u}
    return set().union(*(prices(graph, w, v, used) for w in graph[u] - used))


def distance(a, b):
    return min((a - b) % 5, (b - a) % 5)


def check_fusions():
    sites = set(range(5))
    cliques = [set(q) for n in (1, 2) for q in combinations(sites, n)
               if all(distance(i, j) == 1 for i, j in combinations(q, 2))]
    good_normal = {1, 4}
    good_special = {2, 3, 5, 6, 7}
    count = 0
    for a, b in combinations(cliques, 2):
        if not all(distance(i, j) == 2 for i in a for j in b):
            continue
        g = [set() for _ in range(8)]
        polygon(g, list(range(5)))
        polygon(g, [5, 6, 7])
        for socket, group in ((5, a), (6, b)):
            for i in group:
                edge(g, i, socket)
        good = {i: set() for i in sites}
        for i, j in combinations(sites, 2):
            menu = prices(g, i, j)
            if good_normal <= menu or good_special <= menu:
                good[i].add(j)
                good[j].add(i)
        for missing in sites - a - b:
            mandatory = sites - a - b - {missing}
            for size in range(1, 5):
                for opt in combinations(sites - {missing}, size):
                    thin = set(opt)
                    if not mandatory <= thin:
                        continue
                    reached = {min(thin)}
                    for _ in thin:
                        reached |= thin & set.union(*(good[i] for i in reached))
                    assert reached == thin, (a, b, missing, thin)
                    count += 1
    print("complete one-missing-port fused configurations, all connected:", count)


def dyadic(n):
    return n >= 4 and n & (n - 1) == 0


def small_zero_cases():
    # Entries combine one P-like or mixed menu with its share of ordinary
    # seam and minimum A-turn prices. Remove the +1 reserves before summing.
    regular = ((4, 7), (5, 6, 8, 9, 10), (3, 4, 5, 6))
    bad = {"regular": (), "diagonal": ((5, 6),), "zero": ((3,),)}
    misses = []
    for h in (2, 3):
        for s in (1, 2):
            for name, extra in bad.items():
                for base in combinations_with_replacement(regular, h - len(extra)):
                    terms = base + extra + ((0, 1),) * (h - s)
                    if not any(dyadic(sum(t) - s) for t in product(*terms)):
                        misses.append((h, s, name, base))
    expected = [(2, 1, "zero", ((4, 7),)),
                (2, 2, "regular", ((4, 7), (4, 7))),
                (2, 2, "zero", ((5, 6, 8, 9, 10),))]
    assert misses == expected, misses
    print("all h=2,3 unit-reserve exceptions:", misses)


def parallel_control():
    g = [set() for _ in range(16)]
    for v in (list(range(5)), [5, 6, 7], [8, 9, 10], list(range(11, 16))):
        polygon(g, v)
    for u, v in ((0, 5), (1, 5), (3, 6), (2, 8), (7, 11), (9, 13)):
        edge(g, u, v)
    lengths = set()
    for u in range(len(g)):
        for v in sorted(g[u]):
            if v <= u:
                continue
            g[u].remove(v)
            g[v].remove(u)
            lengths |= {p + 1 for p in prices(g, u, v)}
            edge(g, u, v)
    assert lengths == {3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15}
    print("local parallel survivor, all physical cycle lengths:", sorted(lengths))


if __name__ == "__main__":
    check_fusions()
    small_zero_cases()
    parallel_control()
