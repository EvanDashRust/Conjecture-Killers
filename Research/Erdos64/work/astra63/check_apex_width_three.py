"""Finite local replay for apex_width_three.md. Run with Python 3."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations


def adjacency(edges):
    graph = {}
    for i, j in edges:
        graph.setdefault(i, []).append(j)
        graph.setdefault(j, []).append(i)
    return graph


def lengths(edges, first, last, cap=None):
    graph = adjacency(edges)

    def visit(i, before):
        if i == last:
            yield len(before)
        elif cap is None or len(before) < cap:
            for j in graph[i]:
                if j not in before:
                    yield from visit(j, before | {i})

    return set(visit(first, set()))


def forbidden_cycle(edges):
    graph = adjacency(edges)

    def visit(i, start, before):
        if before and i == start:
            return len(before) in (4, 8)
        if len(before) == 8:
            return False
        for j in graph[i]:
            if j == start or (j > start and j not in before):
                if visit(j, start, before | {i}):
                    return True
        return False

    return any(visit(i, i, set()) for i in graph)


def required(edges, exempt):
    return [i for i, v in adjacency(edges).items() if len(v) == 2 and i not in exempt]


def conflict(edges, linked):
    for i, j in combinations(linked, 2):
        if lengths(edges, i, j, 6) & {2, 6}:
            return i, j
    return ()


def pentagon(*bases):
    edges = [(i, (i + 1) % 5) for i in range(5)]
    for tip, i in enumerate(bases, 5):
        edges.extend([(tip, i), (tip, i + 1)])
    return edges


# Both orientations are included. T, A, D admit end exchange.
blocks = {
    '-': ([(0, 1)], 0, 1),
    'T': ([(0, 1), (1, 2), (0, 2)], 0, 1),
    'A': (pentagon(0), 2, 4),
    'B': (pentagon(0), 2, 5),
    'b': (pentagon(0), 5, 2),
    'C': (pentagon(0, 1), 3, 5),
    'c': (pentagon(0, 1), 5, 3),
    'D': (pentagon(0, 2), 5, 6),
}
menus = {k: lengths(*data) for k, data in blocks.items()}
cost = {k: max(m) - min(m) for k, m in menus.items()}


def chains(budget, word='', run=0):
    if word:
        yield word
    for k, c in cost.items():
        if c <= budget and (k != '-' or run < 3):
            yield from chains(budget - c, word + k, run + 1 if k == '-' else 0)


def realize(word):
    edges, joints = [], [0]
    fresh = 1
    for k in word:
        block, s, t = blocks[k]
        label = {s: joints[-1]}
        for i in sorted(adjacency(block)):
            if i != s:
                label[i] = fresh
                fresh += 1
        edges.extend((label[i], label[j]) for i, j in block)
        joints.append(label[t])
    return edges, joints


def trace(m):
    return [(i, i + 1) for i in range(m)]


def possible(edges, m):
    # Internal sites of the trace may receive more edges later.
    if forbidden_cycle(edges) or conflict(edges, required(edges, range(m + 1))):
        return False
    menu = lengths(edges, 0, m)
    return min(menu) >= m - 3 and max(menu) <= m


def piece(word, span, middle=None, joints_to_link=()):
    edges, joints = realize(word)
    label = {i: i + span for i in adjacency(edges)}
    label[0], label[joints[-1]] = 0, span
    out = [(label[i], label[j]) for i, j in edges]
    out.extend((middle, label[joints[j]]) for j in joints_to_link)
    if possible(trace(span) + out, span):
        yield span, out


def pieces():
    yield 2, [(0, 2)]
    yield 4, [(0, 4)]
    for word in chains(3):
        # An exterior component excludes a direct edge between its ends.
        if word in ('-', 'T'):
            continue
        shortest = sum(min(menus[k]) for k in word)
        longest = sum(max(menus[k]) for k in word)
        for span in range(longest, shortest + 4):
            yield from piece(word, span)

    for left in chains(1):
        for right in chains(1 - sum(cost[k] for k in left)):
            for center in ('', '-'):
                word = left + center + right
                shortest = sum(min(menus[k]) for k in word)
                longest = sum(max(menus[k]) for k in word)
                link = range(len(left), len(left) + len(center) + 1)
                for span in range(longest + 2, shortest + 4):
                    for j in range(3, span - 2):
                        yield from piece(word, span, j, link)


catalog = list(pieces())


def build(placements):
    m = max(i + catalog[k][0] for i, k in placements)
    edges = trace(m)
    for i, k in placements:
        span, part = catalog[k]
        top = max(adjacency(edges))
        label = {v: v + (i if v <= span else top) for v in adjacency(part)}
        edges.extend((label[x], label[y]) for x, y in part)
    return edges, m


@lru_cache(None)
def compatible(k, offset, other):
    return possible(*build([(0, k), (offset, other)]))


def loss(part):
    span, edges = part
    outside = [(x, y) for x, y in edges if not (0 < x < span or 0 < y < span)]
    return span - max(lengths(outside, 0, span))


def covers():
    losses = list(map(loss, catalog))
    followers = {}
    for k, (g, _) in enumerate(catalog):
        followers[k] = []
        for j, (h, _) in enumerate(catalog):
            max_overlap = min(g - 1, h - 1, (losses[k] + losses[j]) // 2)
            for overlap in range(1, max_overlap + 1):
                if compatible(k, g - overlap, j):
                    followers[k].append((g - overlap, j))

    def grow(seq):
        yield seq
        i, k = seq[-1]
        for offset, j in followers[k]:
            if len(seq) > 1:
                prev, typ = seq[-2]
                if i + offset < prev + catalog[typ][0]:
                    continue
            new = seq + ((i + offset, j),)
            if possible(*build(new)):
                yield from grow(new)

    for k in range(len(catalog)):
        yield from grow(((0, k),))


def matching_shapes(edges, m):
    vertices = sorted(set(adjacency(edges)) - {0, m})
    for k, (block, s, t) in blocks.items():
        interior = sorted(set(adjacency(block)) - {s, t})
        if len(vertices) != len(interior) or len(block) != len(edges):
            continue
        target = {frozenset(e) for e in block}
        for order in permutations(interior):
            label = {0: s, m: t, **dict(zip(vertices, order))}
            if all(frozenset((label[i], label[j])) in target for i, j in edges):
                yield k.upper()
                break


def verify():
    for k in 'TABCD':
        block, s, t = blocks[k]
        links = required(block, {s, t})
        assert not forbidden_cycle(block) and not conflict(block, links)
        for v in set(adjacency(block)) - set(links):
            assert conflict(block, links + [v])
        print(k, 'menu', sorted(menus[k]), 'forced and maximal links', sorted(links))

    for k in range(2, len(catalog)):
        assert not compatible(k, 0, k)
    seen, counts, solutions = set(), Counter(), Counter()

    def pair_ok(a, b):
        (i, k), (j, other) = sorted((a, b))
        return compatible(k, j - i, other)

    def extend(seq):
        if seq in seen:
            return
        seen.add(seq)
        edges, m = build(seq)
        if not possible(edges, m):
            return
        bad = conflict(edges, required(edges, {0, m}))
        if not bad:
            matches = set(matching_shapes(edges, m))
            assert len(matches) == 1, (seq, edges, matches)
            solutions[matches.pop()] += 1
        # Even a valid solution may receive further pieces.
        for k, (span, part) in enumerate(catalog):
            for i in range(m - span + 1):
                if bad and not any(0 <= v - i <= span and v - i in adjacency(part)
                                   for v in bad):
                    continue
                add = (i, k)
                if add not in seq and all(pair_ok(add, old) for old in seq):
                    extend(tuple(sorted(seq + (add,))))

    for seq in covers():
        counts[len(seq)] += 1
        extend(seq)
    print('pieces', len(catalog), 'covers by size', dict(sorted(counts.items())))
    print('extensions visited including covers', len(seen))
    print('solutions by type', dict(sorted(solutions.items())))
    assert solutions == Counter(T=1, A=1, B=2, C=2, D=1)


if __name__ == '__main__':
    verify()
