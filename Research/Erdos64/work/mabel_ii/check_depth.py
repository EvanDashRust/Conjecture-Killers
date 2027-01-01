"""Independent tests of three exits, partial elimination and slot counts."""
from functools import cache
from itertools import combinations, product
from random import Random
import networkx as nx


def bits(s):
    while s:
        e = s & -s
        yield e.bit_length()-1
        s -= e


def masks(a):
    x = a
    while x:
        yield x
        x = (x-1) & a


def adjacency(g):
    return [sum(1 << j for j in g[i]) for i in range(len(g))]


def depths(adj):
    @cache
    def components(vs):
        out = []
        while vs:
            q = vs & -vs
            a = q
            while q:
                b = q & -q
                q -= b
                add = adj[b.bit_length()-1] & vs & ~a
                q |= add
                a |= add
            out.append(a)
            vs ^= a
        return out

    @cache
    def height(vs, marks):
        if not marks:
            return 0
        cs = components(vs)
        if len(cs) > 1:
            return max(height(x, marks & x) for x in cs)
        # Choices may be unmarked. d <= number of surviving marks.
        h = marks.bit_count()
        for v in bits(vs):
            if h == 1:
                break
            left = vs ^ (1 << v)
            h = min(h, 1+height(left, marks & left))
        return h
    return height


def marked_path_tests():
    graphs = pairs = checks = tight = 0
    for g in nx.graph_atlas_g():
        if len(g) < 3 or not nx.is_biconnected(g):
            continue
        graphs += 1
        td = depths(adjacency(g))
        all_sites = (1 << len(g))-1
        for x, y in combinations(g, 2):
            pairs += 1
            avoid = (1 << x) | (1 << y)
            inside = all_sites ^ avoid
            # Maximum length of a path visiting each single possible mark.
            best = [0]*len(g)
            for path in nx.all_simple_paths(g, x, y):
                for v in path[1:-1]:
                    best[v] = max(best[v], len(path)-1)
            for marks in masks(inside):
                longest = max(best[z] for z in bits(marks))
                h = td(inside, marks)
                assert longest >= h+1, (g.edges(), x, y, marks, h, longest)
                checks += 1
                tight += longest == h+1
    print("2-connected atlas graphs", graphs, "endpoint pairs", pairs)
    print("nonempty sets of internal marks", checks, "equalities", tight)


def good_attachments(adj, joins):
    # Every set of internal sites has >=3 different external neighbors.
    for vs in masks((1 << len(adj))-1):
        see = c = 0
        for v in bits(vs):
            see |= adj[v]
            c |= joins[v]
        if (see & ~vs).bit_count()+c.bit_count() < 3:
            return False
    return True


def path_lists(adj, joins):
    # Exactly three exterior labels. All simple paths per unordered pair.
    lists = [set() for _ in range(3)]

    def search(a, v, used, edges):
        for b in bits(joins[v]):
            if a < b:
                lists[a+b-1].add(edges)
        for w in bits(adj[v] & ~used):
            search(a, w, used | (1 << w), edges+((min(v,w),max(v,w)),))

    for v, into in enumerate(joins):
        for a in bits(into):
            search(a, v, 1 << v, ())
    assert all(lists)
    return lists


def budgets(ls, heavy, price):
    ds = [max(2+sum(price if e in heavy else 1 for e in path)
              for path in group) for group in ls]
    # Necessary perimeter and line length. Use best order on the line.
    ds.sort()
    return max(sum(ds), 2*ds[2]), max(ds[2], ds[0]+ds[1])


def marked_height(adj, heavy):
    a = adj[:]
    m = 0
    for x, y in sorted(heavy):
        v = len(a)
        a[x] ^= (1 << y) | (1 << v)
        a[y] ^= (1 << x) | (1 << v)
        a.append((1 << x) | (1 << y))
        m |= 1 << v
    return depths(a)((1 << len(a))-1, m)


def systems(g, rng):
    choices = []
    for v in g:
        d = max(0, 3-g.degree(v))
        choices.append([s for s in range(8) if s.bit_count() == d])
    if len(g) <= 5:
        yield from product(*choices)
    for _ in range(8):
        yield tuple(rng.choice(c) | rng.choice((0, 0, 1, 2, 4, 7))
                    for c in choices)
    yield tuple(7 for _ in g)


