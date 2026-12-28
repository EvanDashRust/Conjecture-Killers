"""Finite support checks for four_point_linkage.md. Python >= 3.9, stdlib.

The initial common cycle through marks 0,1 is two parallel edges.
Insert each new marked point 2,3 either on the existing structure
or via a new two-fan with first-hit attachments on it.  Newly created
unnamed sites are numbered from 4.  Each edge stands for an arbitrary
nonnegative path cost, so the final check compares multiplicities.
The enumeration records labelled edge multisets, without graph-isomorphism
quotienting.  This is a redundant check, independent of the hand cases.
"""

from itertools import combinations_with_replacement


def norm(edges):
    return tuple(sorted(tuple(sorted(e)) for e in edges))


def vertices(edges):
    return sorted(set().union(*map(set, edges)))


def subdivide(edges, j, x):
    a, b = edges[j]
    return norm(edges[:j] + edges[j + 1:] + ((a, x), (x, b)))


def points(edges):
    """Choose an existing vertex or a new interior point on any edge."""
    for v in vertices(edges):
        yield edges, v
    z = max(3, *vertices(edges)) + 1
    for j in range(len(edges)):
        yield subdivide(edges, j, z), z


def add_mark(edges, x):
    for v in vertices(edges):
        if v >= 4:
            yield norm(tuple(x if u == v else u for u in e) for e in edges)
    for j in range(len(edges)):
        yield subdivide(edges, j, x)
    for first, u in points(edges):
        # Includes both orders of attachment in the same old edge.
        for second, v in points(first):
            if u != v:
                yield norm(second + ((u, x), (x, v)))


def generate():
    records = {((0, 1), (0, 1))}
    for x in (2, 3):
        records = {new for old in records for new in add_mark(old, x)}
    return sorted(records)


def menus(edges):
    """Return path or linkage edge counts, one 4-bit digit per edge."""
    adj = [[] for _ in range(max(vertices(edges)) + 1)]
    for j, (a, b) in enumerate(edges):
        adj[a].append((b, 1 << (4 * j)))
        adj[b].append((a, 1 << (4 * j)))

    def paths(a, b, visited=0, price=0):
        visited |= 1 << a
        if a == b:
            yield visited, price
            return
        for v, unit in adj[a]:
            if not (visited >> v) & 1:
                yield from paths(v, b, visited, price + unit)

    first = {x for _, x in paths(0, 1)}
    second = {x for _, x in paths(2, 3)}
    links = {x + y for i, j in [(2, 3), (3, 2)]
             for u, x in paths(0, i) for v, y in paths(1, j) if not u & v}
    assert all([first, second, links])
    return first, second, links


def dominance(edges, choices, copies):
    """copies paths per maximum versus 2*copies linkages, edgewise."""
    assert copies in (1, 2)
    first, second, links = choices
    digits = sum(8 << (4 * j) for j in range(len(edges)))

    def sums(family, k):
        return {sum(t) for t in combinations_with_replacement(family, k)}

    large = {x + y for x in sums(first, copies) for y in sums(second, copies)}
    small = sums(links, 2 * copies)
    # Every component of large or small is in [0,4].  Consequently each
    # digit of 8 + large - small lies in [4,12], with no borrow or carry.
    return any((digits + a - b) & digits == digits for a in large for b in small)


def main():
    records = generate()
    one = two = 0
    for edges in records:
        choices = menus(edges)
        one += dominance(edges, choices, 1)
        two += dominance(edges, choices, 2)
    print(f"Labelled support records = {len(records)}")
    print(f"One path per maximum vs two linkages = {one}/{len(records)}")
    print(f"Two paths per maximum vs four linkages = {two}/{len(records)}")
    assert (len(records), one, two) == (444, 323, 444)

    for j in range(4, 41):
        d = 1 << j
        lower, upper = d - 4, 2 * d - 7
        assert upper == 2 * lower + 1
        assert d < lower + 5 <= upper + 5 < 2 * d
    print("Bare 10-cycle with one heavy antipodal chord passes for D=2^4..2^40")


if __name__ == "__main__":
    main()
