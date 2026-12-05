"""Exact bounded-interface path packing transfer for rotating binary displays."""

from functools import lru_cache
from itertools import combinations, product


def normalize(paths):
    return tuple(sorted(tuple(sorted(pair)) for pair in paths))


def gates(split):
    return tuple((layer, arm) for layer in range(3) for arm in range(1 + (layer == split)))


def leaf():
    sites = gates(None)
    states = {normalize([pair]): (1, 1) for pair in combinations(sites, 2)}
    states[()] = (0, 0)
    return states


def one_layer(layer, older_split, younger_split):
    # Terminal names are (0=exterior/1=left/2=right, layer, arm).
    p = (0, layer, 0)
    a = (1, layer, 0)
    b = (2, layer, 0)
    if layer == older_split:
        return [(p, a), ((0, layer, 1), b)]
    if layer == younger_split:
        x, y, z = ("x", layer), ("y", layer), ("z", layer)
        return [(p, x), (x, y), (x, z), (y, a), (y, b),
                (z, (1, layer, 1)), (z, (2, layer, 1))]
    c = ("c", layer)
    return [(c, p), (c, a), (c, b)]


@lru_cache(None)
def socket_matching(older, younger, used):
    # In each of the (at most four) tiny piece-trees, the even-terminal
    # T-join is unique. It is a union of vertex-disjoint terminal paths.
    used = set(used)
    edges = []
    for layer in range(3):
        edges.extend(one_layer(layer, older, younger))
    graph = {}
    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    seen = set()
    chosen = []

    def visit(v):
        seen.add(v)
        pending = [v] if v in used else []
        for w in graph[v]:
            if w not in seen:
                end = visit(w)
                if end is not None:
                    pending.append(end)
        if len(pending) == 2:
            chosen.append(tuple(pending))
            return None
        assert len(pending) <= 1, "start the forest recursion at a leaf"
        return pending[0] if pending else None

    for v in sorted((v for v in graph if len(graph[v]) == 1)):
        if v not in seen and visit(v) is not None:
            return None
    return tuple(chosen)


@lru_cache(None)
def transitions(older, younger, first, second, outside=0):
    # With outside=1 the left child is the boundary and the two fillings
    # are the parent's exterior and the right child, respectively.
    inside = tuple(i for i in range(3) if i != outside)
    boundary_tag = older if outside == 0 else younger
    interiors = [(tuple((side, *foot) for foot in pair))
                 for side, state in zip(inside, (first, second)) for pair in state]
    inner_used = {v for p in interiors for v in p}
    result = []
    for size in range(0, len(gates(boundary_tag)) + 1, 2):
        for boundary in combinations(gates(boundary_tag), size):
            outer = {(outside, *v) for v in boundary}
            local = socket_matching(older, younger, tuple(sorted(inner_used | outer)))
            if local is None:
                continue
            connections = {}
            for a, b in [*interiors, *local]:
                connections.setdefault(a, []).append(b)
                connections.setdefault(b, []).append(a)
            seen = set()
            pairs = []
            cycles = 0
            for v in connections:
                if v in seen:
                    continue
                pending = [v]
                ends = []
                seen.add(v)
                while pending:
                    w = pending.pop()
                    if w in outer:
                        ends.append(w[1:])
                    for x in connections[w]:
                        if x not in seen:
                            seen.add(x)
                            pending.append(x)
                if len(ends) == 2:
                    pairs.append(ends)
                else:
                    assert not ends
                    cycles += 1
            if cycles == 0:
                result.append(normalize(pairs))
            elif cycles == 1 and not pairs:
                result.append("closed")
    return tuple(result)


def advance(older, younger, old, top=False):
    out = {}
    for (first, a), (second, b) in product(old.items(), repeat=2):
        for state in transitions(older, younger, first, second):
            if (state == "closed") != top:
                continue
            lo, hi = a[0] + b[0], a[1] + b[1]
            if state in out:
                lo, hi = min(lo, out[state][0]), max(hi, out[state][1])
            out[state] = lo, hi
    return out


def host(h):
    table = leaf()
    worst = 0
    profiles = []
    for r in range(1, h):
        depth = h - r
        older = depth % 3
        younger = (depth + 1) % 3 if r > 1 else None
        table = advance(older, younger, table)
        full = [lo for lo, hi in table.values() if hi == 2**r]
        worst = max(worst, max(full, default=0))
        profiles.append((len(table), len(full), max(full, default=0)))
    root = advance(None, 1, table, top=True)
    return root["closed"], worst, profiles


if __name__ == "__main__":
    for h in range(2, 31):
        (lo, hi), cost, history = host(h)
        print(f"h={h}, star range [{lo},{hi}] of {2**h}, "
              f"largest minimum for a spanning open state={cost}, "
              f"top 3 profiles={history[-3:]}")
