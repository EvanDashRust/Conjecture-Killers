"""Independent finite checks for the four-foot transfer, using path subset states."""

from collections import Counter
from itertools import combinations, permutations, product
from math import gcd


PORTS = range(4)
ARMS = ((0, 1), (2, 3), (0, 3), (2, 1))


def edge(a, b):
    return (min(a, b), max(a, b))


def neighbors(n, edges):
    adj = [0] * n
    for a, b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    return adj


def bits(mask):
    while mask:
        one = mask & -mask
        yield one.bit_length() - 1
        mask -= one


def connected(adj, allowed):
    todo = allowed & -allowed
    seen = 0
    while todo:
        vertex = (todo & -todo).bit_length() - 1
        seen |= 1 << vertex
        todo = (todo | (adj[vertex] & allowed)) & ~seen
    return bool(seen) and seen == allowed


def three_connected(n, edges):
    adj = neighbors(n, edges)
    return all(connected(adj, ((1 << n) - 1) ^ (1 << a) ^ (1 << b))
               for a, b in combinations(range(n), 2))


def path_interior_masks(adj, a, b, forbidden=0):
    # One state per vertex subset and final vertex, independent of path order.
    dp = {1 << a: 1 << a}
    masks = set()
    for size in range(1, len(adj)):
        step = {}
        for visited, ends in dp.items():
            available = 0
            for v in bits(ends):
                available |= adj[v]
            if available & (1 << b):
                masks.add(visited ^ (1 << a))
            for w in bits(available & ~(visited | forbidden | (1 << b))):
                new = visited | (1 << w)
                step[new] = step.get(new, 0) | (1 << w)
        dp = step
        if not dp:
            break
    return masks


def dyadics(adj):
    lengths = set()
    for a in range(len(adj)):
        for b in bits(adj[a] & ~((1 << (a + 1)) - 1)):
            # A nonempty remaining path plus the chosen edge makes one simple cycle.
            for mask in path_interior_masks(adj, a, b, (1 << a) - 1):
                length = mask.bit_count() + 2
                if length >= 4 and length & (length - 1) == 0:
                    lengths.add(length)
    return lengths


def arms(adj):
    return [path_interior_masks(adj, a, b, 15 ^ (1 << a) ^ (1 << b)) for a, b in ARMS]


def common_residue(menus):
    divisor = 0
    for menu in menus:
        lengths = {x.bit_count() for x in menu}
        if not lengths:
            return False
        base = min(lengths)
        for value in lengths:
            divisor = gcd(divisor, value - base)
    return divisor not in (1, 2)


def canonical(n, edges):
    return min(tuple(sorted(edge(mapping[a], mapping[b]) for a, b in edges))
               for extra in permutations(range(4, n)) for mapping in [tuple(PORTS) + extra])


def retain_body(n, edges):
    adj = neighbors(n, edges)
    if any(not adj[t] for t in PORTS) or any(row.bit_count() < 3 for row in adj[4:]):
        return False
    if not connected(adj, (1 << n) - 16):
        return False
    if not three_connected(n, edges | set(combinations(PORTS, 2))) or dyadics(adj):
        return False
    menus = arms(adj)
    return common_residue([menus[j] for j in (0, 2, 3)])


def unconstrained_small():
    result = set()
    for k in range(1, 4):
        inside = tuple(range(4, 4 + k))
        possible = list(combinations(inside, 2))
        for raw in range(1 << len(possible)):
            inner = {e for i, e in enumerate(possible) if raw & (1 << i)}
            if not connected(neighbors(k + 4, inner), ((1 << k) - 1) << 4):
                continue
            for choices in product(range(1, 1 << k), repeat=4):
                edges = inner | {(a, 4 + j) for a, x in enumerate(choices) for j in bits(x)}
                if retain_body(k + 4, edges):
                    result.add(canonical(k + 4, edges))
    return result


def test_parent_closure(bodies):
    tried = kept = 0
    for child in bodies:
        k = max(max(e) for e in child) - 3
        mapping = (4, 5, 2, 3) + tuple(range(6, 6 + k))
        central = {edge(mapping[a], mapping[b]) for a, b in child} | {(0, 4), (1, 5)}
        pairs = [(4, 5), (2, 4), (2, 5), (3, 4), (3, 5)]
        for choice in range(32):
            extra = {e for i, e in enumerate(pairs) if choice & (1 << i)}
            for forbidden_port in [None, 2, 3, 4, 5]:
                n = 6 + k
                fringe = set()
                if forbidden_port is not None:
                    fringe = {(v, n) for v in (2, 3, 4, 5) if v != forbidden_port}
                    n += 1
                tried += 1
                kept += retain_body(n, central | extra | fringe)
    print(f"distinct-head parents of retained children examined={tried} retained={kept}")
    assert not kept


def assembly(bodies):
    # Two equal star types already give a square. Each triple singleton intersects
    # any other triple and each four-foot star in >=2; for a double star, a
    # specified triple contains both ends of one of its two neighbor pairs.
    doubles = [body for body in bodies if max(max(e) for e in body) == 5]
    singles = [tuple((i, 4) for i in group) for r in (3, 4) for group in combinations(PORTS, r)]
    families = [(s,) for s in singles] + [group for r in range(4) for group in combinations(doubles, r)]
    counts = Counter()
    examples = {}
    for group in families:
        edges = set()
        n = 4
        for body in group:
            remap = lambda v: v if v < 4 else n + v - 4
            edges.update(edge(remap(a), remap(b)) for a, b in body)
            n += max(max(e) for e in body) - 3
        for mask in range(16):
            physical = edges | {edge(*pair) for j, pair in enumerate(ARMS) if mask & (1 << j)}
            if not three_connected(n, physical | {(0, 2), (1, 3)}):
                continue
            adj = neighbors(n, physical)
            options = arms(adj)
            rooted = any(len(set().union(*(set(bits(s)) for s in pack))) == sum(s.bit_count() for s in pack)
                         for pack in product(*options))
            short = dyadics(adj)
            if short:
                key = 'dyadic'
            else:
                totals = {4 + a.bit_count() + b.bit_count() for left, right in ((0, 1), (2, 3))
                          for a in options[left] for b in options[right] if not a & b}
                base = min(totals)
                d = gcd(*(v - base for v in totals))
                key = 'gcd' + str(d)
                examples.setdefault(key, (sorted(physical), sorted(totals)))
                assert d in (1, 2)
            counts['all', key] += 1
            counts['rooted', key] += int(rooted)
    print("3connected caps with unrestricted physical edges", sorted(counts.items()))
    for key, example in sorted(examples.items()):
        print(key, 'example edges and marked spectrum', example)


if __name__ == '__main__':
    survivors = unconstrained_small()
    print("body search without grammar, interior size 1..3", sorted(survivors))
    assert len(survivors) == 4
    test_parent_closure(survivors)
    assembly(survivors)
