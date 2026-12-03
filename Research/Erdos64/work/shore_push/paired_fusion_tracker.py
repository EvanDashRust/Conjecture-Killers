"""Exact two-path sums on the saved repaired tracker. Use the binary cycle space
only to generate edge sets; check their physical path components separately.
"""
from collections import defaultdict
from itertools import combinations, product, permutations
from pathlib import Path
import json
from tracker_completion_geometry import repaired_edges


def analyze():
    edges = [e for e in repaired_edges() if not e["mate"]]
    vertices = sorted({v for e in edges for v in e["ends"]})
    number = {v: i for i, v in enumerate(vertices)}
    adj = [[] for _ in vertices]
    ends = []
    for i, e in enumerate(edges):
        a, b = map(number.__getitem__, e["ends"])
        adj[a].append((b, i))
        adj[b].append((a, i))
        ends.append((a, b))
    assert max(map(len, adj)) == 3
    rootpath = {0: 0}
    tree = set()
    stack = [0]
    while stack:
        v = stack.pop()
        for u, i in adj[v]:
            if u not in rootpath:
                tree.add(i)
                rootpath[u] = rootpath[v] ^ (1 << i)
                stack.append(u)
    assert len(rootpath) == len(vertices)
    basis = [rootpath[a] ^ rootpath[b] ^ (1 << i)
             for i, (a, b) in enumerate(ends) if i not in tree]
    def span(columns):
        out = [0]
        for column in columns:
            out += [column ^ a for a in out]
        return out
    upper, lower = span(basis[:10]), span(basis[10:])
    # Seven 16-bit lookups avoid re-walking the 104 physical routes for every word.
    assert len(edges) <= 112
    tables = []
    for start in range(0, 112, 16):
        sums = [0]
        for e in edges[start:start + 16]:
            sums += [w + e["length"] for w in sums]
        tables.append(sums)
    t0,t1,t2,t3,t4,t5,t6 = tables
    caps = (0, 2, 4)
    budget = sum(e['length'] for e in edges) + max(caps)
    wanted = defaultdict(list)
    for k in range(2, budget.bit_length()):
        for cap in caps:
            wanted[(1 << k) - cap].append((cap, 1 << k))
    targets = set(wanted)
    xp = [f'X{i}' for i in range(3)]
    yp = [f'Y{i}' for i in range(3)]
    records = {}
    def trace(start, mask):
        current = number[start]
        steps = []
        while True:
            nxt = [(u, i) for u, i in adj[current] if (mask >> i) & 1]
            if not nxt:
                return vertices[current], steps, mask
            assert len(nxt) == 1
            current, i = nxt[0]
            steps.append(i)
            mask ^= 1 << i
    for xs, ys in product(combinations(xp, 2), combinations(yp, 2)):
        feet = xs + ys
        affine = 0
        for v in feet:
            affine ^= rootpath[number[v]]
        spare = [number[next(v for v in side if v not in feet)] for side in (xp, yp)]
        spare_masks = [sum(1 << i for _, i in adj[v]) for v in spare]
        for high in upper:
            seed = high ^ affine
            for low in lower:
                m = seed ^ low
                w = (t0[m & 65535] + t1[(m >> 16) & 65535] +
                     t2[(m >> 32) & 65535] + t3[(m >> 48) & 65535] +
                     t4[(m >> 64) & 65535] + t5[(m >> 80) & 65535] + t6[m >> 96])
                if w not in targets:
                    continue
                end, first, left = trace(feet[0], m)
                rest = [v for v in feet if v not in (feet[0], end)]
                end2, second, left = trace(rest[0], left)
                assert end2 == rest[1]
                if left:
                    continue
                protected = not all(m & mask for mask in spare_masks)
                pairing = ((feet[0], end), tuple(rest))
                for cap, power in wanted[w]:
                    key = (pairing, cap, protected)
                    if key not in records or power < records[key]['power']:
                        records[key] = dict(pairs=pairing, charged_edges=cap,
                                            spare_fusion_safe=protected,
                                            power=power, paths=[first, second])
    comparison = []
    for ys in permutations(yp):
        for long in (None, 0, 1, 2):
            matches = list(zip(xp, ys))
            possible = []
            for used in combinations(range(3), 2):
                a,b = used
                four = set(matches[a] + matches[b])
                omitted = next(i for i in range(3) if i not in used)
                for (pairing, cap, safe), record in records.items():
                    if set(sum(pairing, ())) != four or cap != 2 * (long in used):
                        continue
                    if not safe and long != omitted:
                        continue
                    if any(set(pair) == set(matches[a]) for pair in pairing):
                        continue
                    possible.append(record["power"])
            comparison.append(dict(matching=matches, length_two=long,
                                   least_dyadic=min(possible, default=None)))
    return dict(ordered_edges=[dict(ends=e["ends"], length=e["length"]) for e in edges],
                rank=len(basis), cases=9, comparisons=comparison,
                witnesses=list(records.values()))


if __name__ == '__main__':
    data = analyze()
    Path(__file__).with_suffix('.json').write_text(json.dumps(data, indent=1))
    for item in data['comparisons']:
        print(''.join(b[-1] for a,b in item['matching']), item['length_two'], item['least_dyadic'])
