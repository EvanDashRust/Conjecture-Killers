"""Check the supplied wheel and K3,3 certificates using integer arithmetic only."""

from collections import Counter
import json
from pathlib import Path


def cycle_edges(edges, indices):
    assert len(indices) == len(set(indices)) >= 3
    neighbors = {}
    for edge in indices:
        a, b = edges[edge]
        neighbors.setdefault(a, []).append(b)
        neighbors.setdefault(b, []).append(a)
    assert all(len(adj) == 2 for adj in neighbors.values())
    first = next(iter(neighbors))
    seen, stack = {first}, [first]
    while stack:
        for v in neighbors[stack.pop()]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    assert len(seen) == len(indices)


def verify(name, graph):
    edges = graph['edges']
    assert edges[:3] == ([[0, 3], [0, 4], [0, 5]] if name == 'biclique' else [[0, 1], [0, 2], [0, 3]])
    if name == 'biclique':
        assert set(map(tuple, edges)) == {(x, y) for x in range(3) for y in range(3, 6)}
    else:
        assert name == 'wheel'
        assert {tuple(sorted(edge)) for edge in edges} == {(0, i) for i in range(1, 5)} | {(1, 4), (2, 4), (2, 3), (1, 3)}
    cycles = graph['cycles']
    for indices in cycles:
        cycle_edges(edges, indices)
    certificates = graph['certificates']
    assert Counter(c['mask'] for c in certificates) == Counter(range(1 << (len(edges) - 3)))
    for cert in certificates:
        totals = [0] * len(edges)
        parity = [1] * 3 + [(cert['mask'] >> i) & 1 for i in range(len(edges) - 3)]
        for index, multiplier in cert['combination']:
            cycle = cycles[index]
            assert sum(parity[e] for e in cycle) % 2 == 0
            for e in cycle:
                totals[e] += multiplier
        assert totals[3:] == [0] * (len(edges) - 3)
        assert sum(totals[:3]) == cert['constant'] in (2, 4)
    print(name, 'verified', len(certificates), 'parities;', dict(Counter(c['constant'] for c in certificates)))


if __name__ == '__main__':
    source = Path(__file__).resolve().parents[1] / 'structural' / '2026-11-28_all_odd_wheel_certificates.json'
    data = json.loads(source.read_text())
    assert set(data) == {'biclique', 'wheel'}
    for name in data:
        verify(name, data[name])
