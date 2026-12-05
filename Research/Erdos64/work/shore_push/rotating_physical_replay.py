"""Independent physical DFS for the small four-socket transfer seeds."""

from itertools import combinations
from rotating_level_agreement_check import address
from rotating_level_transits import advance, leaf, normalize, transitions


def actual_region(height, depth, reverse=False):
    n = 2 ** (height - depth)
    labels = list(range(n, 2**height)) if reverse else list(range(n))
    graph = {}
    boundary = []

    def edge(a, b):
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set()).add(a)

    for layer in range(3):
        split = 0 < depth < height and depth % 3 == layer
        rank = depth + int(split)
        for arm in range(1 + split):
            idx = arm * n // 2
            root = address(idx, height, layer)[:rank]
            tip = ("boundary", layer, arm)
            boundary.append(tip)
            edge(tip, (layer, root[:-1] if reverse else root))
        for lab in labels:
            word = address(lab, height, layer)
            for j in range(1 if reverse else rank + 1, height + 1):
                edge((layer, word[:j-1]), (layer, word[:j]))
            edge((layer, word), ("star", lab))
    return graph, sorted(boundary), len(labels)


def true_states(graph, boundary):
    routes = {}
    result = {(): {0}}
    for a, b in combinations(boundary, 2):
        masks = []

        def visit(v, seen, mask):
            if v == b:
                masks.append((seen, mask))
                return
            for w in graph[v] - seen:
                if w in boundary and w != b:
                    continue
                visit(w, seen | {w}, mask | (1 << w[1] if w[0] == "star" else 0))

        visit(a, {a}, 0)
        routes[a, b] = masks
        if masks:
            result[normalize([(a[1:], b[1:])])] = {mask for _, mask in masks}
    for pair, other in combinations(routes, 2):
        if len(set(pair + other)) != 4:
            continue
        state = normalize([tuple(v[1:] for v in e) for e in (pair, other)])
        for seen, mask in routes[pair]:
            for seen2, mask2 in routes[other]:
                if not seen & seen2:
                    result.setdefault(state, set()).add(mask | mask2)
    return result


def all_cycles(graph):
    hits = set()
    for a in [x for x in graph if x[0] == "star"]:
        def visit(v, seen, mask):
            for w in graph[v]:
                if w == a and len(seen) >= 3:
                    hits.add(mask)
                elif w not in seen and len(graph[w]) >= 2:
                    if w[0] == "star" and w[1] < a[1]:
                        continue
                    visit(w, seen | {w}, mask | (1 << w[1] if w[0] == "star" else 0))
        visit(a, {a}, 1 << a[1])
    return hits


def check():
    for h in range(2, 6):
        table = leaf()
        for r in range(1, min(h, 3)):
            depth = h - r
            table = advance(depth % 3, (depth + 1) % 3 if r > 1 else None, table)
            g, tips, n = actual_region(h, depth)
            truth = true_states(g, tips)
            extrema = {s: (min(m.bit_count() for m in vals), max(m.bit_count() for m in vals))
                       for s, vals in truth.items()}
            assert extrema == table, (h, depth, extrema, table)
            print(f"physical open region height {h}, depth {depth}, {n} stars, {len(truth)} states")
    for h in (2, 3):
        g, _, n = actual_region(h, 0)
        covered = all_cycles(g)
        assert covered == {m for m in range(1 << n) if m.bit_count() >= 2}
        print(f"physical closed host height {h}, {n} stars, {len(covered)} distinct active subsets")
    for h in (2, 3):
        down = {h: leaf()}
        for a in reversed(range(1, h)):
            down[a] = advance(a % 3, (a + 1) % 3 if a + 1 < h else None, down[a+1])
        up = {(): (0, 0)}
        for depth in (1, 2):
            a = (depth - 1) % 3 if depth > 1 else None
            b = depth % 3 if depth < h else None
            new = {}
            for outer, (low, high) in up.items():
                for sibling, (lo, hi) in down[depth].items():
                    for state in transitions(a, b, outer, sibling, outside=1):
                        if state == "closed":
                            continue
                        left, right = new.get(state, (100, 0))
                        new[state] = min(left, low + lo), max(right, high + hi)
            up = new
            g, tips, n = actual_region(h, depth, reverse=True)
            raw = true_states(g, tips)
            extrema = {s: (min(m.bit_count() for m in vals), max(m.bit_count() for m in vals))
                       for s, vals in raw.items()}
            assert up == extrema, (h, depth, up, extrema)
            print(f"physical complementary region height {h}, depth {depth}, {n} stars, {len(raw)} states")


if __name__ == "__main__":
    check()
