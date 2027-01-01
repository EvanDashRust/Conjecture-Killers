"""Independent finite checks of the cycle-space support and ear tests.

Run python -B expander_quotient_checks.py with NetworkX. The first stage
works on arbitrary graphs, including graphs with dyadic cycles. It enumerates
connected representatives, not just complements of pivot columns.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random
import networkx as nx


def xor_basis(rows):
    pivots = {}
    for r in rows:
        while r:
            j = r.bit_length()
            if j not in pivots:
                pivots[j] = r
                break
            r ^= pivots[j]
    return pivots


def reduce_vector(r, pivots):
    for j in sorted(pivots, reverse=True):
        if r & (1 << (j-1)):
            r ^= pivots[j]
    return r


def ordinary_segments(h):
    nodes = {v for v in h if h.degree(v) != 2}
    if not nodes:
        nodes = {next(iter(h))}
    return pieces(h, nodes)


def pieces(h, nodes):
    seen = set()
    ans = []
    for v in nodes:
        for w in h[v]:
            if frozenset((v,w)) in seen:
                continue
            segment = [v,w]
            while segment[-1] not in nodes:
                a,b = segment[-2:]
                segment.append(next(c for c in h[b] if c != a))
            for a,b in zip(segment,segment[1:]):
                seen.add(frozenset((a,b)))
            ans.append(segment)
    assert len(seen) == h.size()
    return ans


def representative_check(g, edges, cycles, colors, h, target, out, short):
    def image(mask):
        val = 0
        while mask:
            bit = mask & -mask
            val ^= colors[bit.bit_length()-1]
            mask ^= bit
        return val

    def code(route):
        acc = 0
        for a,b in zip(route,route[1:]):
            acc |= 1 << edges[frozenset((a,b))]
        return acc

    assert nx.is_connected(h)
    assert h.size()-len(h)+1 == target
    assert min(dict(h.degree).values()) >= 2
    ordinary = ordinary_segments(h)
    index = {v: (i,j) for i,seg in enumerate(ordinary)
             for j,v in enumerate(seg) if 0 < j < len(seg)-1}
    result = {0:0}
    for row in nx.cycle_basis(h):
        circuit = code(row+[row[0]])
        v = image(circuit)
        assert v not in result
        result.update({a^v:b^circuit for a,b in result.items()})
    assert len(result) == 1 << target
    if short is not None:
        assert all(not image(m) for m in cycles if m.bit_count() <= short)
        assert all(m.bit_count() > short for m in list(result.values())[1:])
        components = nx.utils.UnionFind(range(g.size()))
        for m in cycles:
            if m.bit_count() <= short:
                components.union(*(j for j in range(g.size()) if m >> j & 1))
        cyc_edges = set(frozenset(e) for e in h.edges)-set(frozenset(e) for e in nx.bridges(h))
        for x in g:
            cs = {components[edges[frozenset((x,y))]] for y in g[x]}
            if len(cs) < 2:
                continue
            used = {components[edges[e]] for e in cyc_edges if x in e}
            assert used == cs
            out["shared incidences"] += len(cs)
    out["bridges retained"] += len(list(nx.bridges(h)))
    out["loop segments"] += sum(seg[0] == seg[-1] for seg in ordinary)
    out["minima"] += 1
    for x,y in combinations(h,2):
        # One independent solution of the zero-image relation for each ear.
        outside = nx.subgraph(g,(set(g)-set(h))|{x,y})
        connectors = list(nx.all_simple_paths(outside,x,y))
        for path in connectors:
            if len(path) == 2 and h.has_edge(x,y):
                continue
            price = len(path)-1
            route = nx.shortest_path(h,x,y)
            cycle = code(route)^code(path)
            relation = cycle ^ result[image(cycle)]
            assert image(relation) == 0
            nodes = {v for v in h if h.degree(v) > 2} | {x,y}
            for part in pieces(h,nodes):
                mask = code(part)
                if mask & relation:
                    assert mask & relation == mask
                    assert price >= len(part)-1
                    out["used portions"] += 1
            out["ears"] += 1
            for a,b in ((x,y),(y,x)):
                if a not in index:
                    continue
                i,j = index[a]
                ell = len(ordinary[i])-1
                if price < min(j,ell-j):
                    assert b in index and index[b][0]==i
                    assert abs(index[b][1]-j)<=price
                    out["short isolation"] += 1
                if b not in index or index[b][0]!=i:
                    continue
                disp = abs(index[b][1]-j)
                if disp*3 <= ell:
                    assert price >= disp
                    out["thirds"] += 1
                if price < disp:
                    out["unrestricted displacement fails"] += 1


def graphs():
    rng = Random(200103)
    out = Counter()
    fixtures = [g for g in nx.graph_atlas_g() if 3<=len(g)<=6
                and nx.is_biconnected(g) and g.size()<=10]
    # A representative with two cyclic blocks joined through a bridge.
    # Add a long outer bypass so the ambient graph is still 2-connected.
    bar = nx.barbell_graph(3,1)
    nx.add_path(bar,[0,7,8,9,10,6])
    fixtures.append(bar)
    # Keep one nine-cycle and an alternative shorter chord whose replacement
    # along the long arc vanishes in the quotient.
    chord = nx.cycle_graph(9)
    chord.add_edges_from([(1,9),(9,10),(10,8)])
    fixtures.append(chord)
    for g in fixtures:
        assert nx.is_biconnected(g)
        edges = {frozenset(e):i for i,e in enumerate(g.edges)}
        m = len(edges)

        def code(route):
            return sum(1 << edges[frozenset(e)] for e in zip(route,route[1:]+route[:1]))

        cycles = [code(c) for c in nx.simple_cycles(g)]
        candidates = []
        # Every connected edge support with no leaves, independently of pi.
        for sub in range(1, 1 << m):
            use = [tuple(e) for e,j in edges.items() if sub >> j & 1]
            deg = Counter(v for e in use for v in e)
            if min(deg.values()) < 2:
                continue
            h = nx.Graph(use)
            if nx.is_connected(h):
                candidates.append((h,[code(c) for c in nx.cycle_basis(h)]))
        candidates.sort(key=lambda e:e[0].size())
        out["graphs"] += 1
        out["supports"] += len(candidates)
        choices = []
        for cutoff in (2,3,4,5,6):
            pivots = xor_basis(c for c in cycles if c.bit_count() <= cutoff)
            choices.append(([reduce_vector(1<<i,pivots) for i in range(m)],cutoff))
        for _ in range(8):
            choices.append(([rng.randrange(1<<rng.randrange(1,5)) for _ in range(m)],None))
        if g is bar:
            choices.append(([1 if e == {0,1} else 2 if e == {5,6} else 0
                             for e in edges],None))
        if g is chord:
            choices.append(([int(3 in e and 4 in e) for e in edges],None))

        for colors,short in choices:
            def image(mask):
                result = 0
                for j,color in enumerate(colors):
                    if mask >> j & 1:
                        result ^= color
                return result
            target = len(xor_basis(image(c) for c in cycles))
            if not target:
                continue
            first = None
            for graph,basis in candidates:
                if first and graph.size()>first:
                    break
                if len(xor_basis(image(c) for c in basis)) == target:
                    first = graph.size()
                    representative_check(g,edges,cycles,colors,graph,target,out,short)
            assert first is not None
            out["maps"] += 1
    print("Representative tests",dict(out))
    assert out["bridges retained"] and out["loop segments"]
    assert out["unrestricted displacement fails"]


def exponents():
    for i in range(1,1001):
        delta=Q(i,4000)
        p=1/(1-delta)
        q=1+p
        b=1/(2-delta)
        assert p/q==b
        assert 1/(1-b)==q
        assert (1+b)/(1-b)==2*q-1
        assert 2 < q < 3 and q*b==p
        assert 1-1/q == b
    print("Power and logarithm identities",1000)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    graphs()
    exponents()
