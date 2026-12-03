"""Exact end-block paths at interface lengths (0,2,2) and (1,2,2)."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1] / 'constructions'
sys.path.insert(0, str(base))
from fused import code_graph, dyadic, paths

codes = [line.split()[1] for line in (base / 'blocks.g6').read_text().splitlines()
         if line.startswith('3 ')] + (base / 'pruned15.g6').read_text().splitlines()
graphs = [code_graph(code) for code in codes]
ports = [[v for v, nb in enumerate(g) if len(nb) == 2] for g in graphs]


def lengths(mask):
    return [n for n in range(mask.bit_length()) if mask & (1 << n)]


def physical(g, h, left, right, short):
    # Port zero is the unmarked junction. The two other joins have distinct
    # private degree-two middles. Map the right zero port to its literal mate.
    right_ids = list(range(len(g), len(g) + len(h)))
    if short == 0:
        right_ids[right[0]] = left[0]
    vertices = set(range(len(g))) | set(right_ids)
    ids = {v: i for i, v in enumerate(sorted(vertices))}
    adj = [set() for _ in range(len(ids) + 2)]

    def link(x, y):
        assert x != y and y not in adj[x]
        adj[x].add(y)
        adj[y].add(x)

    for group, relabel in ((g, list(range(len(g)))), (h, right_ids)):
        for x, neighbors in enumerate(group):
            for y in neighbors:
                if x < y:
                    link(ids[relabel[x]], ids[relabel[y]])
    if short:
        link(ids[left[0]], ids[right_ids[right[0]]])
    for i in (1, 2):
        middle = len(ids) + i - 1
        link(ids[left[i]], middle)
        link(middle, ids[right_ids[right[i]]])
    return adj


profiles = {}
for i, g in enumerate(graphs):
    assert dyadic(g) is None and len(ports[i]) == 3
    for p, q in combinations(ports[i], 2):
        omitted = next(k for k in ports[i] if k not in (p, q))
        choices = [lengths(mask) for mask in paths(g, p, q, omitted)]
        profiles[i, p, q] = profiles[i, q, p] = choices


counts = Counter()
for i, j in product(range(len(graphs)), repeat=2):
    for junction in ports[i]:
        left = (junction, *(x for x in ports[i] if x != junction))
        for right in permutations(ports[j]):
            for short in (0, 1):
                span = (short, 2, 2)
                cycle_lengths = set()
                for x, y in combinations(range(3), 2):
                    omitted = 3 - x - y
                    for m, n in product(range(2), repeat=2):
                        if m and n and span[omitted] == 0:
                            continue
                        local_left = profiles[i, left[x], left[y]][m]
                        local_right = profiles[j, right[x], right[y]][n]
                        cycle_lengths.update(a+b+span[x]+span[y]
                                             for a in local_left for b in local_right)
                powers = {n for n in cycle_lengths if n >= 4 and n & (n - 1) == 0}
                graph = physical(graphs[i], graphs[j], left, right, short)
                witness = dyadic(graph)
                assert (witness is None) == (not powers)
                if witness:
                    assert len(witness) in powers
                    assert len(set(witness)) == len(witness)
                    assert all(y in graph[x] for x, y in zip(witness, witness[1:]+witness[:1]))
                counts[short, min(powers) if powers else None] += 1

print('blocks', list(zip(codes, map(len, graphs))))
print('short join, least dyadic, count', sorted(counts.items()))
