"""Run python -B shared_clock_overlap_check.py with NetworkX."""

from itertools import combinations, permutations, product
from math import log
from random import Random

import networkx as nx

rng = Random(6932433)


def contact_orders():
    valid = {}
    for n in (4, 5):
        valid[n] = []
        for perm in permutations(range(n)):
            if not any(a < b < c or a > b > c for a, b, c in combinations(perm, 3)):
                valid[n].append(perm)
    assert len(valid[4]) == 4 and not valid[5]
    return len(valid[4]), len(valid[5])


def chains():
    tests = 0
    count = 0
    for graph in nx.graph_atlas_g():
        if len(graph) != 7 or not nx.is_connected(graph):
            continue
        for a, b in combinations(graph, 2):
            if not nx.is_biconnected(nx.compose(graph, nx.Graph([(a, b)]))):
                continue
            # Every other vertex v is on a simple a,b path.
            orders = set()
            remaining = sorted(set(graph) - {a, b})
            for u, w in combinations(remaining, 2):
                for path in nx.all_simple_paths(graph, u, w):
                    for v in path[1:-1]:
                        orders.update(((u, v, w), (w, v, u)))
            for q in permutations(remaining):
                assert any(m in orders for m in combinations(q, 3))
                tests += 1
            count += 1
            break
    return count, tests


def budgets():
    cases = transfers = 0
    for active, passive, ordinary in product(range(3), repeat=3):
        if active + passive + ordinary > 2:
            continue
        for i, j, u, v in product(range(7), repeat=4):
            available = active + passive + ordinary
            if min(i, j) + active < 1 or min(i + u, j + v) + available < 3:
                continue
            parent = 3 * (active + i + j) + passive + u + v
            if parent <= 6:
                continue
            left = 3 * (active + i) + passive + ordinary + u
            right = 3 * (active + j) + passive + ordinary + v
            assert max(left - 6, 0) + max(right - 6, 0) <= parent - 6
            if left <= 6 and right == parent:
                assert (active, passive, ordinary, i, u) == (1, 0, 1, 0, 1)
                transfers += 1
            cases += 1
    return cases, transfers


def fragment_costs():
    bound = 30000
    large, copies, initial, charges = 0, 0, 0, 0
    for _ in range(30):
        n = rng.randint(1000, bound)
        initial += n
        totals = [0] * n
        todo = [list(range(n))]
        while todo:
            vertices = todo.pop()
            if len(vertices) < 12:
                continue
            size = rng.randint(1, len(vertices) // 2)
            separator = min(size // 5, rng.randrange(3, 12))
            if separator < 3 or rng.random() < 0.5:
                separator = rng.randrange(3)
            else:
                large += separator
            size = min(size, (len(vertices) - separator) // 2)
            cut = vertices[:separator]
            small = vertices[separator:separator + size]
            other = vertices[separator + size:]
            if separator >= 3:
                assert len(cut) + len(small) <= 0.6 * len(vertices)
                for k in small:
                    totals[k] += 1
                    charges += 1
            new = list(range(len(totals), len(totals) + len(cut)))
            totals.extend([0] * len(cut))
            copies += len(cut)
            todo.extend((small + cut, other + new))
        assert max(totals) <= log(n) / log(1 / 0.6) + 1
    return initial, copies, large, charges

def token_paths():
    paths = []
    next_site = 5
    selected = set()
    todo = [(0, {k: [k] for k in range(5)})]
    while todo:
        depth, tokens = todo.pop()
        for _ in range(rng.randrange(30)):
            p = rng.choice(sorted(tokens))
            arm = tokens.pop(p)
            b, y = next_site, next_site + 1
            selected.add(b)
            next_site += 2
            arm.extend([b, y])
            tokens[y] = arm
        if depth >= 10:
            paths.extend(tokens.values())
            continue
        children = [{}, {}]
        shared = set(rng.sample(sorted(tokens), min(len(tokens), rng.randrange(3))))
        for p, arm in tokens.items():
            if p in shared:
                paths.append(arm)
                for c in children:
                    c[p] = [p]
            else:
                rng.choice(children)[p] = arm
        for c in children:
            c[next_site] = [next_site]
        next_site += 1
        todo.extend((depth + 1, c) for c in children)
    used = []
    for arm in paths:
        assert len(arm) == len(set(arm))
        used.extend(arm[1:-1])
    assert len(used) == len(set(used))
    assert selected <= set(used)
    return len(paths), len(selected), len(used)


def spokes():
    g = nx.complete_graph(18)
    protected = set(g)
    rail = []
    for i in range(18):
        x = 20 + i
        rail.append(x)
        if i not in (0, 17):
            protected.add(x)
        nx.add_path(g, [x, 40 + i, i])
        rail.extend((60 + i, 80 + i))
    nx.add_path(g, rail)
    pairs = 0
    for losses in combinations(g, 2):
        h = g.subgraph(set(g) - set(losses))
        kept = protected - set(losses)
        assert kept <= nx.node_connected_component(h, min(kept))
        pairs += 1
    return pairs


if __name__ == "__main__":
    print("No monotone triple at orders four and five", contact_orders())
    print("Block chains and five-site orders", chains())
    print("Feasible cut budgets and transfers", budgets())
    print("Initial sites, copies, large-cut sites, charges", fragment_costs())
    print("Tokens, selected starts, interior sites", token_paths())
    print("Physical spoke loss pairs", spokes())
