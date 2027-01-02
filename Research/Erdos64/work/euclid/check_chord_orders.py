"""Exact connectivity of simultaneous arc omissions, including disconnected controls."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random
import networkx as nx


def connected(word):
    # Entry of each occupied bin is joined to the previous exit.
    # Length-two words per bin are automatic for every nonempty even K4 selection.
    g = nx.MultiGraph()
    g.add_edges_from(zip(word[1::2], word[2::2]+word[:1]))
    assert all(d == 2 for _, d in g.degree())
    return nx.is_connected(g)


def exhaustive():
    edges = list(combinations(range(4), 2))
    bins = [[i for i, edge in enumerate(edges) if x in edge] for x in range(4)]
    even = []
    for r in range(1, 7):
        for s in combinations(range(6), r):
            if all(sum(e in s for e in w) % 2 == 0 for w in bins):
                even.append(s)
    assert len(even) == 7
    histogram = Counter()
    first = None
    for ws in product(*[permutations(w) for w in bins]):
        count = 0
        for s in even:
            word = [e for w in ws for e in w if e in s]
            ok = connected(word)
            # Cross-check on the 12 tips, with untouched tips retained.
            g = nx.Graph()
            g.add_edges_from((i, (i+1) % 12) for i in range(12))
            full = sum(ws, ())
            for w in range(4):
                hits = [i for i in range(3*w, 3*w+3) if full[i] in s]
                if hits:
                    a, b = hits
                    g.remove_edges_from((i, i+1) for i in range(a,b))
            for e in s:
                a, b = [i for i, f in enumerate(full) if e == f]
                # Distinct new paths even if an intervening arc has just one edge.
                g.add_edges_from([(a, 12+e), (12+e, b)])
            alive = g.subgraph([v for v in g if g.degree(v)])
            assert all(d == 2 for v,d in alive.degree())
            assert nx.is_connected(alive) == ok
            count += int(ok)
        if not count and first is None:
            first = ws
        histogram[count] += 1
    print('K4 order counts by number of legal nonempty choices', sorted(histogram.items()))
    print('first blocked order', first)
    assert sum(histogram.values()) == 6**4 and histogram[0] == 43


def four():
    rng = Random(6412)
    table = [
        ('XYAB', 'x1 a2 b1 y2 a1 x2 y1 b2'),
        ('ABXY', 'a1 x2 y1 b2 x1 a2 b1 y2'),
        ('BXYA', 'b1 y2 a1 x2 y1 b2 x1 a2'),
    ]
    for groups, tour in table:
        word = [s.lower()+i for s in groups for i in '12']
        ears = [('x1','a2'),('x2','a1'),('y1','b2'),('y2','b1')]
        for _ in range(300):
            r, f = rng.randint(1,5), rng.randint(2,4)
            R = r*f
            lengths = [rng.randint(20*R+1, 23*R) if x[0] in "xy" else rng.randint(1, 23*R)
                       for x in word[::2]]
            spans = [0]
            for gap in lengths:
                spans.extend([spans[-1]+gap,spans[-1]+gap+rng.randint(3,21)])
            idx = dict(zip(word, spans))
            saved = set()
            for x, y in zip(word[::2],word[1::2]):
                saved.update(range(idx[x],idx[y]))
            parts = {}
            for j,(x,y) in enumerate(ears):
                p = [idx[x]] + [(j,h) for h in range(rng.randrange(r))] + [idx[y]]
                parts[x,y],parts[y,x] = p, p[::-1]
            route = [0]
            used = set()
            ins = 0
            for x,y in zip(tour.split(),tour.split()[1:]):
                if (x,y) in parts:
                    p = parts[x,y]
                    ins += len(p)-1
                else:
                    a,b = idx[x],idx[y]
                    used.update(range(min(a,b),max(a,b)))
                    direction = 1 if b > a else -1
                    p = list(range(a,b+direction,direction))
                assert route[-1] == p[0]
                route += p[1:]
            assert (route[0],route[-1]) == (0,spans[-2])
            assert len(set(route)) == len(route)
            assert used.isdisjoint(saved) and used | saved == set(range(spans[-2]))
            assert len(saved) > f*ins and len(saved) == sum(lengths)
    print("four-jump routing with every group order and exact undirected costs", len(table)*300)


if __name__ == "__main__":
    exhaustive()
    four()
