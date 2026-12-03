"""Read the hexagon-box certificate and check it in the brick-wall coordinates."""

import json
from pathlib import Path


def edge(a, b):
    return frozenset((a, b))


data = json.loads(Path(__file__).with_name('honeycomb_unit_boxes.json').read_text())
ends = list(map(tuple, data['ends']))
rim = list(map(tuple, data['rim']))
sites = {(x, y) for x in range(data['width']) for y in range(data['height'])}
edges = set()
faces = set()
for x, y in sites:
    u = (x, y)
    for v in [(x + 1, y)] + ([(x, y + 1)] if (x + y) % 2 == 0 else []):
        if v in sites:
            edges.add(edge(u, v))
    if (x + y) % 2 == 0:
        face = frozenset((x + dx, y + dy) for dx in range(3) for dy in range(2))
        if face <= sites:
            faces.add(face)


def path(vertices):
    assert len(vertices) == len(set(vertices))
    assert all(edge(a, b) in edges for a, b in zip(vertices, vertices[1:]))


path(rim)
assert len(rim) == 16 and edge(rim[-1], rim[0]) in edges
required = {e for e in edges if e & set(rim)}
seen = set()
lead_counts = []
for entry in data['routings']:
    u, v = map(tuple, entry['center'])
    e = edge(u, v)
    assert e in required and e not in seen
    seen.add(e)
    arcs = [list(map(tuple, arc)) for arc in entry['arcs']]
    leads = [list(map(tuple, lead)) for lead in entry['lead_paths']]
    for p in arcs + leads:
        path(p)
    assert all(len(p) == 6 and (p[0], p[-1]) == (u, v) for p in arcs)
    assert {frozenset(p) for p in arcs} == {f for f in faces if e <= f}
    assert set(arcs[0]) & set(arcs[1]) == e
    assert not (set(leads[0]) & set(leads[1]))
    assert [lead[0] for lead in leads] == ends
    region = set(arcs[0]) | set(arcs[1])
    for lead, arc in zip(leads, arcs):
        assert lead[-1] in arc[1:-1] and (set(lead) & region) == {lead[-1]}
    # Rebuild all four traversals, including the two that use the center.
    s, t = (p[-1] for p in leads)
    first, second = arcs
    i, j = first.index(s), second.index(t)
    prefixes = [first[:i + 1][::-1], first[i:]]
    suffixes = [second[:j + 1], second[j:][::-1]]
    for pre in prefixes:
        for suf in suffixes:
            joined = pre + (suf[1:] if pre[-1] == suf[0] else suf)
            path(leads[0][:-1] + joined + leads[1][-2::-1])
    lead_counts.append(sum(len(p) - 1 for p in leads))

assert required == seen and len(seen) == 31 and max(lead_counts) == 36
print(f'{len(seen)} centers, {4 * len(seen)} simple end-to-end paths, max lead sum {max(lead_counts)}')
