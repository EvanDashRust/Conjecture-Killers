"""Exact ear extension on a dyadic-free block with a specified edge 0--b.

The starting simple cycle contains that edge and a longest alternative 0--b
path of b edges. The marked endpoints may have arbitrary degrees >=2. All
other sites require degree >=3. Print every surviving branch when present.
"""
import json
import argparse
from collections import Counter

from sparse_menu_ears import add_ear, is_dyadic, path_lengths


def check(b, depth_limit=7, marked=True):
    graph = tuple(0 for _ in range(b + 1))
    for i in range(b):
        graph = add_ear(graph, i, i + 1, 1)
    if marked:
        graph = add_ear(graph, 0, b, 1)
    stats = Counter()
    live = []

    def visit(adj, history):
        stats["nodes"] += 1
        best = None
        for u in range(len(adj)):
            minimum_degree = 2 if u in (0, b) else 3
            if adj[u].bit_count() >= minimum_degree:
                continue
            options = []
            for v in range(len(adj)):
                if v == u:
                    continue
                old_lengths = path_lengths(adj, u, v)
                for length in range(1, b + 1):
                    if length == 1 and adj[u] & (1 << v):
                        continue
                    if any(is_dyadic(length + c) for c in old_lengths):
                        continue
                    nxt = add_ear(adj, u, v, length)
                    if max(path_lengths(nxt, 0, b)) <= b:
                        options.append((u, v, length))
            if best is None or len(options) < len(best):
                best = options
            if not best:
                break
        if best == []:
            stats["closed"] += 1
        elif best is None or len(history) == depth_limit:
            live.append(history)
        else:
            for ear in best:
                visit(add_ear(adj, *ear), history + [ear])

    if marked and is_dyadic(b + 1):
        stats["dyadic_start"] = 1
    else:
        visit(graph, [])
    return dict(longest=b, **stats, live=live)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--arbitrary-ports", action="store_true")
    parser.add_argument("--max-longest", type=int, default=6)
    args = parser.parse_args()
    for longest in range(2, args.max_longest + 1):
        print(json.dumps(check(longest, marked=not args.arbitrary_ports)),
              flush=True)
