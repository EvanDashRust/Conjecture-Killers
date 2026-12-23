"""Small switch checks for permutation_rungs.md using physical paths.

Construct the top with marked intervals. Delete their open interior
vertices and install the two actual links to each bottom arc. Test an
ordinary walk from the first top site and check it uses every edge.
The circular-order deduction on six labels is checked separately.
"""

from itertools import permutations


def single_path(cuts):
    edges = []
    ends = {}
    previous = "start"
    for j, (a, b) in enumerate(cuts):
        left, right = ("l", j), ("r", j)
        edges.append((previous, left))
        for hub, tip in ((a, left), (b, right)):
            r = (hub, tip)
            ends.setdefault(hub, []).append(r)
            edges.append((tip, r))
        previous = right
    edges.append((previous, "end"))
    for i, tips in enumerate(ends.values()):
        x, y = tips
        inner = ("m", i)
        edges.extend(((x, inner), (inner, y)))
    adj = {}
    for u, v in edges:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    assert all(len(star) == 1 + (v not in ("start", "end"))
               for v, star in adj.items())
    current, seen = "start", set()
    while current != "end":
        assert current not in seen
        seen.add(current)
        current, = [v for v in adj[current] if v not in seen]
    return len(seen) == len(edges)


def row_order(order, row):
    names = [t[1] for t in order if t[0] == row]
    pos = names.index("a")
    return "".join(names[pos:] + names[:pos])


def main():
    assert single_path(["zz"])
    assert single_path(["xy", "xy"])
    assert single_path(["ab", "xa", "xb"])
    assert not single_path(["ab", "xb", "xa"])
    edges = ["xa", "ya", "yb", "xb"]
    for rest in permutations(edges[1:]):
        seq = [edges[0], *rest]
        assert single_path(seq) == (seq != edges and seq != [edges[0], *edges[:0:-1]])
    counts = [0, 0]
    for perm in permutations(["xb", "xc", "ya", "yb", "yc"]):
        order = ["xa", *perm]
        for omit in "abc":
            if single_path([t for t in order if t[1] != omit]):
                counts[0] += 1
                break
        else:
            assert row_order(order, "x") != row_order(order, "y")
            counts[1] += 1
    assert sum(counts) == 120 and all(counts)
    print("physical switches OK")
    print(f"six-label orders: {counts[0]} have a switch, {counts[1]} require opposite orders")


if __name__ == "__main__":
    main()
