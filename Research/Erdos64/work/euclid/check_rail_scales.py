"""Certify each positive arithmetic row and the obstruction examples."""
from collections import Counter
from itertools import product
from functools import cache
import networkx as nx
import rail_scales as R

counts = Counter()


def power(n):
    return n > 0 and n & (n-1) == 0


@cache
def endpoint(m, n, spare, other):
    # Enumerate actual arcs in the two endpoint pieces from scratch.
    out = [set(), set()]
    for q in (0, 1):
        for w in (0, 1):
            for a, b in product(m[q], n[w]):
                if q == w:
                    out[0].add(a+b)
                else:
                    out[1].add(a+b)
                    for d in spare:
                        out[0].add(a+b+d)
    return out[other]


def verify(d, a, b, m, n, spare, record):
    length = d-a-b
    size, kind, *more = record
    counts[kind] += 1
    if kind == 'projection':
        assert power(length)
        return
    assert size <= 248 and kind in ('single', 'double')
    z, *legs = more
    assert len(legs) == (1 if kind == 'single' else 2)
    price = links = 0
    for r, i, j, w in legs:
        assert (i+r) % 2 == j and r > 0
        assert w in endpoint((m, n)[i], (m, n)[j], spare, kind == 'double')
        price += r*length+(a, b)[i]+(a, b)[j]+w
        links += r
    assert links == size and price == z and power(z) and z >= 4


for family, spare, stop in ((R.arms, (3,), 17), (R.diagonal[:3], (3, 6), 39),
                            (R.diagonal, (3, 6, 7), 39)):
    top = 0
    fails = []
    for d in range(1, stop+1):
        for a, b in product(range((d+1)//2), repeat=2):
            for i, j in product(range(len(family)), repeat=2):
                x, y = family[i], family[j]
                cert = R.certificate(d, a, b, x, y, spare)
                if cert is None:
                    fails.append((d, a, b, i, j))
                    continue
                verify(d, a, b, x, y, spare, cert)
                top = max(top, cert[0])
    expect = [] if stop < 39 else [(39, 7, 8, 2, 2), (39, 8, 7, 2, 2)]
    assert fails == expect
    print('types', len(family), 'spare', spare, 'last distance', stop,
          'largest link count', top, 'exceptions', fails)

# Infinite price test by periodic residues. Every cycle visiting the complete
# graph crosses its stems at most four times. The crossing may use both hubs.
for x, reserve, branch, cost in ((R.arms[0], (3,), 3, 12),
                                  (R.diagonal[0], (3, 6), 8, 24)):
    extras = {2*branch+d for d in endpoint(x, x, reserve, False)}
    extras |= {4*branch+d+e for d in endpoint(x, x, reserve, True)
               for e in endpoint(x, x, reserve, True)}
    # Cycles only using the private complete graph are multiples of cost.
    extras.add(0)
    n = 4
    seen = set()
    while n < cost or n % cost not in seen:
        if n >= cost:
            seen.add(n % cost)
        assert all(n < e+cost or (n-e) % cost for e in extras)
        n *= 2
    print('model', (branch, cost), 'repeating power residues', sorted(seen))

# Independent full cycle test on five branches via the compressed weighted graph.
for diag in (0, 1):
    g = nx.Graph()
    k, L = (8, 24) if diag else (3, 12)
    for i in range(5):
        v, b, p, c, w = range(6*i, 6*i+5)
        nx.add_path(g, [-1, v, b, -2])
        g.add_edges_from([(v, p), (b, c)])
        if diag:
            g.add_edges_from([(p, w), (w, c)])
        g.add_edge(p, 40+i, w=k)
    for x, y in nx.complete_graph(5).edges:
        g.add_edge(40+x, 40+y, w=L)
    for cyc in nx.simple_cycles(g):
        n = sum(g[a][b].get('w', 1) for a, b in zip(cyc, cyc[1:]+cyc[:1]))
        assert not power(n)
        counts['literal_cycles'] += 1
print(dict(sorted(counts.items())))
