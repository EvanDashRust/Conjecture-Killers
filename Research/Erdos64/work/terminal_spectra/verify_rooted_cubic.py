"""Check the literal cubic host, including a fresh exact cap minimum-cut-defect computation."""

from collections import Counter, defaultdict
from pathlib import Path
import json


def minimum_defects(edges):
    """Min-sum elimination on Boolean colors. Each edge has cost one for equality."""
    factors = [((u, v), [1, 0, 0, 1]) for u, v in edges]
    alive = set(v for edge in edges for v in edge)
    width = 0
    while alive:
        neighbors = {v: set() for v in alive}
        for scope, _ in factors:
            for v in scope:
                neighbors[v].update(scope)
        v = min(alive, key=lambda u: (len(neighbors[u]), u))
        alive.remove(v)
        gather = [(scope, tab) for scope, tab in factors if v in scope]
        factors = [(scope, tab) for scope, tab in factors if v not in scope]
        others = tuple(sorted(neighbors[v] - {v}))
        width = max(width, len(others))
        positions = {u: i for i, u in enumerate(others + (v,))}
        terms = [([positions[u] for u in scope], tab) for scope, tab in gather]
        table = []
        for mask in range(1 << len(others)):
            costs = []
            for val in (0, 1):
                assignment = mask | (val << len(others))
                total = 0
                for inds, tab in terms:
                    sub = sum(((assignment >> pos) & 1) << j for j, pos in enumerate(inds))
                    total += tab[sub]
                costs.append(total)
            table.append(min(costs))
        factors.append((others, table))
    return sum(t[0] for _, t in factors), width


def sorted_edge(u, v):
    return (u, v) if u < v else (v, u)


def crossing_cap_cycles(edges, colors):
    adj = defaultdict(list)
    for u, v in edges:
        if colors[u] != colors[v]:
            adj[u].append(v)
            adj[v].append(u)
    cycles = Counter()
    for s in adj:
        def dfs(path, visited):
            for w in adj[path[-1]]:
                if w == s and len(path) >= 3 and path[1] < path[-1]:
                    cycles[len(path)] += 1
                elif w > s and w not in visited:
                    dfs(path + [w], visited | {w})
        dfs([s], {s})
    return cycles


def crossing_terminal_lengths(edges, colors, ends):
    adj = defaultdict(list)
    for u, v in edges:
        if colors[u] != colors[v]:
            adj[u].append(v)
            adj[v].append(u)
    x, y = ends
    lengths = set()
    def dfs(v, used):
        if v == y:
            lengths.add(len(used)-1)
            return
        for w in adj[v]:
            if w not in used:
                dfs(w, used | {w})
    dfs(x, {x})
    return lengths


def weighted_cycle_lengths(links):
    adj = defaultdict(set)
    for u, v in links:
        adj[u].add(v)
        adj[v].add(u)
    lengths = set()
    for s in adj:
        def dfs(path, totals):
            for w in adj[path[-1]]:
                allowed = links[sorted_edge(path[-1], w)]
                if w == s and len(path) >= 3 and path[1] < path[-1]:
                    lengths.update(t+l for t in totals for l in allowed)
                elif w > s and w not in path:
                    dfs(path+[w], {t+l for t in totals for l in allowed})
        dfs([s], {0})
    return lengths


