"""Replay the ear exclusions and cross-check the explicit seam graph by its cycle space."""

from collections import Counter
import json
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent


def check_cycle_space(data):
    edges = data["edges"]
    n = data["order"]
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        assert 0 <= u < v < n and all(w != v for w, _ in adj[u])
        adj[u].append((v, i))
        adj[v].append((u, i))
    # Tree paths from a root form fundamental cycles with the non-tree edges.
    codes = {0: 0}
    tree_edges = set()
    stack = [0]
    while stack:
        u = stack.pop()
        for v, i in adj[u]:
            if v not in codes:
                codes[v] = codes[u] ^ (1 << i)
                tree_edges.add(i)
                stack.append(v)
    assert len(codes) == n
    basis = [codes[u] ^ codes[v] ^ (1 << i) for i, (u, v) in enumerate(edges)
             if i not in tree_edges]
    space = [0]
    for vector in basis:
        space += [mask ^ vector for mask in space]
    assert len(space) == len(set(space)) == 2**(len(edges) - n + 1)
    counts = Counter()
    for mask in space[1:]:
        chosen = [set() for _ in range(n)]
        for i, (u, v) in enumerate(edges):
            if mask & (1 << i):
                chosen[u].add(v)
                chosen[v].add(u)
        support = {v for v in range(n) if chosen[v]}
        if any(len(chosen[v]) != 2 for v in support):
            continue
        root = min(support)
        seen = {root}
        stack = [root]
        while stack:
            for v in chosen[stack.pop()] - seen:
                seen.add(v)
                stack.append(v)
        if seen == support:
            counts[len(support)] += 1
    assert counts == {int(k): v for k, v in data["cycle_counts"].items()}
    assert not set(counts).intersection(2**k for k in range(2, n.bit_length()))
    return len(space), sum(counts.values())


def main():
    runs = json.loads((HERE / "sparse_menu_ears_literal.json").read_text())
    complete = set()
    for expected in runs:
        mode = expected["mode"]
        flags = [] if mode == "two-exact" else [mode]
        args = [f"--longest={expected['longest']}", f"--depth={expected['depthLimit']}",
                f"--nodes={expected['nodeLimit']}"]
        result = subprocess.check_output(["node", str(HERE / "sparse_menu_ears_literal.js"),
                                          *flags, *args])
        actual = json.loads(result)
        assert actual == expected
        if not any(actual[k] for k in ("saturated", "depthStops", "budgetStops")):
            complete.add((mode, expected["longest"]))
    values = [4, 7, 8, 9, 10, 14]
    assert all((mode, b) in complete for mode in ("--first-leaf", "--one-spare") for b in values)
    primary = json.loads(subprocess.check_output([sys.executable, str(HERE / "sparse_menu_ears.py")]))
    assert primary["counts"] == {"nodes": 61, "contradictions": 38}
    assert primary["first_open"] is None
    data = HERE / "sparse_seam_witness.json"
    subprocess.run([sys.executable, str(HERE / "sparse_seam_witness.py"), "--check", str(data)],
                   check=True)
    space, cycles = check_cycle_space(json.loads(data.read_text()))
    subprocess.run([sys.executable, str(HERE / "three_parallel_transfer_check.py"), "--check",
                    str(HERE / "three_parallel_transfer_check.json")], check=True)
    print(f"Matched {len(runs)} literal run records, including both complete six-length families.")
    print(f"Independent cycle-space audit: {space} edge sets, {cycles} connected simple cycles.")


if __name__ == "__main__":
    main()
