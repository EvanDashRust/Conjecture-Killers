"""Independent local mask checks for radial_pole and radial_no_spare.

The hand arguments do not rely on enumeration. Graphs built here test only
the decisive local motifs, allowing missing exterior contacts where stated.
"""
from collections import Counter
from itertools import combinations, product

T = Counter()


def matchings(nodes):
    """All partial pairings, including leaving any node single."""
    if not nodes:
        yield ()
        return
    yield from matchings(nodes[1:])
    for i in range(1, len(nodes)):
        for rest in matchings(nodes[1:i] + nodes[i + 1:]):
            yield ((nodes[0], nodes[i]),) + rest


def crosses(a, b):
    if not a:
        yield ()
        return
    yield from crosses(a[1:], b)
    for i in range(len(b)):
        for rest in crosses(a[1:], b[:i] + b[i + 1:]):
            yield ((a[0], b[i]),) + rest


def verify(label, edges, full=(), high=True):
    """Check literal cycles. No clique, closure or quotient moves."""
    g = {}
    for a, b in edges:
        assert a != b and b not in g.get(a, ())
        g.setdefault(a, set()).add(b)
        g.setdefault(b, set()).add(a)
    T[label, "tested"] += 1
    if any(len(g[v]) < 3 for v in full):
        T[label, "missing_degree"] += 1
        return
    if high and any(min(len(g[u]), len(g[v])) >= 4 for u, v in edges):
        T[label, "adjacent_high"] += 1
        return
    for length in (4, 8):
        if length > len(g):
            continue
        for start in g:
            stack = [(start,)]
            while stack:
                path = stack.pop()
                if len(path) == length:
                    if start in g[path[-1]]:
                        T[label, f"simple_C{length}"] += 1
                        return
                else:
                    stack.extend(path + (v,) for v in g[path[-1]] if v not in path)
    raise AssertionError((label, edges))


def pair_tests():
    # No third branch contributes a cross. Keep a possible merger contact
    # on only one side as a dangling edge to permit unshown outside stars.
    for m, n in product(range(2, 5), repeat=2):
        a = tuple(f"a{i}" for i in range(m))
        b = tuple(f"b{i}" for i in range(n))
        tree = (("o", "a"), ("o", "b")) + tuple((v[0], v) for v in a + b)
        for r, s in product((0, 1), repeat=2):
            j = (("a0", "j"),) * r + (("b0", "j"),) * s
            for h in matchings(a):
                for k in matchings(b):
                    leftovers = sum(v not in set(sum(h + k + j, ())) for v in a + b)
                    if leftovers:
                        continue
                    for w in crosses(a, b):
                        verify("pair", tree + j + h + k + w, a + b, high=False)
    # Binary split with one child on one side, two leaf children opposite.
    tree = (("p", "u"), ("p", "v"), ("u", "i"), ("v", "a"), ("v", "b"),
            ("i", "t"), ("a", "t"))
    for neighbor in ("a", "b"):
        for sib in ((), (("a", "b"),)):
            verify("split", tree + sib + (("i", neighbor),), "iab", high=False)


def cubic_tests():
    # At most one cross per pair, incident to the first W site in a branch.
    # A third, possibly unclean branch needs at most two displayed sites,
    # one for a cross and a possibly different one to feed a merger.
    parents = ("a", "b", "c")
    sides = tuple(combinations(range(3), 2))
    tree = tuple(("o", p) for p in parents)
    for sizes in product((1, 2), repeat=3):
        w = tuple(tuple(f"{p}{i}" for i in range(s)) for p, s in zip(parents, sizes))
        base = tree + tuple((v[0], v) for v in sum(w, ()))
        for jsize in (0, 2, 3):
            m = 3 if jsize == 2 else 2
            full = parents[:m] + sum(w[:m], ())
            siblings = tuple((u, v) for row in w[:m] for u, v in combinations(row, 2))
            for branches in combinations(range(3), jsize):
                for selected in product(*(w[i] for i in branches)):
                    j = tuple((v, "j") for v in selected)
                    for r in range(1, 4):
                        for pairs in combinations(sides, r):
                            if not all(i in sum(pairs, ()) for i in range(m)):
                                continue
                            h = tuple((w[i][0], w[k][0]) for i, k in pairs)
                            for k in matchings(parents):
                                verify("cubic", base + siblings + j + h + k, full)


def high_tests():
    # Partition the W path and possible isolated t into branches of size
    # one or two. Only the fact of at least four nonempty branches and
    # distinct merger members is used. No top siblings are needed.
    for ternary in (False, True):
        for k in range(2, 6):
            w = tuple(range(k + 1 + ternary))
            group = (0, k, k + 1) if ternary else (0, k)
            for pairs in matchings(w):
                if len(w) - len(pairs) < 4:
                    continue
                parent = {v: ("u", v) for v in w}
                for v, z in pairs:
                    parent[z] = parent[v]
                if len({parent[v] for v in group}) != len(group):
                    continue
                edges = tuple(("o", u) for u in set(parent.values()))
                edges += tuple((parent[v], v) for v in w)
                edges += tuple((v, "j") for v in group)
                edges += tuple((v, v + 1) for v in range(k))
                verify("high_path", edges, high=False)
    # Last six-site case. All pairings of the four singleton branches.
    base = tuple(("o", v) for v in "pABCD") + (("p", "x"), ("p", "y"))
    base += tuple((v.upper(), v) for v in "abcd") + (("a", "b"), ("c", "d"))
    base += tuple((v, "j") for v in "xab") + tuple((v, "k") for v in "ycd")
    for pairing in matchings("ABCD"):
        if len(pairing) == 2:
            verify("high_split", base + pairing, high=False)


def main():
    pair_tests()
    cubic_tests()
    high_tests()
    for name in sorted({name for name, category in T}):
        assert T[name, "tested"] == sum(T[n, c] for n, c in T if n == name and c != "tested")
        print(name, *(f"{k}={T[n, k]}" for n, k in sorted(T) if n == name))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use active assertions")
    main()
