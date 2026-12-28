"""Independent finite checks of near_cover_tails.md and two_pair_equality.md.

Standard library only, Python 3.10+, assertions on. Distances and maxima
are computed from actual simple paths. No tree charges are used to compute
the two-pair test. The generated controls need not be genuine low cores.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement


def chain_lists():
    """Model the exceptional bridges as ordered gaps between layers.

    A region is a list of occupied layers, with multiplicities allowed.
    We keep every possible exceptional split into just one crossing region,
    even if not an edge cut in a specific signed tree. Two other regions
    strictly on opposite sides have no circuit together without a third.
    """
    out = Counter()
    choices = list(combinations_with_replacement(range(5), 2))
    choices += list(combinations_with_replacement(range(5), 3))
    for h in (2, 3):
        for row in combinations_with_replacement(choices, h):
            out["rows"] += 1
            occupied = set().union(*map(set, row))
            cuts = []
            for k in range(4):
                meeting = [i for i, r in enumerate(row) if min(r) <= k < max(r)]
                if len(meeting) == 1:
                    cuts.append((k, meeting[0]))
            for mask in range(1, 1 << len(cuts)):
                use = [c for j, c in enumerate(cuts) if mask >> j & 1]
                out["subsets"] += 1
                if not all(max(row[i]) <= k or min(row[i]) > k
                           for k, owner in use for i in range(h) if i != owner):
                    raise AssertionError("not a unique split")
                clean, impossible = [], False
                for k, owner in use:
                    other = set().union(*(set(r) for i, r in enumerate(row) if i != owner))
                    if min(other) <= k < max(other):
                        impossible = True
                        break
                    left = min(other) > k
                    sites = {x for x in row[owner] if (x <= k) == left}
                    if len(sites) > 1:
                        impossible = True
                        break
                    clean.append((left, owner, sites))
                if impossible:
                    continue
                out["surviving"] += 1
                credit = sum(not any(a < x <= b for x in occupied)
                             for (a, i), (b, j) in zip(use, use[1:]) if i == j)
                assert len(use) - credit <= 2
                out["both_ends_used"] += len(use) - credit == 2
                out["repeat_credit"] += credit
                for (k, _), (l, _) in zip(use, use[1:]):
                    assert k < l
                for (left, owner, loc), (left2, owner2, loc2) in zip(clean, clean[1:]):
                    if left == left2:
                        assert owner == owner2 and loc == loc2
                    else:
                        assert left and not left2
    assert out["both_ends_used"] and out["repeat_credit"]
    print("Tail check", dict(sorted(out.items())))


def graph(n, edges):
    g = [set() for _ in range(n)]
    for x, y in edges:
        assert x != y and y not in g[x]
        g[x].add(y)
        g[y].add(x)
    return g


def components(g, ban=None, edge=None):
    remaining = set(range(len(g))) - {ban}
    ans = []
    while remaining:
        root = remaining.pop()
        comp = {root}
        stack = [root]
        while stack:
            u = stack.pop()
            for v in g[u] & remaining:
                if edge and {u, v} == edge:
                    continue
                remaining.remove(v)
                stack.append(v)
                comp.add(v)
        ans.append(comp)
    return ans


def two_connected(g):
    return all(len(components(g, i)) == 1 for i in range(len(g)))


def lens(g):
    n = len(g)
    lo = [[n] * n for _ in g]
    hi = [[0] * n for _ in g]
    for x in range(n):
        stack = [(x, 1 << x, 0)]
        while stack:
            y, used, d = stack.pop()
            lo[x][y] = min(lo[x][y], d)
            hi[x][y] = max(hi[x][y], d)
            for v in g[y]:
                if not used >> v & 1:
                    stack.append((v, used | (1 << v), d + 1))
    return lo, hi


def pairings(a, b, c, d):
    yield (a, b), (c, d)
    yield (a, c), (b, d)
    yield (a, d), (b, c)


def central(g, lo, hi, out):
    for four in combinations(range(len(g)), 4):
        full = all(i in four or len(N) >= 3 for i, N in enumerate(g))
        for (a, b), (c, d) in pairings(*four):
            out["four_site_inputs"] += 1
            h = lo[a][c]
            if lo[a][d] == lo[b][c] == lo[b][d] == h and hi[a][b] == hi[c][d] == 2*h:
                out["cross_tight"] += 1
                if lo[a][b] + lo[c][d] > 2*h:
                    out["needs_degree"] += 1
                    assert not full

def branch_tests(g, lo, hi, bridge_cuts, out):
    V = range(len(g))
    for v in V:
        shortage = [max(0, 3 - len(a)) if i != v else 0 for i, a in enumerate(g)]
        if sum(shortage) > 4:
            continue
        pieces = components(g, ban=v)
        for q in (1, 2):
            for red in combinations_with_replacement(V, q):
                grey = [i for i in V for _ in range(shortage[i] - red.count(i))]
                z = len(grey)
                if z > 2:
                    continue
                out["branches"] += 1
                D = lo[v][red[0]] if q == 1 else lo[red[0]][red[1]]
                xi = 2 * D - sum(hi[v][x] for x in red)
                assert xi <= 3*z//2
                if z == 2:
                    out["two_greys"] += 1
                    separate = (len(set(red) - {v}) == 2 and
                                all(not any(x in p for x in red) or
                                    any(y in p for y in grey) for p in pieces))
                    if not bridge_cuts or separate:
                        assert xi <= 2
                        out["improved"] += 1
                    if xi == 3:
                        out["needs_geometry"] += 1


def compare(g, lo, hi, bridges, out):
    # For a near interval its smallest possible residual is ceil(max/2).
    # Compare the true shortest parity join against these forced charges.
    V = range(len(g))
    missing = sum(max(0, 3 - len(a)) for a in g)
    if missing > 6:
        return
    eligible = [(a, b) for a, b in combinations(V, 2)
                if hi[a][b] <= 2*lo[a][b]-2]
    for e, f in combinations(eligible, 2):
        a, b, c, d = *e, *f
        H = [set(a) for a in g]
        for x, y in e, f:
            H[x].add(y)
            H[y].add(x)
        marks = {v for v in V if len(H[v]) < 3}
        if len(marks) > 2 or not two_connected(H):
            continue
        if not any(marks <= {s, t} and all((s in A) != (t in A) for A in bridges)
                   for s, t in combinations(V, 2)):
            continue
        out["two_links"] += 1
        bill = min(lo[x][y] + lo[u][v] for (x, y), (u, v) in pairings(a, b, c, d))
        required = (hi[a][b]+1)//2 + (hi[c][d]+1)//2 + 1
        assert bill < required
        out["shortfall_one"] += bill == required-1


def graphs():
    counts = Counter()
    for n in range(3, 7):
        E = list(combinations(range(n), 2))
        for mask in range(1 << len(E)):
            if mask.bit_count() < n - 1:
                continue
            edges = [e for j, e in enumerate(E) if (mask >> j) & 1]
            g = graph(n, edges)
            # The only possible dyadic is a square at these orders.
            if any(len(g[i] & g[j]) >= 2 for i, j in E) or len(components(g)) != 1:
                continue
            counts["connected"] += 1
            lo, hi = lens(g)
            bridges = [c[0] for e in edges if len(c := components(g, edge=set(e))) > 1]
            branch_tests(g, lo, hi, bridges, counts)
            compare(g, lo, hi, bridges, counts)
            if two_connected(g):
                central(g, lo, hi, counts)

    # C12 at quarter marks needs the full-star condition.
    cycle = graph(12, [(x, (x+1) % 12) for x in range(12)])
    central(cycle, *lens(cycle), counts)
    # Four three-edge arms: the cross and maximum equalities
    # can hold without strictness of the opposite distance sum.
    K = graph(10, [(0, i) for i in range(2, 6)]
                    + [(i, i+4) for i in range(2, 6)]
                    + [(i, 1) for i in range(6, 10)])
    lo, hi = lens(K)
    a, b, c, d = 2, 3, 8, 9
    assert lo[a][c] == lo[a][d] == lo[b][c] == lo[b][d] == 3
    assert hi[a][b] == hi[c][d] == 6
    assert lo[a][b] + lo[c][d] == 4
    central(K, lo, hi, counts)
    assert counts["needs_degree"] and counts["improved"]
    print("Graph check", dict(sorted(counts.items())))


if __name__ == "__main__":
    assert __debug__
    chain_lists()
    graphs()
