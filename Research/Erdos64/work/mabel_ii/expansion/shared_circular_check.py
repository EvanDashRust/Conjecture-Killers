"""Exact linear and physical checks for shared_circular_gap/strict.md."""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx
import z3 as Z

stats = Counter()
random = Random(644101)


def satproof(name, conditions, *outcomes):
    s = Z.Solver()
    s.add(*conditions)
    state = s.check()
    if name == "impossible range":
        assert state == Z.unsat
        stats["excluded coordinate ranges"] += 1
    else:
        assert state == Z.sat, name
    for conclusion in outcomes:
        s.push()
        s.add(Z.Not(conclusion))
        state = s.check()
        if state != Z.unsat:
            raise AssertionError((name, conclusion, state, s.model()))
        s.pop()
        stats["exact rational implications"] += 1


def band(s, radius):
    return Z.And(s >= -radius, s <= radius)


def circ(x, y):
    diff = Z.Abs(x-y)
    return Z.If(2*diff <= 3, diff, 3-diff)


eps = Z.Q(1, 10**12)
alpha = 3000*eps
beta = 30*alpha
chi = 50*beta
one_tenth = Z.Q(1, 10)
eleven = Z.Q(11, 100)
a, x, t, d, b, r, D, f, c, y, u, v, w, h, P, p, q, j, l, z = Z.Reals(
    'a x t d b r D f c y u v w h P p q j l z')
base = [h >= 1-eps, h <= 3, w >= 0, w <= eps]


def allowed(s):
    return Z.And(s >= 0, Z.Or(s <= w, s >= h))


# Circular rotation for the non-strict estimate, in arbitrary units.
m, H, W, price, span = Z.Reals("m H W price span")
rot = [m > 0, W >= 0, H > 2*W, D >= H+r, D+r <= m-H, r >= 1,
       span >= D, price >= 1, span-price >= H, span+price <= m-H,
       2*d > D+r-H+W, 2*d < D+r+2*H-m]
satproof("rotating cycle", rot, d > 0, d < D, D < span+d, span+d < m,
         2*d+span-D-r-price > W, 2*d+span-D-r-price < H)

d0 = (D+r-h+w)/2
data = base + [D >= h+r, D+r <= 3-h, r >= 0, d >= d0+eps, d <= d0+1001*eps,
               f >= D, f <= 3-D, p >= 0, f >= h+p, f+p <= 3-h]
s = 2*d + f-D-r-p
satproof("first order", data, d0 >= 0, d0 < Z.Q(51, 100),
         d < D, d+f > D, d+f < 3, s > w)
satproof("first price", data+[allowed(s)], band(D-1, alpha), r <= alpha)

data = base + [a >= alpha, a <= Z.Q(1, 100000), band(D-1, a),
               r >= 0, r <= a, u >= 10*a, 5*u <= 1, p >= 0,
               y >= u+h+p, y <= u+3-h-p]
s = u+y-D-r-p
satproof("left crossing", data, u < D, D < y, y < 3, s > w)
satproof("left price", data+[allowed(s)], band(y-2, u-p+2*a))

data = base + [a >= alpha, a <= Z.Q(1, 100000), band(D-1, a),
               r >= 0, r <= a, u >= 10*a, 5*u <= 1, t >= 10*a, 5*t <= 1,
               p >= 0, q >= 0, band(y-2, u-p+2*a), band(z-2, t-q+3*a)]
s = u+t+z-y-r-p-q
satproof("triple ordering", data+[y < z], 0 < u, u < D-t, D-t < D,
         D < y, z < 3, s >= 2*(z-y)-6*a, s < h)
data.append(Z.Implies(y < z, allowed(s)))
satproof("triple bound", data, z <= y+4*a,
         Z.Implies(t <= 11*a, y >= 2-18*a),
         Z.Implies(u <= 11*a, z <= 2+18*a))
satproof("second anchor", data+[t <= 11*a], band(D-t-1, 12*a),
         band(z-2, 14*a), band(z-(D-t)-1, 30*a), q <= 30*a)
