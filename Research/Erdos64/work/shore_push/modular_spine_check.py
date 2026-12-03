"""Exact small checks of terminal rigidity on a path with matching chords."""

import argparse
import json


def path_lengths(graph, s, t):
    lengths = set()
    stack = [(s, 1 << s, 0)]
    while stack:
        v, used, length = stack.pop()
        if v == t:
            lengths.add(length)
            continue
        for w in graph[v]:
            if not used & (1 << w):
                stack.append((w, used | (1 << w), length + 1))
    return sorted(lengths)


def example(n, modulus):
    # A single chord replacing the spine interval [i,j] forces j-i=1 mod g.
    # A pair i<u<j<v also allows a path with one reversed run u..j.
    # Its length comparison forces 2*(j-u)=0 mod g.
    graph = [set() for _ in range(n)]
    for i in range(n - 1):
        graph[i].add(i + 1)
        graph[i + 1].add(i)
    chosen = []
    best = None
    best_menu = None
    leaves = 0

    def dfs(i, free):
        nonlocal best, best_menu, leaves
        if best is not None and len(chosen) + free.bit_count() // 2 <= len(best):
            return
        while i < n and not free & (1 << i):
            i += 1
        if i == n:
            if len(graph[0]) != 2 or len(graph[-1]) != 2:
                return
            leaves += 1
            menu = path_lengths(graph, 0, n - 1)
            if all((length - n + 1) % modulus == 0 for length in menu):
                best, best_menu = list(chosen), menu
            return
        rest = free ^ (1 << i)
        for j in range(i + 1 + modulus, n, modulus):
            if not rest & (1 << j):
                continue
            if any(a < i < b < j and 2 * (b - i) % modulus for a, b in chosen):
                continue
            # Adding ij creates a square exactly if an existing 3-edge path joins i,j.
            if any(graph[x] & graph[j] for x in graph[i]):
                continue
            graph[i].add(j)
            graph[j].add(i)
            chosen.append((i, j))
            dfs(i + 1, rest ^ (1 << j))
            chosen.pop()
            graph[i].remove(j)
            graph[j].remove(i)
        if 0 < i < n - 1:
            dfs(i + 1, rest)

    dfs(0, (1 << n) - 1)
    return dict(n=n, modulus=modulus, min_extra_bivalent=None if best is None else n-2*len(best),
                chords=best, spectrum=best_menu, checked_improving_leaves=leaves)


def check_saved(record):
    if record["chords"] is None:
        return
    n = record["n"]
    edges = {(i, i + 1) for i in range(n - 1)} | {tuple(edge) for edge in record["chords"]}
    neighbors = [{w for w in range(n) if tuple(sorted((v, w))) in edges} for v in range(n)]
    assert len(neighbors[0]) == len(neighbors[-1]) == 2
    assert all(len(ns) in (2, 3) for ns in neighbors)
    assert sum(len(ns) == 2 for ns in neighbors) - 2 == record["min_extra_bivalent"]
    assert all(len(neighbors[u] & neighbors[v]) <= 1 for u in range(n) for v in range(u))
    # Independent recursive traversal keyed by the explicit path, not a bit mask.
    def alternatives(path):
        if path[-1] == n - 1:
            yield len(path) - 1
        else:
            for nxt in neighbors[path[-1]].difference(path):
                yield from alternatives(path + (nxt,))
    lengths = sorted(set(alternatives((0,))))
    assert lengths == record["spectrum"]
    assert len({x % record["modulus"] for x in lengths}) == 1
    assert n <= 19 * record["min_extra_bivalent"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-order", type=int, default=24)
    parser.add_argument("--moduli", type=int, nargs="+", default=[3, 4])
    args = parser.parse_args()
    for modulus in args.moduli:
        for n in range(5, args.max_order + 1):
            result = example(n, modulus)
            check_saved(result)
            print(json.dumps(result), flush=True)
