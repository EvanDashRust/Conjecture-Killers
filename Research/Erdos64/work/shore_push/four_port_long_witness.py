"""A planar three-port substitution proving 32 is necessary at carving width four."""
from collections import deque
from itertools import combinations, permutations
import json
from pathlib import Path
import sys


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    return adj


def distances(adj, source):
    dist = {source: 0}
    todo = deque([source])
    while todo:
        u = todo.popleft()
        for v in adj[u] - dist.keys():
            dist[v] = dist[u] + 1
            todo.append(v)
    return dist


def offset(tree, n):
    return n + tree if isinstance(tree, int) else [offset(x, n) for x in tree]


def assemble(pieces, links, outlets, shape):
    edges, tips, children = [], [], []
    n = 0
    for size, inside, ports, tree in pieces:
        edges.extend((n + u, n + v) for u, v in inside)
        tips.append([n + u for u in ports])
        children.append(offset(tree, n))
        n += size
    edges.extend((tips[a][x], tips[b][y]) for a, x, b, y in links)
    def nest(node):
        return children[node] if isinstance(node, int) else [nest(x) for x in node]
    return n, edges, [tips[a][i] for a, i in outlets], nest(shape)


def triangle(pieces):
    # In each child use a most-distant port pair for the internal triangle.
    permutations_for_children = []
    for n, edges, tips, _ in pieces:
        adj = graph(n, edges)
        order = max(permutations(range(3)), key=lambda p: distances(adj, tips[p[0]])[tips[p[1]]])
        permutations_for_children.append(order)
    spec = permutations_for_children
    links = [(i, spec[i][1], (i+1)%3, spec[(i+1)%3][0]) for i in range(3)]
    return assemble(pieces, links, [(i, spec[i][2]) for i in range(3)], [[0, 1], 2])


def first_cycle(adj, target):
    def visit(path, seen):
        if len(path) == target:
            return path if path[0] in adj[path[-1]] else None
        for v in adj[path[-1]]:
            if v > path[0] and not seen & (1 << v):
                sol = visit(path + [v], seen | (1 << v))
                if sol:
                    return sol
        return None
    for s in range(len(adj)):
        found = visit([s], 1 << s)
        if found:
            return found
    return None


def check_tree(adj, tree):
    cuts = []
    def visit(node):
        if isinstance(node, int):
            sites = {node}
        else:
            a, b = map(visit, node)
            assert not a & b
            sites = a | b
        cuts.append(sum(len(adj[u] - sites) for u in sites))
        return sites
    assert visit(tree) == set(range(len(adj)))
    return max(cuts)


def main():
    unit = 1, [], [0, 0, 0], 0
    three = triangle([unit] * 3)
    seven = triangle([three, three, unit])
    fifteen = triangle([seven, seven, unit])
    pole = triangle([fifteen] * 3)
    for size, edges, tips, _ in (three, seven, fifteen, pole):
        adj = graph(size, edges)
        print("sites", size, "port distances", sorted(distances(adj, u)[v] for u, v in combinations(tips, 2)))
    # Four poles, with one joining link for each edge of K4.
    ports = [[j for j in range(4) if j != i] for i in range(4)]
    links = [(i, ports[i].index(j), j, ports[j].index(i)) for i, j in combinations(range(4), 2)]
    n, edges, _, tree = assemble([pole] * 4, links, [], [[0, 1], [2, 3]])
    adj = graph(n, edges)
    assert len(distances(adj, 0)) == n and all(len(t) == 3 for t in adj)
    assert check_tree(adj, tree) == 4
    for target in (4, 8, 16):
        assert first_cycle(adj, target) is None
    cyc = first_cycle(adj, 32)
    assert len(cyc) == len(set(cyc)) == 32 and all(v in adj[u] for u, v in zip(cyc, cyc[1:] + cyc[:1]))
    print("order", n, "edges", len(edges), "carving width at most 4; no C4,C8,C16; C32", cyc)
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(dict(order=n, edges=edges, carving=tree, cycle32=cyc)) + "\n")


if __name__ == "__main__":
    main()
