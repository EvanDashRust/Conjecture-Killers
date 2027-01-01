"""Independent graph and LP checks. Requires networkx, numpy, scipy.
Graph labels are consecutive integers. Use python -B check_graphs.py.
"""
from fractions import Fraction
from itertools import combinations
from functools import lru_cache
import json
from pathlib import Path

import networkx as nx
import numpy as np
from scipy.optimize import linprog


def edge(x, y):
    return (x, y) if x < y else (y, x)


def mask_edges(g):
    return sorted(edge(u, v) for u, v in g.edges())


def bitlist(x):
    while x:
        b = x & -x
        yield b.bit_length()-1
        x -= b


def circuits(g, es):
    # Least vertex first, only one direction. Do not use an even-set oracle.
    index = {e: i for i, e in enumerate(es)}
    adj = {v: sorted((w, 1 << index[edge(v, w)]) for w in g[v]) for v in g}

    def extend(start, second, v, seen, mask):
        for w, b in adj[v]:
            if w == start and second < v:
                yield mask | b
            elif w > start and not seen & (1 << w):
                yield from extend(start, second, w, seen | (1 << w), mask | b)

    return sorted(c for u in g for v, b in adj[u] if v > u
                  for c in extend(u, v, v, (1 << u) | (1 << v), b))


def connected_after(g, deleted):
    if len(g) <= len(deleted) + 1:
        return True
    real = set(g) - set(deleted)
    hit = {min(real)}
    todo = list(hit)
    while todo:
        v = todo.pop()
        for w in g[v]:
            if w in real and w not in hit:
                hit.add(w)
                todo.append(w)
    return hit == real


def three_connected(g):
    return (len(g) >= 4 and min(dict(g.degree()).values()) >= 3
            and all(connected_after(g, d) for d in combinations(g, 2)))


def matching_masks(es, l):
    def visit(start, used, mask, k):
        if k == 0:
            yield mask
        else:
            for i in range(start, len(es)-k+1):
                a, b = es[i]
                s = 1 << a | 1 << b
                if not used & s:
                    yield from visit(i+1, used | s, mask | (1 << i), k-1)
    yield from visit(0, 0, 0, l)


def atlas():
    count = total = good = cut = star = adjacent = indep = quartet = one_bad = 0
    for graph in nx.graph_atlas_g():
        if not three_connected(graph):
            continue
        count += 1
        es = mask_edges(graph)
        cs = circuits(graph, es)
        index = {e: 1 << i for i, e in enumerate(es)}
        ns = {sum(index[edge(x, y)] for x, y in zip(c, c[1:]+c[:1]))
              for c in nx.simple_cycles(graph)}
        assert set(cs) == ns and len(cs) == len(ns)
        covered = {sum(1 << x for x in tr) for c in cs
                   for tr in combinations(bitlist(c), 3)}
        for tr in combinations(range(len(es)), 3):
            total += 1
            f = sum(1 << i for i in tr)
            ends = [set(es[i]) for i in tr]
            if len(set.union(*ends)) == 6:
                indep += 1
            else:
                adjacent += 1
            common = bool(set.intersection(*ends))
            test = graph.copy()
            test.remove_edges_from(es[i] for i in tr)
            separates = not nx.is_connected(test)
            assert (f in covered) == (not common and not separates)
            if common:
                star += 1
            elif separates:
                cut += 1
            else:
                good += 1
        for fs in combinations(range(len(es)), 4):
            ends = [set(es[i]) for i in fs]
            f = sum(1 << x for x in fs)
            if set.intersection(*ends):
                continue
            k = sum((f ^ (1 << x)) in covered for x in fs)
            assert k >= 3
            quartet += 1
            one_bad += k == 3
    print("atlas through 7 vertices, 3-connected", count, "triples", total,
          "independent", indep, "adjacent", adjacent)
    print("good", good, "common end (including trivial cuts)", star,
          "remaining cuts", cut, "nonstar fours", quartet, "exactly three good", one_bad)


def capped_ladder(r):
    g = nx.Graph()
    g.add_nodes_from(range(2*r+2))
    f = [(2*i, 2*i+1) for i in range(r)]
    g.add_edges_from(f)
    for i in range(2*r-2):
        g.add_edge(i, i+2)
    for i in [0, 1]:
        g.add_edge(2*r, i)
        g.add_edge(2*r+1, 2*r-2+i)
    marker = (2*r, 2*r+1)
    g.add_edge(*marker)
    return g, f, marker


def mask(es, eds):
    return sum(1 << es.index(edge(*e)) for e in eds)


def verify_cert(data):
    g = nx.Graph()
    es = [tuple(e) for e in data["edges"]]
    g.add_edges_from(es)
    f = data["F"]
    cs = [c for c in circuits(g, es) if (c & f).bit_count() >= 3]
    x = {int(c): Fraction(v) for c, v in data["pack"].items()}
    y = {int(i): Fraction(v) for i, v in data["dual"].items()}
    assert x.keys() <= set(cs) and y.keys() <= set(range(len(es)))
    assert all(v > 0 for v in [*x.values(), *y.values()])
    assert all(sum(v for c, v in x.items() if (c >> i) & 1) <= 1
               for i in range(len(es)))
    assert all(sum(y.get(i, 0) for i in bitlist(c)) >= (c & f).bit_count()
               for c in cs)
    opt = sum(v * (c & f).bit_count() for c, v in x.items())
    assert opt == sum(y.values()) == Fraction(data["opt"])
    return Fraction(opt)


