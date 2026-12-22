"""Finite stress test for all_scale_perimeter_links.md. Standard Python 3.

Enumerate the pairings of blue tips into red excursions, excluding a
repeated bin within one pair. Build every rim and link as physical edges.
Do not use any assertion of dyadic exclusion or optimality in this test.
"""


def matchings(slots):
    if not slots:
        yield ()
        return
    first = slots[0]
    for j in range(1, len(slots)):
        if slots[j][0] != first[0]:
            for rest in matchings(slots[1:j] + slots[j+1:]):
                yield ((first, slots[j]),) + rest


def edge(x, y):
    assert x != y
    return frozenset((x, y))


def cycle_edges(nodes):
    assert len(nodes) >= 3
    return {edge(x, y) for x, y in zip(nodes, nodes[1:] + nodes[:1])}


def components(edges):
    nbr = {}
    for u, v in edges:
        nbr.setdefault(u, []).append(v)
        nbr.setdefault(v, []).append(u)
    assert all(len(row) == 2 for row in nbr.values())
    unseen = set(nbr)
    while unseen:
        u = root = next(iter(unseen))
        prev = None
        visits = []
        while u in unseen:
            unseen.remove(u)
            visits.append(u)
            prv, nxt = nbr[u]
            prev, u = u, (prv if nxt == prev else nxt)
        assert u == root and len(visits) >= 3
        yield visits


def blue_cycles(sizes, groups, gap):
    links, kept, outside = {}, set(), set()
    spent = total = max_width = 0
    lengths = []
    for r, group in enumerate(groups):
        nodes = []
        omit = set()
        for i in group:
            offset = len(nodes)
            for j in range(sizes[i]):
                if j:
                    nodes.extend([('b', r, len(nodes)+q) for q in range((i+j) % 2)])
                links[i, j] = ('b', r, len(nodes))
                nodes.append(links[i, j])
                if j % 2:
                    a = nodes.index(links[i, j-1])
                    omit.update(edge(u, v) for u, v in zip(nodes[a:], nodes[a+1:]))
            max_width = max(max_width, len(nodes)-1-offset)
            outside.add(('b', r, len(nodes)))
            nodes.extend([('b', r, len(nodes)+q) for q in range(gap+i)])
        whole = cycle_edges(nodes)
        assert omit <= whole
        kept |= whole - omit
        spent += len(omit)
        total += len(nodes)
        lengths.append(len(nodes))
    return links, kept, outside, spent, total, max_width, lengths


def check(sizes, groups, gap):
    links, fixed, outside, spent, blue, width, lengths = blue_cycles(sizes, groups, gap)
    b = len(sizes)
    k = len(links)//2
    V = 8
    red = [V + ((3*i+1) % V) for i in range(k)]
    assert min(lengths) >= V
    width = max(width, 3)
    total = sum(red) + blue
    count = 0
    tight = 0
    max_t = 0
    for pairs in matchings(tuple(sorted(links))):
        kept = fixed.copy()
        price = 0
        lost = spent
        for i, pair in enumerate(pairs):
            nodes = [('r', i, q) for q in range(red[i])]
            d = i % 3 + 1
            kept |= cycle_edges(nodes) - {edge(x, y) for x, y in zip(nodes[:d], nodes[1:d+1])}
            lost += d
            for j, tip in enumerate(pair):
                path = [links[tip]] + [('l', i, j, q) for q in range((i+j) % 3)] + [nodes[d*j]]
                kept.update(edge(x, y) for x, y in zip(path, path[1:]))
                price += len(path)-1
        cycles = list(components(kept))
        t = len(cycles)
        max_t = max(max_t, t)
        seen = []
        for cycle in cycles:
            which = {i for tag, i, *_ in cycle if tag == 'r'}
            seen.extend(which)
            assert which
            if len(which) == 1:
                assert outside.intersection(cycle)
        assert sorted(seen) == list(range(k))
        assert sum(map(len, cycles)) == total + price - lost
        assert lost <= (k+b)*width
        assert 2*t <= k+b
        tight += int(t == (k+b)//2)
        # Here the actual bin widths need not be tiny. Charge them in full.
        for L in (3, 6, 8):
            a = L**(1/3)
            def score(n):
                return max(0.0, n - a*n**(2/3))
            gain = sum(score(len(c)) for c in cycles) - sum(map(score, red+lengths))
            lower = ((k-t)*a*V**(2/3)/3 - (k+b)*width
                     - a*b**(1/3)*total**(2/3))
            assert gain + 1e-8 >= lower
        count += 1
    assert count
    print(sizes, groups, gap, 'pairings', count, 'max cycles', max_t, 'tight (floor)', tight)
    return count


if __name__ == '__main__':
    cases = [
        ((4, 4), ((0, 1),), 4),
        ((4, 4), ((0,), (1,)), 10),
        ((4, 2, 2), ((0, 1, 2),), 3),
        ((4, 2, 2), ((0,), (2, 1)), 7),
        ((6, 4, 2), ((0, 1, 2),), 9),
        ((4, 4, 2, 2), ((0, 3), (2, 1)), 6),
        ((4, 4, 2, 2), ((2,), (1,), (3,), (0,)), 9),
    ]
    print('total', sum(check(*case) for case in cases))
