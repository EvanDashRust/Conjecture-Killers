"""Exact small tests of all-cycle localization, physical star cuts and joint routings."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(640106)
stats = Counter()


def bits(x):
    while x:
        a = x & -x
        yield a
        x ^= a


def subsets(x):
    y = x
    while True:
        yield y
        if not y:
            break
        y = (y-1) & x


def components(adj, mask):
    while mask:
        part = mask & -mask
        frontier = part
        while frontier:
            new = 0
            for u in bits(frontier):
                new |= adj[u]
            frontier = new & mask & ~part
            part |= frontier
        mask ^= part
        yield part


def nb(adj, mask):
    res = 0
    for x in bits(mask):
        res |= adj[x]
    return res & ~mask


def balanced(adj, full, s):
    return all(2*c.bit_count() <= full.bit_count() for c in components(adj, full ^ s))


def verify_pockets(g, adj, full, s, pockets):
    h = s.bit_count()
    for w, t in pockets:
        if not w & s:
            continue
        if 2*w.bit_count() <= len(g):
            assert (s & w).bit_count() + (s & t).bit_count() <= 2
        if w.bit_count() < h:
            choices = [(s & ~w) | x for x in subsets(t)]
            assert any(b.bit_count() == h and balanced(adj, full, b) for b in choices)
            stats["balance moves"] += 1


def mixed(adj, full, cycles, a, b):
    core = 0
    for c in cycles:
        if c & a and c & b:
            core |= c
    assert not (a | b) & ~core
    for p in bits(core):
        assert len(list(components(adj, core ^ p))) == 1
    for w in components(adj, full ^ core):
        t = nb(adj, w)
        assert t.bit_count() == 2 and not t & (a | b)
        stats["missed components"] += 1
    stats["mixed colorings"] += 1


def packing(a, b, s, cycles, k):
    # Backtrack through every endpoint choice, retaining all witnessing contacts.
    options = {}
    for x in bits(a):
        for y in bits(b):
            z = 0
            for c in cycles:
                if c & x and c & y:
                    z |= c & s
            options[x, y] = z
    best = 0
    def rec(r, t, used):
        nonlocal best
        if len(used) + min(r.bit_count(), t.bit_count()) <= best:
            return
        if not r or not t:
            best = max(best, len(used))
            return
        x = r & -r
        for y in bits(t):
            for z in bits(options[x, y]):
                if used.count(z) < k:
                    rec(r ^ x, t ^ y, used + (z,))
        rec(r ^ x, t, used)
    rec(a, b, ())
    return best


def barrier(g, adj, a, b, s, cycles, basis, cap, R):
    triples = [(x, y, t) for x in bits(a) for y in bits(b) for t in bits(s)
               if any(c & x and c & y and c & t for c in cycles)]
    rng.shuffle(triples)
    da = db = 0
    counts = Counter()
    for x, y, t in triples:
        if x & da or y & db or counts[t] >= cap:
            continue
        da |= x
        db |= y
        counts[t] += 1
    T = sum(x for x in counts if counts[x] == cap)
    u = s & ~T
    red, blue = a ^ da, b ^ db
    assert all(not (c & red and c & blue and c & u) for c in cycles)
    if not red or not blue or not u:
        return
    w = s | da | db
    terminal_map = lambda x, y: ('R' if y & red else 'B' if y & blue else x | y)
    fulltree = nx.MultiGraph()
    fulltree.add_nodes_from(['R','B'])
    for v in bits(u):
        star = nx.MultiGraph()
        for j, c in enumerate(basis):
            if v not in c:
                continue
            i = c.index(v)
            a1 = terminal_map(v, c[i-1])
            b1 = terminal_map(v, c[(i+1) % len(c)])
            star.add_edge(a1,b1, source=v, cycle=j, weight=len(c))
        assert nx.is_connected(star)
        tree = nx.minimum_spanning_tree(star)
        fulltree.add_edges_from(tree.edges(data=True))
    dist = nx.single_source_dijkstra_path_length(fulltree, 'R')
    assert dist.get('B', R+1) > R
    cost = 0
    ysets = [0]*R
    for i, j, data in fulltree.edges(data=True):
        cost += data["weight"]
        x0, x1 = sorted((min(R,dist.get(i,R)), min(R,dist.get(j,R))))
        for q in range(x0, x1):
            ysets[q] |= data["source"]
    assert cost <= sum(len(c)**2 for c in basis)
    m = sum((adj[v] & w).bit_count() for v in bits(u)) + u.bit_count()
    assert cost**2 <= m * sum(len(c)**3 for c in basis)
    pay = min(ysets, key=int.bit_count)
    assert pay.bit_count()*R <= cost
    r = u ^ pay
    assert all(not (nb(adj, c) & red and nb(adj, c) & blue)
               for c in components(adj, r))
    stats["nontrivial star tests"] += 1
    if pay:
        stats["positive threshold charge"] += 1


def analyze(g, thorough=True):
    adj = {1 << v: sum(1 << j for j in g[v]) for v in g}
    full = sum(adj)
    cycles = sorted(set(sum(1 << v for v in c) for c in nx.simple_cycles(g)))
    basis = [[1 << v for v in c] for c in nx.cycle_basis(g)]
    masks = list(subsets(full))
    h = min(s.bit_count() for s in masks if balanced(adj,full,s))
    pockets = []
    for x in masks:
        if x and len(list(components(adj,x))) == 1:
            t = nb(adj,x)
            if t.bit_count() == 2:
                pockets.append((x,t))
    for (x, _), (y, _) in combinations(pockets, 2):
        if x & y in (x,y) or (x|y).bit_count() > len(g)-2:
            continue
        if x & y or nb(adj,x) & y:
            h0 = x|y
            assert nb(adj,h0).bit_count() == 2
            # The actual incidence subgraph, without edges between contacts.
            def blocks(t):
                j = nx.Graph()
                j.add_edges_from((u,v) for u,v in g.edges if
                                 ((1 << u) | (1 << v)) & t)
                return [frozenset(b) for b in nx.biconnected_components(j)]
            smaller = blocks(x) + blocks(y)
            assert all(any(bl <= b for b in smaller) for bl in blocks(h0))
            stats["pocket merges"] += 1
    if thorough:
        for a in masks:
            if not a:
                continue
            for b in subsets(full ^ a):
                if b and a < b:
                    mixed(adj, full, cycles, a, b)
    for s in masks:
        if 2*h <= len(g) and s.bit_count() == h and balanced(adj,full,s):
            for z in subsets(s):
                assert (nb(adj,z) & ~s).bit_count() >= z.bit_count()
            verify_pockets(g,adj,full,s,pockets)
            for a in subsets(full ^ s):
                b = full ^ s ^ a
                if a < b and min(a.bit_count(),b.bit_count()) >= h and not nb(adj,a) & b:
                    assert packing(a,b,s,cycles,1) == h
                    stats["full unit optima"] += 1
    for _ in range(35):
        s = rng.choice(masks)
        c = list(components(adj, full ^ s))
        if len(c) < 2:
            continue
        rng.shuffle(c)
        a = sum(c[:rng.randrange(1,len(c))])
        b = full ^ s ^ a
        R = rng.randint(3, len(g))
        short = [x for x in cycles if x.bit_count() <= R]
        barrier(g,adj,a,b,s,short,basis,rng.randint(1,3),R)
    stats["graphs"] += 1


if __name__ == "__main__":
    for g in nx.graph_atlas_g():
        if len(g) >= 3 and nx.is_biconnected(g):
            analyze(g)
    for h in range(2,5):
        g = nx.Graph()
        for i in range(h):
            nx.add_path(g,[0, 2*i+2, 2*i+3, 1])
        analyze(g,False)
    for k in sorted(stats):
        print(k, stats[k])