def exit_tests():
    rng = Random(725021)
    n = eq = marked = meets = sharp = 0
    examples = [g for g in nx.graph_atlas_g()
                if 0 < len(g) <= 6 and nx.is_connected(g)]
    examples.extend(nx.path_graph(j) for j in range(7,12))
    examples.extend(nx.star_graph(j) for j in range(6,11))
    examples.extend(nx.nonisomorphic_trees(8))
    for g in examples:
        adj = adjacency(g)
        sites = (1 << len(g))-1
        edges = sorted(tuple(sorted(e)) for e in g.edges)
        h = depths(adj)(sites, sites)
        if len(edges) <= 4:
            cases = [frozenset(edges[i] for i in bits(w))
                     for w in masks((1 << len(edges))-1)]
        else:
            cases = [frozenset(rng.sample(edges, min(k, len(edges))))
                     for k in (1, 3, 5, 7, 9)]
        hs = {f: marked_height(adj, f) for f in cases}
        for joins in sorted(set(systems(g, rng))):
            if not good_attachments(adj, joins):
                continue
            ls = path_lists(adj, joins)
            b, p = budgets(ls, set(), 1)
            assert b >= 3*(h+1) and p >= 2*(h+1), (adj,joins,b,p,h)
            n += 1
            eq += b == 3*(h+1)
            for f, ht in hs.items():
                for price in (2, 3, 11):
                    b, p = budgets(ls, f, price)
                    assert ht <= max(3, b//3-price+2), (adj,joins,b,f,price,ht)
                    assert ht <= max(3, (p+1)//2-price+2)
                    marked += 1
                    meets += ht >= 4
                    sharp += ht >= 4 and ht == b//3-price+2
    print("three-label exit systems", n, "sharp perimeters", eq)
    print("weighted systems", marked, "marked height >=4", meets,
          "tight at height >=4", sharp)


def three(g):
    return len(g) >= 4 and min(dict(g.degree()).values()) >= 3 and \
        nx.node_connectivity(g) >= 3


def split_graph(g, z):
    # Try every separating pair, check both recursive projections.
    count = 0
    for x, y in combinations(g, 2):
        parts = list(nx.connected_components(g.subgraph(set(g)-{x,y})))
        if len(parts) == 1:
            continue
        assert len(parts) == 2 and {x,y} <= z
        for s in parts:
            assert s & z
            h = g.subgraph(s | {x,y}).copy()
            h.add_edge(x,y)
            assert nx.is_biconnected(h)
            count += split_graph(h, z & set(h))
        count += 1
    if not count:
        assert len(g) == 3 or three(g)
    return count


def actual_marker():
    cases = splits = two = 0
    # In K4 minus st the two inner sites separate s and t, while
    # a shortest s,t path contains only one of them.
    diamond = nx.complete_graph(4)
    diamond.remove_edge(0,1)
    assert nx.number_connected_components(diamond.subgraph([0,1])) == 2
    assert not {2,3} <= set(nx.shortest_path(diamond, 0, 1))
    rng = Random(131842)
    for g in nx.graph_atlas_g():
        if not three(g):
            continue
        cycles = list(nx.simple_cycles(g))
        masks_c = [frozenset(tuple(sorted(uv)) for uv in zip(c,c[1:]+c[:1]))
                   for c in cycles]
        for e in g.edges():
            f = tuple(sorted(e))
            x = g.copy()
            x.remove_edge(*f)
            thru = [a-{f} for a in masks_c if f in a]
            real = [a for a in masks_c if f not in a]
            # Z must be a real cycle through s and t, with no marker.
            z = set().union(*min((a for a in real if set(f) <= set().union(*a)), key=len))
            cases += 1
            splits += split_graph(x, z)
            for _ in range(3):
                w = {tuple(sorted(k)): 1 if rng.randrange(4) else rng.randint(2,19)
                     for k in sorted(x.edges)}
                p = max(sum(w[k] for k in a) for a in thru)
                b = max(sum(w[k] for k in a) for a in real)
                assert sum(2*v>b for v in w.values()) <= 1
                if max(g.degree(t) for t in f) == 3:
                    assert sum(2*v>p for v in w.values()) <= 2
                    two += sum(2*v>p for v in w.values()) == 2
    print("openings", cases, "split choices including recursive", splits)
    print("weighted marker pairs of degree three with two exceptional slots", two)


def arithmetic():
    # Numerator at z=a/b of sum j^6 z^j, denominator (b-a)^7.
    for a,b,want in ((1,2,9366),(2,3,399630)):
        assert sum(c*a**i*b**(7-i) for i,c in
                   enumerate((0,1,57,302,302,57,1))) == want*(b-a)**7
    for p in range(1,65):
        assert 3**p <= 4*p**6*2**p
    for p in range(65,4097):
        assert 4*256*9366*(p+1)**2 < p**6
        assert (1+p*3**(p//2-1)) <= p**6*2**p
    for b in range(3,256):
        # Compare sqrt(2) and the cube root of 3 at integer exponents.
        assert 2**(3*b) <= 3**(2*b)
        assert (2*b*b+4*b**6+324*b*b*(2*b**6+399630)+32*b**10)*(b+1) \
            <= 2**32*(b+1)**11
    print("integer series, base prices 1..64, induction through 4096, order through 255")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    marked_path_tests()
    exit_tests()
    actual_marker()
    arithmetic()
