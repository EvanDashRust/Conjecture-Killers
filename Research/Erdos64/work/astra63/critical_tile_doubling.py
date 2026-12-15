"""Check concrete terminal spectra for the exact doubling substitution."""
from itertools import combinations
from cubic_hole_routing import next_trees

CASES = ((3, 7), (7, 380208), (7, 439472), (8, 48641120), (8, 91311172))


def make_graph(n, mask):
    adj = [[] for _ in range(n)]
    for bit, (a, b) in enumerate(combinations(range(n), 2)):
        if mask & (1 << bit):
            adj[a].append(b)
            adj[b].append(a)
    return adj


def spectrum(adj, s, t):
    paths = [([s], {s})]
    lengths = set()
    while paths:
        path, visited = paths.pop()
        if path[-1] == t:
            lengths.add(len(path) - 1)
            continue
        for neighbor in adj[path[-1]]:
            if neighbor not in visited:
                paths.append(([*path, neighbor], visited | {neighbor}))
    return sorted(lengths)


def tree_paths(tree, root):
    paths = {root: (root,)}
    queue = [root]
    for v in queue:
        for w in tree[v]:
            if w not in paths:
                paths[w] = paths[v] + (w,)
                queue.append(w)
    return paths


def check_group_distances():
    trees = [[[]]]
    checked = 0
    for n in range(1, 10):
        for tree in trees:
            for root in range(n):
                prefixes = tree_paths(tree, root)
                odd = {v: (len(prefixes[v])-1) % 2 for v in range(n)}
                group = {v: prefixes[v][-2] if odd[v] else v for v in range(n)}
                reduced = {g: set() for g in group.values()}
                for v in range(n):
                    for w in tree[v]:
                        if group[v] != group[w]:
                            reduced[group[v]].add(group[w])
                end_rooted_path = len(tree[root]) <= 1 and all(len(nbs) <= 2 for nbs in tree)
                for x in range(n):
                    physical = tree_paths(tree, x)
                    logical = tree_paths(reduced, group[x])
                    for y in range(x, n):
                        q = logical[group[y]]
                        traversed = []
                        for v in physical[y]:
                            if not traversed or traversed[-1] != group[v]:
                                traversed.append(group[v])
                        assert tuple(traversed) == q
                        ancestors = set(prefixes[y])
                        lca = next(v for v in reversed(prefixes[x]) if v in ancestors)
                        deficit = 2 * (len(q) + 1) - (len(physical[y]) + 1)
                        assert deficit == 2 - odd[x] - odd[y] + 2 * odd[lca]
                        assert 0 <= deficit <= 4
                        if end_rooted_path:
                            assert 1 <= deficit <= 3
                        checked += 1
        trees = next_trees(trees)
    print("rooted tree/group path comparisons:", checked)


if __name__ == "__main__":
    for n, mask in CASES:
        graph = make_graph(n, mask)
        ports = [v for v, nb in enumerate(graph) if len(nb) == 2]
        assert len(ports) == 3
        for s, t in combinations(ports, 2):
            actual = spectrum(graph, s, t)
            assert actual == list(range(actual[0], n))
            assert (1 in actual if n == 3 else {3, 5} <= set(actual))
            print(f"{n} {mask} ports {s},{t}: {actual}")
    check_group_distances()

