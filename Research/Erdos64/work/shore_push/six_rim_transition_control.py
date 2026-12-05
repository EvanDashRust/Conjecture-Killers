"""Independent physical replay for the six-socket transition obstruction."""

from itertools import product


ROTATIONS = {
    "v": ("vx0", "vx1", "vz0", "vy0", "vy1", "vz1", "vx2"),
    "x": ("vx0", "xy0", "xz0", "vx1", "xy1", "vx2", "xz1"),
    "y": ("vy0", "xy0", "yz0", "vy1", "xy1", "yz1"),
    "z": ("vz0", "xz0", "yz0", "vz1", "xz1", "yz1"),
}
STAR = {"vx0", "vx1", "vy0", "vy1", "vz0", "vz1"}


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def site(rim, i):
    return rim + str(i)


def make_graph():
    rims, incidences = {}, {}
    for rim, rotation in ROTATIONS.items():
        order = len(rotation)
        rims[rim] = [edge(site(rim, i), site(rim, (i + 1) % order))
                     for i in range(order)]
        for i, label in enumerate(rotation):
            incidences.setdefault(label, []).append(site(rim, i))
    joins = {label: edge(*ends) for label, ends in incidences.items()}
    return rims, joins


def adjacency(edges):
    neighbors = {}
    for u, v in edges:
        neighbors.setdefault(u, set()).add(v)
        neighbors.setdefault(v, set()).add(u)
    return neighbors


def components(neighbors):
    unseen = set(neighbors)
    parts = []
    while unseen:
        part = {min(unseen)}
        queue = list(part)
        unseen.difference_update(part)
        while queue:
            u = queue.pop()
            new = neighbors[u] & unseen
            unseen.difference_update(new)
            part.update(new)
            queue.extend(new)
        parts.append(part)
    return parts


def rim_state(rim, rim_edges, state):
    selected = state
    output = set()
    for i, label in enumerate(ROTATIONS[rim]):
        if label in STAR:
            selected ^= 1
        if selected:
            output.add(rim_edges[i])
    assert selected == state
    return output


def cycles_of_length(neighbors, length):
    def extend(path):
        if len(path) == length:
            if path[0] in neighbors[path[-1]] and path[1] < path[-1]:
                yield tuple(path)
            return
        for v in sorted(neighbors[path[-1]]):
            if v > path[0] and v not in path:
                yield from extend(path + [v])

    for u in sorted(neighbors):
        yield from extend([u])


def cycle_edges(cycle):
    return {edge(u, v) for u, v in zip(cycle, cycle[1:] + cycle[:1])}


def main():
    rims, joins = make_graph()
    edges = set(joins.values()).union(*rims.values())
    neighbors = adjacency(edges)
    assert len(neighbors) == 26 and len(edges) == 39
    assert all(len(n) == 3 for n in neighbors.values())
    # Explicit K5 minor. Each of these physical branch sets is connected.
    branch_sets = [{v for v in neighbors if v.startswith(i)} for i in "vyz"]
    branch_sets.extend([{site("x", i) for i in range(3)},
                        {site("x", i) for i in range(3, 7)}])
    assert len(set.union(*branch_sets)) == sum(map(len, branch_sets)) == 26
    for i, block in enumerate(branch_sets):
        assert len(components({v: neighbors[v] & block for v in block})) == 1
        for other in branch_sets[:i]:
            assert any(neighbors[v] & other for v in block)
    print("order 26, size 39, cubic; K5 minor by five explicit branch sets")
    # At each socket the incident rim edges satisfy a parity equation. Once
    # its incoming first bit is specified the whole rim is uniquely fixed.
    counts = []
    for choices in product((0, 1), repeat=4):
        physical = {joins[label] for label in STAR}
        for rim, state in zip(ROTATIONS, choices):
            physical.update(rim_state(rim, rims[rim], state))
        used = adjacency(physical)
        assert all(len(n) == 2 for n in used.values())
        counts.append(len(components(used)))
    assert counts == [2] * 16
    print("all 16 fixed-link physical even subgraphs give exactly two simple cycles")
    assert not any(cycles_of_length(neighbors, 4))
    print("square-free")
    cycles = list(cycles_of_length(neighbors, 8))
    for i, c in enumerate(cycles):
        for d in cycles[:i]:
            if cycle_edges(c).isdisjoint(cycle_edges(d)):
                print("edge-disjoint physical C8:", " ".join(c), "|", " ".join(d))
                return
    raise AssertionError("expected edge-disjoint eight-cycles")


if __name__ == "__main__":
    main()
