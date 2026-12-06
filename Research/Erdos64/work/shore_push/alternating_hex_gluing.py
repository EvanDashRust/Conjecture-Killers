"""Verify the frozen-bit induction base and actual lifted cycles for signed face gluings."""
from collections import Counter
from itertools import product
import json
import random

import networkx as nx


def menu_base():
    words = 0
    choices = 0
    for n in range(1, 7):
        for c in product((0, 1), repeat=n + 1):
            values = set()
            for bits in product((0, 1), repeat=n):
                x = (0,) + bits + (0,)
                delta = sum((v ^ a ^ b) - v for v, a, b in zip(c, x, x[1:]))
                assert delta % 2 == 0
                values.add(sum(x) + delta // 2)
                choices += 1
            maximum = n + 1 - c[0] - c[-1]
            assert min(values) == 0 and max(values) == maximum
            assert set(range(2, maximum - 1)) <= values
            words += 1
    return dict(discrepancy_words=words, direct_bit_assignments=choices)


def index_cycles(q):
    return sorted((tuple(c) for c in nx.simple_cycles(q) if len(c) >= 3),
                  key=lambda c: (len(c), c))


def physical_graph(q, edges, twists):
    faces = {v: [('free', v, j) for j in range(6)] for v in q}
    slots = {v: {w: 2*i for i, w in enumerate(sorted(q[v]))} for v in q}
    for (u, v), sign in zip(edges, twists):
        for j in (0, 1):
            faces[u][slots[u][v] + j] = (u, v, j)
            faces[v][slots[v][u] + (j ^ sign)] = (u, v, j)
    f = nx.Graph()
    for h in faces.values():
        f.add_edges_from(zip(h, h[1:] + h[:1]))
    assert not nx.number_of_selfloops(f)
    assert set(dict(f.degree()).values()) <= {2, 3}
    if all(q.degree(v) == 3 for v in q):
        assert min(dict(f.degree()).values()) == 3
    return faces, slots, f


def arcs(h, incoming, outgoing):
    choices = []
    for start in (incoming, incoming + 1):
        step = -1 if start == incoming else 1
        path = [h[start]]
        i = start
        while i not in (outgoing, outgoing + 1):
            i = (i + step) % 6
            path.append(h[i])
        choices.append(path)
    choices.sort(key=len)
    assert [len(p) for p in choices] == [2, 4]
    return choices


def check_lift(q, edges, twists, ring, counts):
    faces, slots, f = physical_graph(q, edges, twists)
    k = len(ring)
    parts = [arcs(faces[v], slots[v][ring[i-1]], slots[v][ring[(i+1) % k]])
             for i, v in enumerate(ring)]
    cs = [int(parts[i][0][-1] != parts[(i+1) % k][0][0]) for i in range(k)]
    assert (k + sum(cs)) % 2 == 0
    chords = [(i, j) for i in range(k) for j in range(i+2, k)
              if (i, j) != (0, k-1) and q.has_edge(ring[i], ring[j])]
    assert k <= 4 or len(chords) <= 1
    for x in product((0, 1), repeat=k):
        if any(x[i] and x[j] for i, j in chords):
            continue
        circuit = []
        for i in range(k):
            a = parts[i][x[i]]
            circuit.extend(a[1:] if circuit and circuit[-1] == a[0] else a)
        if circuit[0] == circuit[-1]:
            circuit.pop()
        length = k + 2*sum(x) + sum(c ^ x[i] ^ x[(i+1) % k] for i, c in enumerate(cs))
        assert len(circuit) == len(set(circuit)) == length
        assert all(f.has_edge(u, v) for u, v in zip(circuit, circuit[1:] + circuit[:1]))
        counts['physical_settings_checked'] += 1
        if length & (length-1) == 0:
            counts['dyadic_' + str(length)] += 1
            return
    raise AssertionError((ring, twists, cs, chords))


def main():
    counts = Counter()
    rng = random.Random(44291)
    cases = [(nx.complete_bipartite_graph(2, 3), True), (nx.complete_graph(4), True),
             (nx.complete_bipartite_graph(3, 3), True), (nx.cubical_graph(), False),
             (nx.petersen_graph(), False)]
    for q, exhaustive in cases:
        edges = sorted(tuple(sorted(e)) for e in q.edges())
        cycles = index_cycles(q)
        edge_sets = [set(tuple(sorted(p)) for p in zip(c, c[1:] + c[:1])) for c in cycles]
        signs = (product((0, 1), repeat=len(edges)) if exhaustive else
                 (tuple(rng.getrandbits(1) for _ in edges) for _ in range(256)))
        for twists in signs:
            negative = {e for e, v in zip(edges, twists) if v}
            ring = next(c for c, s in zip(cycles, edge_sets) if len(s & negative) % 2 == 0)
            check_lift(q, edges, twists, ring, counts)
            counts['signed_hosts_checked'] += 1
    print(json.dumps(dict(base=menu_base(), physical=dict(counts)), sort_keys=True))


if __name__ == '__main__':
    main()