data = base + [x >= one_tenth, x <= eleven, t >= one_tenth, t <= eleven,
               p >= 0, q >= 0, band(y-2, x-p+2*alpha), y >= 2-18*alpha,
               band(b-2, 14*alpha), band(c, t-q+4*beta), c <= 19*beta]
s = x-c+y-b+t-p-q
satproof("external ordering", data, c < x, x < b-t, b-t < y, y < c+3,
         s < h, s <= 2*(x+t)+8*beta, s >= 2*Z.If(y > 2, y-2, 0)
         + 2*Z.If(c < 0, -c, 0)-6*beta)
data.append(allowed(s))
satproof("external parameters", data, band(y-2, chi), band(c, chi),
         band(q-t, chi), band(p-x, chi), band(b-2, chi))
satproof("all original options", data+[P >= 0, s+p >= P],
         P <= x+4*chi, circ(x, y)-P > w)

A, B = j+l, p-j+l
core = base + [x >= one_tenth, x <= eleven, band(y-2, chi), band(p-x, chi),
               band(c, chi), band(q-u, chi), band(b-2, chi), u >= one_tenth,
               u <= eleven, t >= 0, t < 3, j >= 0, j <= p, l >= 0,
               allowed(circ(t, x)-A), allowed(circ(t, y)-B)]
satproof("at y", core+[band(t-2, chi)], band(j-x, 3*chi))
core += [Z.Not(band(t-2, chi)), A >= circ(t, x)-w]
satproof("at zero", core+[circ(0, t) <= 5*chi], B <= 7*chi, band(j-x, 8*chi))
mid = core + [t > 5*chi, t < Z.Q(3, 2)+x]
s = t-c+y-b+u-B-q
satproof("new external cycle", mid, c < t, t < b-u, b-u < y, y < c+3,
         band(s-t+B, 4*chi))
satproof("right part", mid+[t >= x, allowed(s)], band(s-2*j, 6*chi), j <= 4*chi)
satproof("left part", mid+[t < x, allowed(s)], band(s-2*(t-x+j), 6*chi),
         x-t-j >= 0, x-t-j <= 3*chi)
satproof("impossible range", core+[t >= Z.Q(3, 2)+x, t < 2-chi], False)
satproof("last class", core+[t > 2+chi, t < 3-5*chi],
         circ(t, y) < h, band(B-(t-2), 2*chi), band(j-(Z.Q(5, 2)+x-t), 2*chi),
         l >= Z.Q(1, 2)-3*chi, t >= Z.Q(5, 2)-3*chi, t <= Z.Q(5, 2)+x+2*chi)
satproof("final order", [x >= one_tenth], x > 83*chi)


def distance(n, x, y):
    return min(abs(x-y), n-abs(x-y))


def tree_test(G, S, C, contacts, W):
    n, sites = len(S), set(S)
    D, x, y = max((distance(n, x, y), x, y) for x, y in combinations(contacts, 2))
    if (y-x) % n != D:
        x, y = y, x
    K = G.subgraph(C | {S[x], S[y]}).copy()
    if K.has_edge(S[x], S[y]):
        K.remove_edge(S[x], S[y])
    rail = nx.shortest_path(K, S[x], S[y])
    p = len(rail)-1
    sigma = D-p
    open_rail = set(rail[1:-1])
    coord = {s: i for i, s in enumerate(rail)}
    others = contacts-{x, y}
    records = {(u, coord[v], 1) for u in others for v in G[S[u]] if v in open_rail}
    for region in nx.connected_components(G.subgraph(C-open_rail)):
        names = [u for u in others if set(G[S[u]]) & region]
        if not names:
            continue
        u = min(names)
        for v in open_rail & set(nx.node_boundary(G, region)):
            L = G.subgraph(region | {S[u], v}).copy()
            if L.has_edge(S[u], v):
                L.remove_edge(S[u], v)
            records.add((u, coord[v], nx.shortest_path_length(L, S[u], v)))
    offsets = [set(), set()]
    # Duplicate label/coordinate pairs need only one record.
    for (u, k), ell in {(u, k): ell for u, k, ell in records}.items():
        d = (u-x) % n
        side = int(d > D)
        t, A = (n-d, n-D) if side else (d, D)
        assert distance(n, x, u) == t and distance(n, y, u) == A-t
        assert ell <= t-k <= A-p-ell
        assert abs(2*(t-k)-(A-p)) <= W
        assert t-k not in offsets[side]
        offsets[side].add(t-k)
        stats["offset records"] += 1
    assert len(offsets[0]) <= max(sigma-1, 0)
    assert len(offsets[1]) <= W+1


