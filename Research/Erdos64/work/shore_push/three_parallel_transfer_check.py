"""Exact graph-level replay of ThreeParallelHubComparison.md on four palettes.

All graphs are simple undirected. In every local piece the names s,t,x are
0,1,2. Output vertices are numbered by the construction order below.
An A+A example records two local terminal paths, each of which also occurs
in a real slot. Every other example records a simple cycle in the full host.
"""

import argparse
from collections import Counter
from itertools import combinations, permutations, product
import json
from pathlib import Path


CORE = [(0, 3), (0, 4), (1, 3), (1, 4), (3, 4)]
PIECES = {
    "odd_transit": [(0, 3), (3, 4), (4, 1), (2, 3), (2, 4)],
    "archived_FANTO": [(1, 3), (2, 4), (3, 4), (0, 5), (1, 5),
                       (3, 5), (0, 6), (2, 6), (4, 6)],
    "one_hub_neighbor": CORE + [(0, 2)],
    "two_hub_neighbors": CORE + [(0, 2), (1, 2)],
}


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        assert a != b and 0 <= a < n and 0 <= b < n
        adj[a].add(b)
        adj[b].add(a)
    assert all(v in adj[u] for v in range(n) for u in adj[v])
    return adj


def paths(adj, a, b, banned=()):
    def visit(path):
        if path[-1] == b:
            yield tuple(path)
            return
        for other in sorted(adj[path[-1]].difference(path, banned)):
            yield from visit(path + [other])
    yield from visit([a])


def canonical(cycle):
    pivot = cycle.index(min(cycle))
    seq = tuple(cycle[pivot:]) + tuple(cycle[:pivot])
    return min(seq, (seq[0],) + seq[:0:-1])


def verify_path(adj, path):
    assert len(set(path)) == len(path)
    assert all(b in adj[a] for a, b in zip(path, path[1:]))


def verify_cycle(adj, cycle):
    verify_path(adj, cycle)
    assert len(cycle) >= 3 and cycle[0] in adj[cycle[-1]]


def dyadic(k):
    return k >= 4 and k & (k - 1) == 0


def dfs_dyadics(adj):
    """Independent of the piece boundaries and of the transfer decoder."""
    answer = set()
    for root in range(len(adj)):
        stack = [(root,)]
        while stack:
            path = stack.pop()
            for v in adj[path[-1]]:
                if v == root and dyadic(len(path)) and path[1] < path[-1]:
                    answer.add(path)
                elif v > root and v not in path:
                    stack.append(path + (v,))
    return answer


def put_copy(maps, edges, local_edges, poles, next_id, ordinary):
    mapping = tuple(poles) + tuple(range(next_id, next_id + ordinary))
    maps.append(mapping)
    edges.extend((mapping[a], mapping[b]) for a, b in local_edges)
    return next_id + ordinary


def comparison(local_edges, ordinary):
    # Only a direct pole-hub edge can be coalesced in the raw three-copy graph.
    x_neighbors = {b if a == 2 else a for a, b in local_edges if 2 in (a, b)}
    raw_degree = sum(1 if u < 2 else 3 for u in x_neighbors)
    blocks = (3 + raw_degree - 1) // raw_degree
    edges, maps = [], []
    next_id = 1
    for _ in range(blocks):
        poles = (next_id, next_id + 1, 0)
        next_id += 2
        for _ in range(3):
            next_id = put_copy(maps, edges, local_edges, poles, next_id, ordinary)
    adj = graph(next_id, edges)
    assert len(adj[0]) == blocks * raw_degree and min(map(len, adj)) >= 3
    return adj, maps, blocks, len(edges) - sum(map(len, adj)) // 2


def physical_host(local_edges, ordinary):
    # The degree-four logical graph is C_11 with all distance-two edges added.
    # Edges (1,2), (1,3), (3,2) give the middle and flanks. The far ends coincide.
    logical = sorted((u, v) for u, v in combinations(range(1, 12), 2)
                     if min(v - u, 11 - (v - u)) in (1, 2))
    edges, maps, selected = [], [], {}
    next_id = 12
    for u, v in logical:
        if (u, v) == (2, 3):
            u, v = v, u
        next_id = put_copy(maps, edges, local_edges, (u, v, 0), next_id, ordinary)
        selected[u, v] = maps[-1]
    adj = graph(next_id, edges)
    assert min(map(len, adj)) >= 3 and len(adj) > 9 * (3 + ordinary)
    return adj, (selected[1, 2], selected[1, 3], selected[3, 2])


