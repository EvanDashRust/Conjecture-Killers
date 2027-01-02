"""Finite checks for shared_fan_packing.md. Run python -B."""
from itertools import combinations
from collections import Counter
from random import Random
import networkx as nx

rng = Random(20270102)
totals = Counter()


def paths(g, source, targets):
    h = g.copy()
    targets = set(targets) - {source}
    h.add_node(-2)
    h.add_edges_from((u, -2) for u in sorted(targets))
    if not targets or not nx.has_path(h, source, -2):
        return [], set()
    found = []
    for p in nx.node_disjoint_paths(h, source, -2):
        t = next(i for i in range(1, len(p)) if p[i] in targets)
        found.append(p[:t+1])
    cut = nx.minimum_node_cut(h, source, -2)
    assert len(cut) == len(found)
    h.remove_nodes_from(cut)
    assert not nx.has_path(h, source, -2)
    return found, cut


def residual(g, y, used, d):
    j = g.subgraph(set(g)-used).copy()
    fresh = y - used
    h = j.copy()
    h.add_node(-1)
    roots = {}
    for z in sorted(used):
        for w in sorted(set(g[z])-used):
            roots[w] = z
            h.add_edge(-1, w)
    paths_p, p = paths(h, -1, fresh)
    assert len(p) <= (d-1)*len(used)
    assert max(Counter(roots[q[1]] for q in paths_p).values(), default=0) < d
    suffix = {}
    for q in paths_p:
        v, = set(q) & p
        suffix[v] = q[q.index(v):]
    assert set(suffix) == p
    assert all(nx.is_simple_path(j, q) for q in suffix.values())
    assert sum(map(len, suffix.values())) == len(set().union(*map(set, suffix.values())))
    totals["suffixes"] += len(suffix)
    for v in j:
        _, blocker = paths(j, v, fresh)
        assert len(blocker) < d
        reached = nx.node_connected_component(j.subgraph(set(j)-blocker), v)
        assert len(reached & p) <= len(blocker) + 1
        assert sum(not (blocker & set(suffix[u])) for u in reached & p) <= 1
        _, upgraded = paths(j, v, fresh | p)
        assert len(upgraded) <= 2*d-1
        totals["residual blockers"] += 1

    ring = sorted(p)
    for i, a in enumerate(ring):
        for b in ring[i+1:i+3] + (ring[:max(0, i+3-len(ring))] if len(ring) > 2 else []):
            if a != b:
                j.add_edge(a, b)
    mark = fresh | p
    for v in j:
        _, cut = paths(j, v, mark)
        assert len(cut) <= 2*d+3
    if len(mark) >= 4:
        for jsize in range(3):
            for lost in combinations(j, jsize):
                survivors = mark - set(lost)
                a = min(survivors)
                assert survivors <= nx.node_connected_component(j.subgraph(set(j)-set(lost)), a)
                totals["connectivity screens"] += 1


def trial(g, y, s, d, order=None):
    groups = [[], []]
    used = set(s)
    owner = {}
    order = list(g) if order is None else order
    while True:
        for v in order:
            eligible = (set(g) - used) | {v}
            h = g.subgraph(eligible)
            fam, _ = paths(h, v, y - used)
            if len(fam) < d:
                continue
            fam = fam[:d]
            noncenter = set()
            for q in fam:
                tail = set(q[1:])
                assert q[0] == v and q[-1] in y and nx.is_simple_path(g, q)
                assert not tail & (used | noncenter)
                assert not set(q[1:-1]) & y
                noncenter.update(tail)
            color = 1-owner[v] if v in owner else 0
            if v in owner:
                totals["old noncenter starts"] += 1
            groups[color].append((v, noncenter))
            owner.update((w, color) for w in noncenter)
            used.update(noncenter | {v})
            totals["fans"] += 1
            break
        else:
            break
    for group in groups:
        for (v, a), (w, b) in combinations(group, 2):
            assert (a | {v}) & (b | {w}) == ({v} if v == w else set())
            if v == w:
                totals["same-center pairs"] += 1
    residual(g, set(y), used, d)
    totals["graphs"] += 1


def main():
    for g in nx.graph_atlas_g():
        if len(g) < 4 or nx.node_connectivity(g) < 3:
            continue
        y = set(rng.sample(list(g), rng.randint(4, len(g))))
        s = set(rng.sample(list(g), rng.randint(0, 2)))
        trial(g, y, s, rng.randint(2, 5))

    for n in range(8, 21):
        g = nx.wheel_graph(n)
        trial(g, set(g), {0}, 3)
        g = nx.complete_bipartite_graph(3, n-3)
        trial(g, set(g), {0, 1, 2}, 4)
        g = nx.complete_graph(4)
        for v in range(4, n):
            for u in rng.sample(list(g), 3):
                g.add_edge(v, u)
        assert nx.node_connectivity(g) >= 3
        trial(g, set(g), set(), 3)
        trial(g, set(g), {0}, n)

    # Force a repeated center. Earlier trials separately test former leaves.
    g = nx.complete_graph(14)
    trial(g, set(g), set(), 3, [0, 1] + list(range(2, 14)))
    for key in ["same-center pairs", "old noncenter starts", "suffixes", "connectivity screens"]:
        assert totals[key] > 0
    for key in sorted(totals):
        print(f"{key} {totals[key]}")


if __name__ == "__main__":
    main()
