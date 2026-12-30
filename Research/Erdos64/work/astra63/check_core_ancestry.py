"""Finite checks on projections of incidence walks. Run beside check_direct_split.py."""

from collections import Counter, deque
from itertools import combinations, pairwise

from check_direct_split import K, L, classes, core, cycles, edge


def graph(shores, bridge=False):
    """Long cyclic shores with two triangles split by deleting a bypass.

    At the third port either identify all shore centers or join two by a bridge.
    """
    adj = {}
    shoresites = []

    def site():
        x = len(adj)
        adj[x] = set()
        return x

    def join(a, b):
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)

    def path(a, b, length):
        for _ in range(length - 1):
            v = site()
            join(a, v)
            a = v
        join(a, b)

    for _ in range(shores):
        v = [
            site() if i != 2 or bridge or not shoresites else shoresites[0][2]
            for i in range(7)
        ]
        for i, j in [
            (0, 1),
            (1, 2),
            (2, 0),
            (2, 3),
            (3, 4),
            (4, 2),
            (0, 5),
            (5, 6),
            (6, 4),
        ]:
            join(v[i], v[j])
        path(v[0], v[4], K + 2)
        shoresites.append(v)
    if bridge:
        path(shoresites[0][2], shoresites[1][2], 4)
    return adj, shoresites


def reduced(adj, cut):
    return {x: ns - cut for x, ns in adj.items() if x not in cut}


def incidence(adj, allcycles):
    present = [c for c in allcycles if set(c) <= adj.keys()]
    group = classes(adj, present)
    live = core(adj, group)
    graph = {v: set() for v in live}
    for e, key in group.items():
        if key not in live:
            continue
        for v in e:
            if v in live:
                graph[v].add(key)
                graph[key].add(v)
    return group, graph


def chains(inc):
    """Include cycles and loops. Each directed edge is marked in both orders."""
    seen = set()
    for v in sorted(inc, key=lambda x: len(inc[x]), reverse=True):
        for w in inc[v]:
            if (v, w) in seen:
                continue
            a, b = v, w
            path = [a]
            while (a, b) not in seen:
                seen.add((a, b))
                seen.add((b, a))
                path.append(b)
                if len(inc[b]) != 2:
                    break
                a, b = b, next(c for c in inc[b] if c != a)
            yield path


def closed_walk(v, w, inc):
    """Find a nonempty NB return in directed-edge states."""
    start = v, w
    todo = deque([start])
    parent = {start: None}
    while todo:
        old, x = state = todo.popleft()
        for y in inc[x]:
            if y == old:
                continue
            nxt = x, y
            if nxt == start:
                seq = []
                while state is not None:
                    seq.append(state[0])
                    state = parent[state]
                return list(reversed(seq))
            if nxt not in parent:
                todo.append(nxt)
                parent[nxt] = state
    raise AssertionError("a live incidence has no nonbacktracking return")


def directed_pairs(path):
    return {(path[i - 1], v) for i, v in enumerate(path)}


def verify_cut(adj, allcycles, old, cut, forbidden, stats):
    parent, oldinc = old
    group, live = incidence(reduced(adj, cut), allcycles)
    for e, c in group.items():
        if c in live:
            assert parent[e] == parent[c] and parent[c] in oldinc
    todo = {(x, y) for x in live for y in live[x]}
    stats["cuts"] += 1
    while todo:
        first = next(iter(todo))
        walk = closed_walk(*first, live)
        todo.difference_update(directed_pairs(walk))
        if isinstance(walk[0], int):
            walk = walk[1:] + walk[:1]
        assert all(not isinstance(c, int) for c in walk[::2])
        compressed = []
        for i in range(0, len(walk), 2):
            before = parent[walk[i - 2]]
            after = parent[walk[i]]
            if before != after:
                compressed.extend([walk[i - 1], after])
        assert compressed
        assert all(v not in cut for v in compressed)
        assert not directed_pairs(compressed) & forbidden
        for i, v in enumerate(compressed):
            assert compressed[i - 1] in oldinc[v]
            assert compressed[i - 1] != compressed[(i + 1) % len(compressed)]
        stats["walks"] += 1
        stats["contracted_runs"] += int(len(compressed) < len(walk))
        stats["nonsimple_returns"] += int(len(walk) > len(set(walk)))
        stats["bridge_uses"] += int(
            any((b, a) in directed_pairs(walk) for a, b in directed_pairs(walk))
        )


def check_root_depth(adj, allcycles, stats):
    group = classes(adj, allcycles)
    for c in set(group.values()):
        vertices = {x for e, k in group.items() if k == c for x in e}
        if len(vertices) < 3:
            continue
        block = {v: {x for x in adj[v] if group[edge(x, v)] == c} for v in vertices}
        for root in vertices:
            ancestors = {}

            def visit(x, track, ancestors=ancestors, block=block):
                ancestors[x] = track
                for y in sorted(block[x]):
                    if y not in ancestors:
                        visit(y, track + [x])

            visit(root, [])
            for count in range(1, len(vertices) + 1):
                for selected in combinations(vertices, count):
                    marked = set(selected)
                    stack = [selected[0]]
                    visited = set(stack)
                    while stack:
                        x = stack.pop()
                        for y in (block[x] & marked) - visited:
                            visited.add(y)
                            stack.append(y)
                    if visited != marked:
                        continue
                    shallow = min(marked, key=lambda x: len(ancestors[x]))
                    assert all(shallow in ancestors[x] for x in marked - {shallow})
                    stats["depth_tests"] += 1


def main():
    stats = Counter()
    for n, bridge in [(1, False), (2, False), (2, True), (3, False)]:
        adj, sites = graph(n, bridge)
        allcycles = list(cycles(adj))
        assert all(not L <= len(c) <= K and len(c) & (len(c) - 1) for c in allcycles)
        assert max(map(len, allcycles)) > K
        check_root_depth(adj, allcycles, stats)
        old = incidence(adj, allcycles)
        split = {v[5] for v in sites}
        for cut in [set(), split, {sites[0][6]}]:
            verify_cut(adj, allcycles, old, cut, set(), stats)
        for path in chains(old[1]):
            real = [v for v in path if isinstance(v, int)]
            assert real
            stats["strings"] += 1
            stats["direct_incidence"] += int(len(path) == 2)
            stats["zero_identification"] += int(len(path) == 3 and len(real) == 1)
            stats["cycle_components"] += int(
                path[0] == path[-1] and len(old[1][path[0]]) == 2
            )
            stats["loops"] += int(path[0] == path[-1] and len(old[1][path[0]]) > 2)
            forbidden = set(pairwise(path)) | set(zip(path[1:], path))
            for v in {real[0], real[len(real) // 2], real[-1]}:
                for extra in [set(), split]:
                    verify_cut(adj, allcycles, old, {v} | extra, forbidden, stats)
    for key, val in sorted(stats.items()):
        assert val > 0, key
        print(key, val)
    print("all_core_ancestry_controls_passed")


if __name__ == "__main__":
    main()
