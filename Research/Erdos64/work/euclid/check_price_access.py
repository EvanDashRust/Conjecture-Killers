"""Short mixed generators and midpoint splice tests. No limiting input tested."""
from collections import Counter
from itertools import combinations, pairwise
import networkx as nx


def edges(path):
    return {tuple(sorted(e)) for e in pairwise(path)}


def generators(g):
    tree = nx.bfs_tree(g, min(g)).to_undirected()
    d = nx.diameter(g)
    for u, v in g.edges():
        if not tree.has_edge(u, v):
            cycle = nx.shortest_path(tree, u, v) + [u]
            assert len(cycle) - 1 <= 2 * d + 1
            yield cycle


def test(g, cycles, s, t, cnt):
    paths = sorted(nx.all_simple_paths(g, s, t), key=len)
    full = set().union(*map(edges, paths))
    low = {}
    for a in range(len(paths[0]) - 1, len(paths[-1]) - 1):
        for path in paths:
            if len(path) - 1 == a:
                low.update((e, path) for e in edges(path))
        cnt["cuts"] += 1
        if full == low.keys():
            cnt["all-covered"] += 1
            q = next(p for p in paths if len(p) - 1 > a)
            assert len(q) - 1 <= 4*a + 2
            continue
        mixed = [c for c in cycles if edges(c) & low.keys() and edges(c) - low.keys()]
        assert mixed
        for c in mixed[:1]:
            x, y = min(edges(c) & low.keys())
            path = low[x, y]
            i = next(i for i in range(len(c)-1) if c[i] in path)
            seq = c[i:-1] + c[:i+1]
            start = 0
            for j in range(1, len(seq)):
                if seq[j] not in path:
                    continue
                ear = seq[start:j+1]
                start = j
                if edges(ear) <= low.keys():
                    continue
                r, h = path.index(ear[0]), path.index(ear[-1])
                if r > h:
                    r, h = h, r
                    ear = ear[::-1]
                z = path[:r] + ear + path[h+1:]
                assert nx.is_simple_path(g, z)
                assert (z[0], z[-1]) == (s, t)
                assert a < len(z)-1 <= a+len(c)-1
                cnt["mixed"] += 1
                break
            else:
                raise AssertionError("missing mixed splice")


if __name__ == "__main__":
    cnt = Counter()
    for g in nx.graph_atlas_g():
        if len(g) < 2 or not nx.is_connected(g):
            continue
        cnt["graphs"] += 1
        cycles = list(generators(g))
        for s, t in combinations(g, 2):
            test(g, cycles, s, t, cnt)
    print("Connected atlas graphs on 2 to 7 vertices. All unordered terminal pairs.")
    print(sorted(cnt.items()))
    assert cnt["mixed"] + cnt["all-covered"] == cnt["cuts"]