def by_ports(local_adj, maps):
    """Second complete count: list paths between consecutive named sites."""
    answer = set()
    local_cycles = []
    for n in range(4, len(local_adj) + 1):
        if dyadic(n):
            for seq in permutations(range(len(local_adj)), n):
                if len(set(seq) & {0, 1, 2}) <= 1 and seq == canonical(seq):
                    if all(b in local_adj[a] for a, b in zip(seq, seq[1:] + seq[:1])):
                        local_cycles.append(seq)
    for row in maps:
        for seq in local_cycles:
            answer.add(canonical(tuple(row[v] for v in seq)))
    # Wedge summands meet only at x. Each simple cycle lies in one summand.
    for start in range(0, len(maps), 3):
        block = maps[start:start + 3]
        for named in [(0, 1), (0, 2), (1, 2), (0, 1, 2)]:
            menus = []
            for a, b in zip(named, named[1:] + named[:1]):
                local = list(paths(local_adj, a, b, {0, 1, 2} - {a, b}))
                menus.append({tuple(row[v] for v in path) for row in block for path in local})
            for selected in product(*menus):
                seq = tuple(v for segment in selected for v in segment[:-1])
                if dyadic(len(seq)) and len(set(seq)) == len(seq):
                    answer.add(canonical(seq))
    return answer


def around(cycle, start):
    i = cycle.index(start)
    return cycle[i:] + cycle[:i] + (start,)


def local_path(path, maps):
    # A merged direct edge is present in multiple copies, with the same labels.
    for row in maps:
        if all(v in row for v in path):
            return tuple(row.index(v) for v in path)
    raise AssertionError("segment crosses a piece boundary")


def decoder(cycle, maps, target, host, local_adj):
    block = next(maps[i:i + 3] for i in range(0, len(maps), 3)
                 if all(any(v in r for r in maps[i:i + 3]) for v in cycle))
    s, t, hub = block[0][:3]
    mid, at_s, at_t = target
    if hub not in cycle and all(p in cycle for p in (s, t)):
        if not any(set(cycle) <= set(r) for r in block):
            turn = around(cycle, s)
            h = turn.index(t)
            terms = [local_path(turn[:h + 1], block), local_path(turn[h:][::-1], block)]
            for part, actual_copy in zip(terms, (mid, at_s)):
                verify_path(local_adj, part)
                assert part[0] == 0 and part[-1] == 1 and 2 not in part
                verify_path(host, tuple(actual_copy[v] for v in part))
            assert sum(len(part) - 1 for part in terms) == len(cycle)
            return "A+A", terms
    if hub not in cycle or not ({s, t} & set(cycle)):
        path = local_path(cycle, block)
        lifted = tuple(mid[v] for v in path)
        label = "local"
    else:
        walk = around(cycle, hub)
        cuts = [i for i, v in enumerate(walk) if v in (s, t)]
        first, last = cuts[0], cuts[-1]
        a = local_path(walk[:first + 1], block)
        b = local_path(walk[last:], block)
        if first == last:
            flank = at_s if walk[first] == s else at_t
            lifted = tuple(mid[v] for v in a[:-1]) + tuple(flank[v] for v in b[:-1])
            label = "one pole"
        else:
            assert len(cuts) == 2
            f1, f2 = (at_s, at_t) if walk[first] == s else (at_t, at_s)
            transit = local_path(walk[first:last + 1], block)
            lifted = (tuple(f1[v] for v in a[:-1]) + tuple(mid[v] for v in transit[:-1])
                      + tuple(f2[v] for v in b[:-1]))
            label = "both poles"
    verify_cycle(host, lifted)
    assert len(cycle) == len(lifted)
    return label, lifted


def audit_piece(edges):
    n = 1 + max(max(e) for e in edges)
    local = graph(n, edges)
    assert 1 not in local[0] and all(len(local[v]) >= 3 for v in range(3, n))
    menu = sorted({len(p) - 1 for p in paths(local, 0, 1, {2})})
    assert menu and local[2]
    comp, maps, blocks, coalescences = comparison(edges, n - 3)
    host, target = physical_host(edges, n - 3)
    found = dfs_dyadics(comp)
    assert found and found == by_ports(local, maps)
    counts, examples = Counter(), {}
    for cycle in sorted(found):
        kind, witness = decoder(cycle, maps, target, host, local)
        if kind == "A+A":
            assert all(len(p) - 1 in menu for p in witness)
        key = f"{len(cycle)} {kind}"
        counts[key] += 1
        examples.setdefault(key, {"comparison_cycle": cycle, "witness": witness})
    return {"transit_menu": menu, "comparison_order": len(comp), "wedge_summands": blocks,
            "merged_edges": coalescences, "comparison_min_degree": min(map(len, comp)),
            "physical_order": len(host), "physical_min_degree": min(map(len, host)),
            "tested_lengths": [1 << i for i in range(2, len(comp).bit_length())],
            "comparison_dyadics": dict(sorted(counts.items())), "examples": examples}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path, help="compare against saved JSON")
    args = parser.parse_args()
    output = json.dumps({k: audit_piece(v) for k, v in PIECES.items()}, indent=2) + "\n"
    if args.check:
        assert args.check.read_text(encoding="utf-8") == output
        print(f"Verified {len(PIECES)} palettes, all comparison cycles and their witnesses.")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
