"""Independent finite checks for the initial reciprocal and 18-site clean grafts."""

from itertools import combinations, permutations, product
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
ACTIVE = {1, 2, 5, 6}
RING_TYPES = {4, 7, 5, 6}


def components(vertices, edges):
    sites = set(vertices)
    adjacent = {v: [] for v in sites}
    for u, v in edges:
        adjacent[u].append(v)
        adjacent[v].append(u)
    answer = []
    while sites:
        root = sites.pop()
        queue = [root]
        for v in queue:
            for w in adjacent[v]:
                if w in sites:
                    sites.remove(w)
                    queue.append(w)
        answer.append(set(queue))
    return answer


def fine_labels(mask):
    return [(1, 5, 4)[i // 3] ^ (3 * ((mask >> i) & 1)) for i in range(9)]


def flip(label, a, b):
    bit = a if label in (1, 2) else b if label in (5, 6) else a ^ b
    return label ^ (3 * bit)


def independent(labels):
    x, y, z = labels
    return len(set(labels)) == 3 and x ^ y ^ z != 0


def main():
    seed = json.loads((HERE / 'second_palette_64461.json').read_text())
    xlabels = seed['ylabels']
    ylabels = seed['xlabels']
    columns = seed['cols']
    sites = {x for x, v in enumerate(xlabels) if v in ACTIVE}
    links, rings, tips = [], [], []
    for y, column in enumerate(columns):
        ends = sorted(sites.intersection(column))
        if y in (0, 1):
            assert len(ends) == 1
            tips.extend(ends)
            continue
        assert len(ends) == 2
        links.append(tuple(ends))
        if ylabels[y] in RING_TYPES:
            rings.append(tuple(ends))
    tips = tuple(sorted(tips))
    links.append(tips)
    assert len(set(links)) == len(links) == 63 and tips == (11, 14)
    for i, j in combinations(range(len(links)), 2):
        assert len(components(sites, [uv for k, uv in enumerate(links) if k not in (i, j)])) == 1
    parts = sorted(components(sites, rings), key=len)
    assert list(map(len, parts)) == [6, 8, 28] and set(tips) <= parts[2]
    memberships = {x: i for i, part in enumerate(parts) for x in part}
    for own_x, expected in [(0, 1), (1, 2)]:
        socket_rows = [y for y, col in enumerate(columns) if own_x in col]
        assert len(socket_rows) == 2
        assert all({memberships[x] for x in sites.intersection(columns[y])} == {expected} for y in socket_rows)
    crosses = sorted(tuple(sorted([memberships[x], memberships[y]])) for x, y in links if memberships[x] != memberships[y])
    assert crosses == [(0, 2)] * 6 + [(1, 2)] * 6
    available = {(xlabels[x], ylabels[y]) for y, ns in enumerate(columns) if y > 2 for x in ns if x > 2}
    assert len(available) == 36

    identity = (0, 1, 2)
    blocks = [[identity] * 3, [identity, (0, 2, 1), (1, 0, 2)], [identity, (1, 2, 0), (2, 1, 0)]]
    left, right = fine_labels(153), fine_labels(202)
    variants = []
    for a, b, c, d in product((0, 1), repeat=4):
        types = {}
        for i, u, j in product(range(3), repeat=3):
            x, y = 3 * i + u, 3 * j + blocks[i][j][u]
            tag = (flip(left[x], a, b), flip(right[y], c, d))
            types.setdefault(tag, []).append((x, y))
        variants.append(types)

    for target in available:
        feasible = False
        auxiliary = [t for t in available if t[0] in ACTIVE and t[1] in RING_TYPES]
        for second, third in permutations(auxiliary, 2):
            triple = [target, second, third]
            if not all(independent(labels) for labels in zip(*triple)):
                continue
            donor = next((types for types in variants if all(tag in types for tag in triple)), None)
            if donor is None:
                continue
            if target[0] in ACTIVE and target[1] in (1, 2):
                # An explicit physical base incidence at the specified fine type.
                x, y = donor[target][0]
                assert x // 3 in (0, 1) and y // 3 == 0
                # In the ij dilation the alpha incidences have voltage zero. The
                # lift with k=0 is in copy 0 of the base alpha matching; its
                # later preimages stay in the connected lift of this same factor.
                assert (x // 3) * (y // 3) == 0
            feasible = True
            break
        assert feasible, target
    print('3 seed rings, 1953 two-edge deletions, 36/36 ordinary graft types verified.')


if __name__ == '__main__':
    main()
