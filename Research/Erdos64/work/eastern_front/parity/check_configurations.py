"""Compare a fixed packing with binary endpoint configurations at length 8.

No external packages. Vertices 2*i and 2*i+1 form a pendant arm on the
i-th of five consecutive zero-layer vertices. The owner has index 15.
A free contact at every non-owner site is an additional distinct leaf.
The examples are tests of local rules, not proposed counterexamples.
"""
from collections import defaultdict
from itertools import combinations


def routes(mask):
    adj = {v: set() for v in range(16)}

    def link(u, v):
        adj[u].add(v)
        adj[v].add(u)

    for i in range(5):
        link(2*i, 2*i+1)
        link(2*i, 10+i)
        if i:
            link(i+9, 10+i)
    for i in range(10):
        if mask >> i & 1:
            link(i, 15)
    free = set(range(10)) - adj[15]
    paths = []
    for u in free:
        stack = [(u,)]
        while stack:
            p = stack.pop()
            if len(p) == 7:
                if p[-1] in free and u < p[-1]:
                    paths.append(p)
            else:
                stack.extend(p+(v,) for v in adj[p[-1]] - set(p))
    # Every physical cycle uses the owner since the rest is a tree.
    stack = [(15,)]
    cycle_lengths = set()
    while stack:
        p = stack.pop()
        if len(p) >= 3 and 15 in adj[p[-1]]:
            cycle_lengths.add(len(p))
        stack.extend(p+(v,) for v in adj[p[-1]] - set(p))
    if any(length & (length-1) == 0 for length in cycle_lengths):
        raise ValueError("a forbidden cycle occurs in the interior")
    return sorted(paths), sorted(cycle_lengths)


def bits(points):
    return sum(1 << i for i in set(points))


def configurations(paths):
    known = {(0, 0): []}
    for p in paths:
        e, b = bits([p[0], p[-1]]), bits(p)
        for (mask, used), packing in list(known.items()):
            if used & b == 0:
                known[mask | e, used | b] = packing + [p]
    return {mask: value for (mask, _), value in known.items()}


def old_weight(paths):
    """Maximum weight of everywhere-disjoint labels of sizes two and three."""
    supports = defaultdict(set)
    labels = {}
    for p in paths:
        supports[p[0], p[-1]].add(bits(p))
        labels[bits(p)] = 1
    for i, j, k in combinations(range(10), 3):
        for a in supports[i, j]:
            for b in supports[i, k]:
                for c in supports[j, k]:
                    labels[a | b | c] = 2
    available = {0: 0}
    for region, weight in labels.items():
        for used, value in list(available.items()):
            if not used & region:
                available[used | region] = max(available.get(used | region, 0), value+weight)
    return max(available.values())


def separator_degree(configs, size=10):
    """Least degree of a polynomial picking out the empty configuration.

    Row-reduce monomial evaluations, inserting rows in order of degree.
    Bit zero of a row represents the empty configuration.
    """
    rows = {}
    masks = sorted(configs)
    if masks[0] != 0:
        raise ValueError("missing empty configuration")
    for degree in range(size+1):
        for term in combinations(range(size), degree):
            monomial = bits(term)
            row = bits(i for i, c in enumerate(masks) if c & monomial == monomial)
            while row:
                lead = row.bit_length() - 1
                if lead == 0:
                    return degree
                if lead not in rows:
                    rows[lead] = row
                    break
                row ^= rows[lead]
    raise ValueError("no separator")


def verify(mask, ports, local_masks, k):
    paths, cycles = routes(mask)
    configs = configurations(paths)
    previous = old_weight(paths)
    actual = separator_degree(configs)
    if previous != k-1 or actual != k:
        raise ValueError((previous, actual))
    print("Owner sites", [i for i in range(10) if mask >> i & 1])
    print("Interior cycle lengths", cycles)
    print("Ordinary packing weight", previous, "minimum separator degree", actual)
    states = [bits(ports[i] for i in range(len(ports)) if a >> i & 1) for a in local_masks]
    for state in states:
        print([i for i in ports if state >> i & 1], configs[state])
    # Independently verify cancellation including the empty monomial.
    for degree in range(k):
        for term in combinations(range(10), degree):
            m = bits(term)
            if sum((c & m) == m for c in states) % 2:
                raise ValueError((mask, m))
    print("All moments below", k, "vanish.")


if __name__ == "__main__":
    verify(24, [1, 5, 9, 2, 6], [0, 3, 6, 12, 24, 17], 2)
    verify(89, [1, 2, 5, 8], [0, 3, 5, 6, 9, 10, 12, 15], 3)