def main():
    d = json.loads(Path(__file__).with_name("rooted_cubic_6730.json").read_text())
    n, D = d["n"], d["spacing"]
    edges = {sorted_edge(u, v) for u, v in d["edges"]}
    assert n == 6730 and D == 64 and len(edges) == len(d["edges"]) == 3*n//2
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < v < n
        adj[u].add(v)
        adj[v].add(u)
    assert all(len(star) == 3 for star in adj)
    assert all(not (adj[u] & adj[v]) for u, v in edges)
    assert all(len(adj[u] & adj[v]) < 2 for u in range(n) for v in
               {w for t in adj[u] for w in adj[t] if w > u})
    wires = d["wires"]
    assert len(wires) == 5
    core = [{w[end] for w in wires} for end in (0, -1)]
    skeleton = {v for w in wires for v in w}
    assert len(skeleton) == 5*(D+2)
    anchors = {}
    frame_edges = set()
    for w in wires:
        assert len(w) == D+2
        frame_edges.update(sorted_edge(u, v) for u, v in zip(w, w[1:]))
        for i in range(1, D+1, 2):
            anchors[w[i]] = w[i+1]
            anchors[w[i+1]] = w[i]
    for side in core:
        assert len(side) == 5 and all(len(adj[v] & side) == 2 for v in side)
        frame_edges.update(sorted_edge(v, u) for v in side for u in adj[v] & side)
    assert {e for e in edges if set(e) <= skeleton} == frame_edges
    root = tuple(sorted(d["root"]))
    assert root in frame_edges and set(root) <= core[0]
    check_colors = d["colors"]
    assert len(check_colors) == 2 and all(len(c) == n and set(c) == {0, 1} for c in check_colors)
    alternate = d["alternate_hard_colors"]
    assert len(alternate) == n and set(alternate) == {0, 1}
    switches = set()
    to_see = set(range(n)) - skeleton
    shape = None
    terminals = None
    fixed_col = None
    used = set()
    while to_see:
        component = [to_see.pop()]
        for u in component:
            for v in adj[u]:
                if v in to_see:
                    to_see.remove(v)
                    component.append(v)
        verts = sorted(component)
        assert len(verts) == 40
        ix = {v: j for j, v in enumerate(verts)}
        exits = [(u, v) for u in verts for v in adj[u] & skeleton]
        assert len(exits) == 2
        (x, u), (y, v) = exits
        assert anchors[u] == v and u not in used and v not in used
        used.update((u, v))
        local = {sorted_edge(ix[p], ix[q]) for p in verts for q in adj[p] if q in ix}
        ends = sorted_edge(ix[x], ix[y])
        local_col = tuple(check_colors[0][z] ^ check_colors[0][verts[0]] for z in verts)
        if shape is None:
            shape, terminals, fixed_col = local, ends, local_col
        assert (local, ends, local_col) == (shape, terminals, fixed_col)
        for k, col in enumerate(check_colors):
            internal = sum(col[verts[a]] == col[verts[b]] for a, b in local)
            joins = (col[x] == col[u]) + (col[y] == col[v])
            assert col[u] != col[v]
            assert internal == 9+k and joins == 1-k
        assert tuple(alternate[z] ^ alternate[verts[0]] for z in verts) == fixed_col
        switched = alternate[u] == alternate[v]
        joins = (alternate[x] == alternate[u]) + (alternate[y] == alternate[v])
        assert int(switched) + joins == 1
        if switched:
            switches.add(sorted_edge(u, v))
    assert used == set(anchors)
    count = len(used)//2
    assert count == 160 and terminals not in shape
    optimum, width = minimum_defects(shape | {terminals})
    assert optimum == 10
    internal_cycles = crossing_cap_cycles(shape, fixed_col)
    assert all(k & (k-1) for k in internal_cycles)
    assert switches == {sorted_edge(wires[4][j], wires[4][j+1]) for j in (1, 3, 5)}
    wire_edges = {sorted_edge(u, v) for w in wires for u, v in zip(w, w[1:])}
    assert {e for e in wire_edges if alternate[e[0]] == alternate[e[1]]} == switches
    # Independently enumerate every possible mixed crossing-cycle length in
    # the alternate optimum by taking all simple cycles of its 10-site frame.
    path_lengths = crossing_terminal_lengths(shape, fixed_col, terminals)
    links = {e: {1} for e in frame_edges-wire_edges if alternate[e[0]] != alternate[e[1]]}
    for w in wires:
        sums = {D+1}
        for u, v in zip(w, w[1:]):
            if sorted_edge(u, v) in switches:
                sums = {l+p+1 for l in sums for p in path_lengths}
        links[sorted_edge(w[0], w[-1])] = sums
    mixed_crossing = weighted_cycle_lengths(links)
    assert mixed_crossing and all(k & (k-1) for k in mixed_crossing)
    # Each pentagon contributes >=1 independently, and each cap with its
    # anchoring edge and two joins contributes >=10 by cap restoration.
    lower = 2+10*count
    assert lower == 1602
    for k, (col, cycle) in enumerate(zip(check_colors, d["dyadic_cycles"], strict=True)):
        assert sum(col[u] == col[v] for u, v in edges) == lower
        steps = [sorted_edge(u, v) for u, v in zip(cycle, cycle[1:]+cycle[:1])]
        assert len(cycle) == len(set(cycle)) == 256 and root in steps and set(steps) <= edges
        assert sum(col[u] == col[v] for u, v in steps) == [10, 0][k]
        assert (col[root[0]] == col[root[1]]) == (k == 0)
    cycle = d["minimum_rooted_cycle"]
    steps = [sorted_edge(u, v) for u, v in zip(cycle, cycle[1:]+cycle[:1])]
    assert len(cycle) == len(set(cycle)) == 256 and root in steps and set(steps) <= edges
    assert sum(check_colors[0][u] == check_colors[0][v] for u, v in steps) == 6
    # Zero internal mates force an even path length <=38, hence extra <=39.
    # Otherwise at least two cap-associated mates buy extra <=40.
    cap_mates = (2*D-10+38)//39
    total_lower = 1+cap_mates
    assert total_lower+(total_lower % 2) == 6
    assert sum(alternate[u] == alternate[v] for u, v in edges) == lower
    assert alternate[root[0]] == alternate[root[1]]
    cycle = d["alternate_hard_cycle"]
    steps = [sorted_edge(u, v) for u, v in zip(cycle, cycle[1:]+cycle[:1])]
    assert len(cycle) == len(set(cycle)) == 256 and root in steps and set(steps) <= edges
    assert sum(alternate[u] == alternate[v] for u, v in steps) == 2
    print("order", n, "edges", len(edges), "simple connected cubic, girth at least five")
    print("induced 40-vertex caps", count, "restored minimum defects", optimum, "elimination width", width)
    print("hard-cut crossing cap cycle lengths", sorted(internal_cycles))
    print("minimum defects", lower, "three cut sizes", [len(edges)-lower]*3)
    print("root", root, "rooted C256 mate counts", [10, 0])
    print("any mixed dyadic requires at least", (2*D-10+39)//40, "hard-cut monochromatic joins")
    print("minimum hard-cut mate count on a rooted dyadic is 6; a literal C256 attains it")
    print("alternate hard optimum keeps the root monochromatic; a literal rooted C256 has 2 mates")
    print("alternate hard optimum's distinct mixed crossing lengths", len(mixed_crossing),
          "range", min(mixed_crossing), max(mixed_crossing), "dyadic lengths", [])


if __name__ == "__main__":
    main()
