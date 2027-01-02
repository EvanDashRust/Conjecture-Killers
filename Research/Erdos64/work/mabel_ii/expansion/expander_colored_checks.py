"""Finite controls for the sparse-price and prescribed-incidence arguments."""

from collections import Counter, defaultdict
from itertools import combinations
from math import ceil, log
from random import Random

import networkx as nx


X, Y = -1, -2
marker = (Y, X)


def key(a, b):
    return min(a, b), max(a, b)


def perimeter(row):
    return list(zip(row, row[1:] + row[:1]))


def polygon(row):
    return frozenset(key(a, b) for a, b in perimeter(row))


def vertices(edges):
    return {x for e in edges for x in e}


def traces(cycle, W):
    if set(cycle) <= W:
        return [polygon(cycle)]
    i = next(i for i, v in enumerate(cycle) if v not in W)
    row = cycle[i:] + cycle[:i + 1]
    start = 0
    parts = []
    for j in range(1, len(row)):
        if row[j] not in W:
            if j - start > 1:
                part = frozenset(key(a, b) for a, b in
                                 zip(row[start:j], row[start + 1:j + 1]))
                assert len(part) == j - start
                parts.append(part)
            start = j
    return parts


def pivot(value, table):
    while value:
        bit = value.bit_length() - 1
        if bit not in table:
            table[bit] = value
            return True
        value ^= table[bit]
    return False


def cycle_data(G):
    cycles = sorted(nx.simple_cycles(G), key=len)
    ids = {key(u, v): i for i, (u, v) in enumerate(G.edges)}
    pivots, lengths = {}, []
    for cyc in cycles:
        if pivot(sum(1 << ids[e] for e in polygon(cyc)), pivots):
            lengths.append(len(cyc))
    assert len(lengths) == len(G.edges) - len(G) + 1
    return cycles, lengths


def incidence(edges, folded):
    stars = defaultdict(list)
    for edge in sorted(edges):
        for v in folded[edge]:
            stars[v].append(edge)
    return stars


def traverse(edges, ordered, first, folded, initial=None):
    current = first
    walk = [current]
    rest = set(edges)
    stars = incidence(edges, folded)
    while rest:
        choices = [e for e in stars[current] if e in rest]
        if initial is not None:
            assert initial in choices
            edge = initial
            initial = None
        else:
            assert len(choices) == 1
            edge = choices[0]
        ordered.append(edge)
        rest.remove(edge)
        a, b = folded[edge]
        current = b if current == a else a
        walk.append(current)
    return walk


def crossing(edges, folded, W, colors):
    assert marker in edges
    route = []
    sites = traverse(edges - {marker}, route, X, folded)
    assert sites[-1] == Y and len(set(sites)) == len(sites)
    assert set(sites[1:-1]) <= W
    assert colors[route[0]] == X and colors[route[-1]] == Y
    A = next(v for v in route[0] if v not in W)
    B = next(v for v in route[-1] if v not in W)
    real = [A] + sites[1:-1] + [B]
    assert [key(a, b) for a, b in zip(real, real[1:])] == route
    assert A != B or len(route) >= 3
    return A == B


def move(old, part, target, folded, z):
    if marker in part:
        z["direct reset"] += 1
        return part
    assert old & part and target not in old
    if len(part) == 2:
        z["parallel transfer"] += 1
    else:
        z["ordinary transfer"] += 1
    active = set(incidence(old, folded))
    edges = []
    first = min(folded[target])
    row = traverse(part, edges, first, folded, target)
    assert row[0] == row[-1] and len(set(row[:-1])) == len(row) - 1
    before = max(i for i in range(1, len(row)) if row[i] in active)
    after = min(i for i in range(1, len(row)) if row[i] in active)
    assert before != after
    new = set(edges[before:] + edges[:after])
    path = []
    run = traverse(old - {marker}, path, X, folded)
    i, j = sorted((run.index(row[before]), run.index(row[after])))
    ans = frozenset((old - set(path[i:j])) | new)
    assert {target, marker} <= ans and len(ans) <= len(old) + len(part)
    return ans


