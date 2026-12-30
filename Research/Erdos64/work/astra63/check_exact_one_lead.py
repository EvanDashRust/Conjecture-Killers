"""Finite checks on connector counts for the one-lead six-cycle test.

Each raw pole is one symbolic edge counting twice at each endpoint.
This counts projected circuits only. No existence of a pole is claimed.
"""
from itertools import combinations, product

positions = (1, 2, 4, 5)
names = "ABCD"


def evaluate(is_direct):
    # Edge fields are endpoints, label index (or None) and whether a
    # symbolic pole is inserted. A direct edge is an actual unit step.
    edges = [(0, 2, None, False), (1, 3, None, False)]
    order = 4
    arm_leads = []
    for i, direct in enumerate(is_direct):
        left, right = (0, 1) if i < 2 else (2, 3)
        if direct:
            arm_leads.append(0)
            if i == 3:
                edges.append((left, order, None, False))
                left = order
                order += 1
            edges.append((left, right, i, False))
        else:
            arm_leads.append(1 if i == 0 else 2)
            edges.append((left, order, None, False))
            edges.append((order, order+1, i, True))
            order += 2
            if i == 3:
                edges.append((right, order, None, False))
                right = order
                order += 1
                edges.append((order-2, right, None, False))
            else:
                edges.append((order-1, right, None, False))

    graph = [[] for _ in range(order)]
    degrees = [0] * order
    assert len({frozenset((x, y)) for x, y, _, _ in edges}) == len(edges)
    for j, (x, y, _, raw) in enumerate(edges):
        assert x != y
        for a, b in ((x, y), (y, x)):
            graph[a].append((b, j))
            degrees[a] += 1 + raw
    assert min(degrees) == 2 and degrees.count(2) == 1
    assert order - 2*sum(row[3] for row in edges) == 5

    circuits = set()

    def visit(path, taken):
        for y, j in graph[path[-1]]:
            if y == path[0] and len(path) >= 3:
                circuits.add(tuple(sorted(taken+[j])))
            elif y > path[0] and y not in path:
                visit(path+[y], taken+[j])
    for x in range(order):
        visit([x], [])
    seen = {}
    for circuit in circuits:
        pair = tuple(sorted(edges[j][2] for j in circuit
                            if edges[j][2] is not None))
        assert len(pair) == 2 and pair not in seen
        i, j = pair
        offset = len(circuit) - 2 - arm_leads[i] - arm_leads[j]
        gap = positions[j] - positions[i]
        assert offset in {gap, 6-gap}
        seen[pair] = offset
    assert len(circuits) == 6 and set(seen) == set(combinations(range(4), 2))
    return tuple(seen[k] for k in sorted(seen))


if __name__ == "__main__":
    print("arms", *(names[i]+names[j] for i,j in combinations(range(4), 2)))
    for row in product((False, True), repeat=3):
        status = (False,) + row
        fees = evaluate(status)
        assert fees == (1, 3, 4, 2, 3, 1)
        print("".join("U" if direct else "P" for direct in status), *fees)
