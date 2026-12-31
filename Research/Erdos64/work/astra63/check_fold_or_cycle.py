"""Independent small-row replay and finite depth-first pruning checks."""
from collections import Counter
from pathlib import Path
import networkx as nx

def is_power(n):
    return n >= 4 and n.bit_count() == 1

def forbidden(g, u, v):
    return any(is_power(len(p) + 1) for p in nx.all_simple_paths(g, u, v))

def solve(c):
    counts = Counter()

    def visit(g, marks, exception, depth):
        n = len(g)
        counts["states"] += 1
        counts["depth"] = max(counts["depth"], depth)
        counts["order"] = max(counts["order"], n)
        if any(forbidden(g, u, v) for u in marks for v in marks if u < v):
            counts["cut"] += 1
            return
        frozen = set(marks) | {exception}
        possible = []
        for u in reversed(range(n)):
            if g.degree[u] != 2 or u in frozen:
                continue
            ok = not any(forbidden(g, u, v) for v in marks)
            ears = []
            for v in range(n):
                if v == u or v in frozen:
                    continue
                paths = set(len(p)-1 for p in nx.all_simple_paths(g, u, v))
                for t in range(1, c//2+1):
                    if all(3 <= i+t <= c and not is_power(i+t) for i in paths):
                        ears.append((v, t))
            possible.append((int(ok) + int(exception is None) + len(ears), u, ok, ears))
        assert possible
        score, u, ok, ears = min(possible, key=lambda z: z[0])
        if score == 0:
            counts["leaf"] += 1
        if ok:
            visit(g, marks | {u}, exception, depth + 1)
        if exception is None:
            visit(g, marks, u, depth + 1)
        for v, t in ears:
            h = g.copy()
            nx.add_path(h, [u] + list(range(n, n+t-1)) + [v])
            assert nx.is_biconnected(h)
            counts["ears"] += 1
            visit(h, marks, exception, depth + 1)

    visit(nx.cycle_graph(c), set(), None, 0)
    return [c] + [counts[k] for k in ("states", "ears", "cut", "leaf", "depth", "order")]

def prune(g, root):
    # Include a protected set of up to three incidences at each retained site.
    tree = nx.dfs_tree(g, root)
    chosen = {root}
    changed = True
    while changed:
        size = len(chosen)
        for v in list(chosen):
            for u in list(g[v])[:3]:
                chosen.add(u)
                chosen.update(nx.ancestors(tree, u))
        changed = len(chosen) > size
    G = g.subgraph(chosen)
    assert nx.is_connected(G)
    for v in chosen:
        assert G.degree[v] >= min(3, g.degree[v])
        assert len(set(tree.successors(v)) & chosen) <= 3 * (1 + len(nx.ancestors(tree, v)))
    return len(chosen) < len(g)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    receipt = Path(__file__).with_name("check_marked_circumference.txt")
    for line in receipt.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        parts = line.split()
        row = list(map(int, parts[:-1]))
        assert parts[-1] == "CLOSED"
        if row[0] <= 9:
            assert row == solve(row[0])
            print("Exact small-row match", row[0], "nodes", row[1])
    total = changed = 0
    for g in nx.graph_atlas_g():
        if len(g) >= 2 and nx.is_connected(g):
            for root in g:
                changed += prune(g, root)
                total += 1
    print("Depth-first pruning controls", total, "nontrivial", changed)