def graph_test(G):
    if len(G) < 3 or not nx.is_biconnected(G):
        return
    cycles = list(nx.simple_cycles(G))
    S = max(cycles, key=len)
    n = len(S)
    savings = sorted({n-len(cy) for cy in cycles})
    fees = []
    for C in nx.connected_components(G.subgraph(set(G)-set(S))):
        contacts = {i for i, x in enumerate(S) if set(G[x]) & C}
        pay = {}
        for i, k in combinations(sorted(contacts), 2):
            P = G.subgraph(C | {S[i], S[k]}).copy()
            if P.has_edge(S[i], S[k]):
                P.remove_edge(S[i], S[k])
            span = distance(n, i, k)
            routes = list(nx.all_simple_paths(P, S[i], S[k]))
            for path in routes:
                price = len(path)-1
                assert span-price in savings and n-span-price in savings
            pay[i, k] = span-min(len(path)-1 for path in routes)
        fees.append((C, contacts, pay))
    for W, H in zip(savings, savings[1:] + [n]):
        if H <= 2*W:
            continue
        inactive = set()
        for C, contacts, pay in fees:
            if max(pay.values()) <= W:
                tree_test(G, S, C, contacts, W)
                stats["small components"] += 1
                continue
            large = {v for (a, b), value in pay.items() if value >= H for v in (a, b)}
            money = contacts-large
            for a, b in combinations(money, 2):
                if distance(n, a, b)*4 <= H:
                    assert distance(n, a, b) <= W
            inactive.update(money)
            stats["crossing components"] += 1
        for a, b in combinations(inactive, 2):
            if distance(n, a, b)*4 <= H:
                assert distance(n, a, b) <= W
        stats["tested gaps"] += 1


for g in nx.graph_atlas_g():
    graph_test(g)
for _ in range(140):
    n = random.randint(5, 13)
    g = nx.cycle_graph(n)
    for i in range(random.randrange(1, 8)):
        g.add_edges_from((n+i, v) for v in random.sample(range(n), random.randint(2, 3)))
    graph_test(g)

# Trees hanging from a rail with spokes of different lengths. The
# cyclic contact spacing alone makes its original cycle longest.
for _ in range(160):
    k = random.randint(3, 10)
    spacing = 20
    G = nx.cycle_graph(k*spacing)
    S = list(G)
    C = set()
    prices = []
    for i in range(k):
        ell = random.randint(1, 8)
        prices.append(ell)
        arc = [i*spacing] + [(i, j) for j in range(ell-1)] + ["hub"]
        C.update(arc[1:])
        nx.add_path(G, arc)
    W = max(distance(len(S), i*spacing, j*spacing) - prices[i] - prices[j]
            for i, j in combinations(range(k), 2))
    tree_test(G, S, C, {i*spacing for i in range(k)}, W)
    stats["tree cases"] += 1

# The three-ear order of the strict proof and both two-ear closures.
for n in range(8, 15):
    for a, b, c, d, e, f in combinations(range(n), 6):
        G = nx.cycle_graph(n)
        G.add_edges_from([(a, d), (b, e), (c, f)])
        paths = [
            ([a] + list(range(d, e+1)) + list(range(b, c+1))
             + list(range(f, n)) + list(range(a+1)), b-a+d-c+f-e-3),
            ([a] + list(range(d, b-1, -1)) + list(range(e, n))
             + list(range(a+1)), b-a+e-d-2),
            (list(range(a, b+1)) + list(range(e, d-1, -1))
             + [a], n-(b-a)-(e-d)-2)]
        for P, saving in paths:
            assert len(P)-1 == n-saving
            assert P[0] == P[-1] and nx.is_simple_path(G, P[:-1])
            assert G.has_edge(P[-2], P[-1])
            stats["simple alternating cycles"] += 1
for k in sorted(stats):
    print(k, stats[k])
