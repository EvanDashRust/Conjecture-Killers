"""Three-port exact seam controls. Uses actual simple-cycle enumeration."""
from itertools import combinations, permutations, product

import networkx as nx


def menus(g, avoid=False):
    return [sorted({len(p)-1 for p in nx.all_simple_paths(g, u, v) if not avoid or x not in p})
            for x in range(3)
            for u, v in [tuple(set(range(3))-{x})]]


def dyadic(i):
    return i >= 4 and i & (i-1) == 0


def caps():
    out = []
    for g in nx.graph_atlas_g():
        if 3 <= len(g) <= 6 and nx.is_connected(g):
            if min(dict(g.degree()).values()) >= 2:
                if any(dyadic(len(c)) for c in nx.simple_cycles(g)):
                    continue
                out.append(g)
    # Add small trees for an independent switch-pattern control.
    out.extend([nx.path_graph(4), nx.star_graph(3), nx.path_graph(5)])
    # Two simultaneous passages can falsely concatenate across a shared third
    # vertex. After three identifications these two paths yield a triangle and
    # a pentagon meeting just at vertex 2, but their end-to-end sum is eight.
    out += [nx.path_graph([0, 2, 3, 1]), nx.path_graph([0, 3, 2, 4, 5, 1])]
    return out


def controls():
    records = 0
    strict = 0
    mismatch = 0
    for a, b in product(caps(), repeat=2):
        ma, mb = menus(a), menus(b)
        aa, bb = menus(a, True), menus(b, True)
        for perm in permutations(range(3)):
            hit = [[any(dyadic(x+y+d) for x in ma[i] for y in mb[perm[i]])
                    for d in range(3)] for i in range(3)]
            for p in product((0, 1), repeat=3):
                if any(p[i] == p[j] == 0 and a.has_edge(i, j) and
                       b.has_edge(perm[i], perm[j])
                       for i, j in combinations(range(3), 2)):
                    continue
                possible = any(hit[i][sum(p)-p[i]] for i in range(3))
                mapping = {x: len(a)+x for x in b}
                for i, j in enumerate(perm):
                    if not p[i]:
                        mapping[j] = i
                g = nx.compose(a, nx.relabel_nodes(b, mapping))
                for i, j in enumerate(perm):
                    if p[i]:
                        g.add_edge(i, mapping[j])
                actual = any(dyadic(len(c)) for c in nx.simple_cycles(g))
                assert not actual or possible
                refined = any(dyadic(x+y+sum(p)-p[i])
                              for i, j in enumerate(perm)
                              for x in ma[i] for y in mb[j]
                              if p[i] or x in aa[i] or y in bb[j])
                assert refined == actual
                if sum(p) == 3:
                    assert possible == actual
                    strict += 1
                mismatch += possible != actual
                records += 1
    assert mismatch > 0
    print("Legal seam comparisons:", records, "all-edge comparisons:", strict)
    print("Overestimates from independent paths after identification:", mismatch)


def binary_tests():
    cases = 0
    for arr in product((0, 1), repeat=9):
        M = [arr[i*3:i*3+3] for i in range(3)]
        mixed = all(any(M[i][sum(p)-p[i]] for i in range(3))
                    for p in product((0, 1), repeat=3) if 0 < sum(p) < 3)
        c = [i for i in range(3) if M[i][1]]
        condition = (len(c) >= 2 or
                     all(M[i][0] and M[i][2] for i in (c or range(3))))
        assert mixed == condition
        hits = all(any(M[i][j] for i, j in enumerate(p))
                   for p in permutations(range(3)))
        hall = (any(all(row) for row in M) or
                any(all(row) for row in zip(*M)) or
                any(all(M[i][j] for i in a for j in b)
                    for a, b in product(combinations(range(3), 2), repeat=2)))
        assert hits == hall
        cases += 1
    print("Complete Hall and mixed offset truth tables:", cases)


if __name__ == "__main__":
    binary_tests()
    controls()