def solve(es, cs, f):
    cs = [c for c in cs if (c & f).bit_count() >= 3]
    if not cs:
        return dict(edges=es, F=f, pack={}, dual={}, opt="0")
    a = np.array([[(c >> i) & 1 for c in cs] for i in range(len(es))])
    b = np.array([-(c & f).bit_count() for c in cs])
    lp = linprog(b, A_ub=a, b_ub=np.ones(len(es)), method="highs")
    assert lp.success

    def rat(x):
        return str(Fraction(float(x)).limit_denominator(1000000))
    pack = {str(c): rat(v) for c, v in zip(cs, lp.x) if v > 1e-8}
    dual = {str(i): rat(-v) for i, v in enumerate(lp.ineqlin.marginals) if v < -1e-8}
    return dict(edges=es, F=f, pack=pack, dual=dual, opt=rat(-lp.fun))


def integral(cs, f):
    opts = [(c, (c & f).bit_count()) for c in cs if (c & f).bit_count() >= 3]

    @lru_cache(None)
    def rec(used):
        return max([w + rec(used | c) for c, w in opts if not c & used], default=0)
    return rec(0)


def controls():
    receipt = {}
    for r in range(2, 12):
        g, fs, e = capped_ladder(r)
        assert three_connected(g) and all(g.degree(i) == 3 for i in g)
        es = mask_edges(g)
        f = mask(es, fs)
        cs = circuits(g, es)
        mx = mask(es, [e])
        assert sum(bool(c & mx) for c in cs) == 2**(r+1)
        assert max((c & f).bit_count() for c in cs if c & mx) == r
        g.remove_edge(*e)
        assert nx.is_biconnected(g)
        real = circuits(g, es)
        assert len(real) == (r+2)*(r+1)//2
        assert max((c & f).bit_count() for c in real) == 2
        assert all((c & mx) == 0 for c in real)
        assert set(real) == {c for c in cs if not c & mx}
        assert not solve(es, real, f)["pack"]
        if r == 7:
            receipt["ladder_full"] = solve(es, cs, f)
            receipt["ladder_open"] = solve(mask_edges(g), circuits(g, mask_edges(g)),
                                           mask(mask_edges(g), fs))
    print("capped cubic ladders r=2..11: full supports all, opened maximum 2")
    # A wheel plus one rim designation. Every triple goes through the same rim edge.
    for n in [6, 8, 16, 32, 64]:
        w = nx.wheel_graph(n+1)
        es = mask_edges(w)
        f = mask(es, list(w.edges(0))+[(1, 2)])
        d = solve(es, circuits(w, es), f)
        assert verify_cert(d) == 3
        if n == 16:
            receipt["wheel_spokes_plus_one"] = d
    print("wheel with one designated rim edge, n=6,8,16,32,64: fractional opt 3")
    return receipt


def samples(receipt):
    solved = gap = full = marks = 0
    lo = Fraction(2)
    ratio_gap = Fraction(1)
    for n in range(8, 17, 2):
        for seed in range(70):
            g = nx.random_regular_graph(3, n, seed=seed)
            if not three_connected(g):
                continue
            es = mask_edges(g)
            cs = circuits(g, es)
            matchings = list(matching_masks(es, n//2))
            if not matchings:
                continue
            for f in {matchings[0], matchings[len(matchings)//2], matchings[-1]}:
                data = solve(es, cs, f)
                p = verify_cert(data)
                i = integral(cs, f)
                assert i <= p <= n//2 and i >= 3
                if p / (n//2) < lo:
                    lo = p / (n//2)
                    receipt["small_full_ratio"] = data
                if p / i > ratio_gap:
                    ratio_gap = p / i
                    receipt["integrality_gap"] = data
                gap += i < p
                full += p == n//2
                solved += 1
                # The marker is never used in an opened cycle.
                marker = next(j for j in range(len(es)) if not (f >> j) & 1)
                real = [c for c in cs if not ((c >> marker) & 1)]
                marks += not any((c & f).bit_count() >= 3 for c in real)
    print("seeded cubic graphs order 8..16, perfect matching LPs", solved,
          "full", full, "integrality gaps", gap)
    print("smallest full ratio", str(lo), "largest fractional/integer", str(ratio_gap),
          "one-edge removals with no triple", marks)
    path = Path(__file__).with_name("lp_witnesses.json")
    path.write_text(json.dumps(receipt, indent=1, sort_keys=True)+"\n", encoding="utf8")
    items = json.loads(path.read_text(encoding="utf8"))
    for name, witness in sorted(items.items()):
        p = verify_cert(witness)
        es = [tuple(e) for e in witness["edges"]]
        g = nx.Graph(es)
        i = integral(circuits(g, es), witness["F"])
        print(name, "m", witness["F"].bit_count(), "integral", i, "fractional", str(p))


if __name__ == "__main__":
    assert __debug__
    atlas()
    samples(controls())
