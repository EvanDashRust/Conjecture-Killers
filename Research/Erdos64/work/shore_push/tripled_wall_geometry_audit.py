"""Check the saved return routes as complete paths in the literal subdivided graph."""

from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path


def link(a, b):
    return frozenset((a, b))


def wire(a, b):
    return [(3 * a[0] + i * (b[0] - a[0]), 3 * a[1] + i * (b[1] - a[1]))
            for i in range(4)]


sites = set(product(range(1, 18), range(11)))
wall = set()
for x, y in sites:
    for v in ((x + 1, y), (x, y + 1)):
        if v not in sites or (v[1] > y and (x + y) % 2):
            continue
        cable = wire((x, y), v)
        wall.update(map(link, cable, cable[1:]))


def expand(lead):
    p = [(3 * lead[0][0], 3 * lead[0][1])]
    for a, b in zip(lead, lead[1:]):
        p.extend(wire(a, b)[1:])
    return p


def verify(p, edges):
    assert p[0] == (3, 0) and p[-1] == (51, 0)
    assert len(set(p)) == len(p) and all(link(a, b) in edges for a, b in zip(p, p[1:]))
    return len(p) - 1


d = json.loads(Path(__file__).with_name('tripled_wall_returns.json').read_text())
assert d['ports'] == [[1, 0], [17, 0]]
plain = [(x, 0) for x in range(1, 18)]
detour = plain[:2] + [(2, 1), (3, 1), (4, 1)] + plain[3:]
assert [verify(expand(p), wall) for p in (plain, detour)] == [48, 54]

required = set()
for fi, (x, y) in enumerate(((8, 4), (7, 3))):
    f = tuple((x + dx, y + dy) for dx, dy in ((0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1)))
    assert f == tuple(map(tuple, d['faces'][fi])) and (x + y) % 2 == 0
    boundary = sorted(tuple(sorted((a, b))) for a, b in zip(f, f[1:] + f[:1]))
    required.update((fi, pair, pos) for pair in combinations(boundary, 2) for pos in product((1, 2), repeat=2))

seen = set()
deltas = Counter()
largest = 0
for case in d['cases']:
    es = tuple(tuple(map(tuple, e)) for e in case['edges'])
    pos = tuple(case['midpoint_positions'])
    key = (case['face_index'], es, pos)
    assert key in required and key not in seen
    seen.add(key)
    cables = [wire(*e) for e in es]
    # A fresh seven-edge chord with six genuinely private vertices.
    chord = [cables[0][pos[0]]] + [('private', i) for i in range(6)] + [cables[1][pos[1]]]
    graph = wall | set(map(link, chord, chord[1:]))
    costs = []
    for route in case['routes']:
        leads = [expand(list(map(tuple, seq))) for seq in route['leads']]
        ix = route['ends']
        half = [(cable[:q + 1] if i == 0 else cable[q:][::-1]) for cable, q, i in zip(cables, pos, ix)]
        if leads[0][-1] != half[0][0]:
            half.reverse()
            transit = chord[::-1]
        else:
            transit = chord
        for p, h in zip(leads, half):
            assert p[-1] == h[0]
            p.extend(h[1:])
        assert [leads[0][-1], leads[1][-1]] == [transit[0], transit[-1]]
        p = leads[0] + transit[1:] + leads[1][-2::-1]
        costs.append(verify(p, graph) - 7)
        assert costs[-1] == route['cost_without_chord']
    assert len(costs) == 2
    delta = abs(costs[1] - costs[0])
    assert delta == case['delta']
    deltas[delta] += 1
    largest = max(largest, *costs)

assert seen == required and len(seen) == 120 and largest == 89
assert set(deltas) == {2, 4, 8, 10}
for delta in deltas:
    assert any(abs(delta + 6 * j) == 2 for j in range(-2, 3))
print('Cases', len(seen), 'Chord switches', dict(sorted(deltas.items())), 'Largest off-chord cost', largest)