def run_one(G, W, colors, cycles, basis, rng, stats):
    all_edges = {key(a, b) for a, b in G.edges if a in W or b in W}
    folded = {e: tuple(v if v in W else colors[e] for v in e) for e in all_edges}
    folded[marker] = marker
    assert set(colors.values()) == {X, Y}
    initial = min(((nx.shortest_path(G.subgraph(W),
                                    next(v for v in e if v in W),
                                    next(v for v in f if v in W)), e, f)
                  for e in colors if colors[e] == X
                  for f in colors if colors[f] == Y),
                  key=lambda item: len(item[0]))
    row, e, f = initial
    initial = frozenset({marker, e, f} | {key(a, b) for a, b in zip(row, row[1:])})
    crossing(initial, folded, W, colors)
    witnesses = {e: initial for e in initial if e != marker}
    trace = [(len(c), traces(c, W)) for c in cycles]
    stats["multiple traces"] += sum(len(t) > 1 for _, t in trace)
    while set(witnesses) < all_edges:
        kept = set(witnesses)
        missing = all_edges - kept
        frontier = vertices(kept) & vertices(missing) & W
        assert frontier
        for D in [rng.randrange(2, len(G) + 1), max(basis)]:
            new = {}
            for length, parts in trace:
                if length > D:
                    break
                for p in parts:
                    if not (kept & p and p - kept):
                        continue
                    old = witnesses[min(kept & p)]
                    part = p | {marker} if len(p & set(colors)) == 2 and (
                        len({colors[e] for e in p & set(colors)}) == 2) else p
                    for edge in sorted(p - kept):
                        price = move(old, part, edge, folded, stats)
                        stats["closed real lifts"] += crossing(price, folded, W, colors)
                        assert edge in price and len(price) <= len(old) + D
                        new[edge] = price
            tau = sum(x > D for x in basis)
            labels = vertices(kept) - W
            assert 4 * len(new) >= len(frontier) - len(labels) - 2 * tau
            if not tau:
                assert frontier <= vertices(new)
            stats["rank steps"] += 1
            if new:
                witnesses.update(new)
                break
        else:
            raise AssertionError("stalled with all basis generators")
    stats["incidence cuts"] += 1


def colored():
    rng, out = Random(3009091), Counter()
    for G in nx.graph_atlas_g():
        if not (3 <= len(G) <= 6 and nx.is_biconnected(G)):
            continue
        cycles, basis = cycle_data(G)
        sets = [set(S) for i in range(1, len(G)) for S in combinations(G, i)
                if nx.is_connected(G.subgraph(S))]
        if len(G) == 6:
            sets = rng.sample(sets, min(14, len(sets)))
        for W in sets:
            I = sorted(key(a, b) for a, b in G.edges if (a in W) != (b in W))
            masks = list(range(1, 1 << (len(I) - 1)))
            if len(G) == 6 and len(masks) > 3:
                masks = rng.sample(masks, 3)
            for mask in masks:
                colors = {e: X if (mask >> i) & 1 else Y for i, e in enumerate(I)}
                run_one(G, W, colors, cycles, basis, rng, out)
    print("Actual traces and lifts", dict(out))


def sparse():
    rng, out = Random(2473), Counter()
    for n in range(4, 24):
        for _ in range(25):
            G = nx.random_labeled_tree(n, seed=rng)
            candidates = sorted(nx.non_edges(G))
            rng.shuffle(candidates)
            G.add_edges_from(candidates[:rng.randrange(1, min(len(candidates), 2*n)+1)])
            r = len(G.edges) - len(G) + 1
            H = G.copy()
            H.remove_edges_from(list(nx.bridges(H)))
            H.remove_nodes_from(list(nx.isolates(H)))
            m = len(H.edges)
            for e in list(H.edges):
                a, b = e
                if rng.randrange(3) == 0:
                    n0 = max(H)+1
                    new = [n0 + i for i in range(rng.randint(1, 20))]
                    H.remove_edge(a, b)
                    nx.add_path(H, [a]+new+[b])
            assert len(H.edges) >= m
            assert len(H.edges) - len(H) + nx.number_connected_components(H) == r
            budget = ceil(len(H.edges)/r)
            assert nx.girth(H) <= 20 * budget * log(2*r)
            out["rank girth fixtures"] += 1
    for exponent in (0, .01, .125, .25):
        p = 1/(1-exponent)
        q = 1+p
        for t in range(1, 120):
            v = 2**t
            z = rng.randrange(v)
            total = sum(log(2*j)*(z/j+(v/j)**(1/q)*log(2+v/j)**(p/q))
                        for j in (2**i for i in range(t+1)))
            assert total <= 100*(z+v**(1/q)*log(2+v)**(p/q))
            out["sparse sums"] += 1
    print("Sparse generator costs", dict(out))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    colored()
    sparse()
