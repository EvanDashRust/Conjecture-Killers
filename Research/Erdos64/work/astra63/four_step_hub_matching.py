"""Check the physical eight-cycle in four_step_hub_matching.md."""

from random import Random


def rim_adjacent(u, v, n):
    return (u - v) % n in (1, n - 1)


def eligible_vertices(t, missing):
    return [u for u in range(4 * t) if u % 4 or u // 4 in missing]


def matchings(vertices, n):
    if not vertices:
        yield []
        return
    u, *others = vertices
    for j, v in enumerate(others):
        if not rim_adjacent(u, v, n):
            for rest in matchings(others[:j] + others[j + 1:], n):
                yield [(u, v), *rest]


def random_matching(t, missing, rng):
    vertices = eligible_vertices(t, missing)
    while True:
        rng.shuffle(vertices)
        result = list(zip(vertices[::2], vertices[1::2]))
        if all(not rim_adjacent(u, v, 4 * t) for u, v in result):
            return result


def graph(t, missing, matching):
    n = 4 * t
    adj = [set() for _ in range(n + 1)]
    edges = ([(i, (i + 1) % n) for i in range(n)]
             + [(n, 4 * i) for i in range(t) if i not in missing]
             + matching)
    for u, v in edges:
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    assert all(len(neighbors) == 3 for neighbors in adj[:-1])
    return adj


def constructive_cycle(t, missing, matching):
    n = 4 * t
    mate = {u: v for a, b in matching for u, v in ((a, b), (b, a))}
    good = {i for i in range(t) if not ({i, (i + 1) % t} & missing)}

    def near(y):
        return (y - 1 if y % 4 == 1 else y + 1) % n

    for i in good:
        mid = 4 * i + 2
        y = mate[mid]
        j = y // 4
        if j in good and y % 2:
            assert j != i
            far_y = (y + 3 if y % 4 == 1 else y - 3) % n
            other_y = 8 * j + 4 - y
            x = next(x for x in [mid - 1, mid + 1] if near(x) != far_y)
            return [n, near(x), x, mid, y, 4 * j + 2, other_y, far_y]

    for i in good:
        mid = 4 * i + 2
        mid_j = mate[mid]
        if mid_j % 4 != 2 or mid_j // 4 not in good:
            continue
        for x in (mid - 1, mid + 1):
            y = mate[x]
            if y % 2 and y // 4 in good:
                w = next(w for w in (mid_j - 1, mid_j + 1) if near(w) != near(y))
                return [n, near(y), y, x, mid, mid_j, w, near(w)]
    raise AssertionError("missing guaranteed physical C8")


def exact_hub_c8(adj):
    hub = len(adj) - 1

    def search(u, seen):
        if len(seen) == 8:
            return hub in adj[u]
        return any(search(v, seen | {v}) for v in adj[u] if v not in seen)

    return search(hub, {hub})


def check(t, missing, matching, exhaustive_dfs):
    adj = graph(t, missing, matching)
    cycle = constructive_cycle(t, missing, matching)
    assert len(cycle) == len(set(cycle)) == 8
    assert all(v in adj[u] for u, v in zip(cycle, cycle[1:] + cycle[:1]))
    if exhaustive_dfs:
        assert exact_hub_c8(adj)


def main():
    for t in (2, 4):
        count = 0
        for matching in matchings(eligible_vertices(t, set()), 4 * t):
            check(t, set(), matching, True)
            count += 1
        print(f"t={t}: all {count} simple matching completions; "
              "explicit witness and independent hub-cycle DFS passed")
    rng = Random(64)
    for t, k in ((6, 0), (11, 1), (20, 2), (21, 1), (42, 2)):
        for _ in range(128):
            missing = set(rng.sample(range(t), k))
            check(t, missing, random_matching(t, missing, rng), True)
        print(f"t={t}, omissions={k}: 128 seeded completions passed")


if __name__ == "__main__":
    main()
