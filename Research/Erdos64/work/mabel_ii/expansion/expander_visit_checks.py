"""Finite controls for expander_large_visits and expander_seven_fifteenths.

Run with python -B expander_visit_checks.py and NetworkX. Price fixtures
test the local displacement implication. No candidate minimum is assumed.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

import networkx as nx


def adjacent(path):
    return zip(path, path[1:])


def undirected(x, y):
    return (min(x, y), max(x, y))


def joint_minima():
    rng = Random(851700)
    out = Counter()
    A = 16
    for graph in nx.graph_atlas_g():
        if len(graph) not in (4, 5, 6) or not nx.is_biconnected(graph):
            continue
        cycles = list(nx.simple_cycles(graph))
        for rep in range(15):
            S = 17 if rep%2 else 38
            price = {undirected(x, y): A if rng.randrange(7) < 3 else 1
                     for x, y in graph.edges}
            def edges(path):
                return [undirected(x, y) for x, y in adjacent(path)]
            def cost(path):
                return sum(price[e] for e in edges(path))
            partition = nx.utils.UnionFind(price)
            for row in cycles:
                route = row + row[:1]
                charge = sum(price[e] == A for e in edges(route))
                assert 2 * (len(row) - charge) < A * (1 + charge)
                if cost(route) <= S:
                    partition.union(*edges(route))
            classes = [sorted(group) for group in partition.to_sets()]
            ident = {e: i for i, group in enumerate(classes) for e in group}
            graphs = [graph.edge_subgraph(group) for group in classes]
            C = list(rng.choice(cycles))
            fixed = [i for i, e in enumerate(edges(C+C[:1])) if price[e] == A]
            if not fixed:
                continue
            C = C[fixed[0]:] + C[:fixed[0]]
            C.append(C[0])
            # Include a fixed one-edge record at each positively charged edge.
            recs = []
            for e, (x,y) in zip(edges(C), adjacent(C)):
                cls = ident[e] if price[e] == 1 else None
                if recs and cls is not None and cls == recs[-1][0]:
                    recs[-1][1].append(y)
                else:
                    recs.append((cls, [x,y]))
            choices = []
            for cls, old in recs:
                if cls is None:
                    choices.append([old])
                else:
                    choices.append(list(nx.all_simple_paths(graphs[cls], old[0], old[-1])))
            best = None
            for paths in product(*choices):
                row = [x for path in paths for x in path[:-1]]
                if len(row) != len(set(row)) or len(row) < 3:
                    continue
                p = sum(cost(path) for path in paths)
                if best is None or p < best[0]:
                    best = (p, row, paths)
            total, new, paths = best
            assert total <= cost(C)
            out["optimized"] += 1
            out["strict savings"] += total < cost(C)
            visits = Counter(cls for cls, _ in recs if cls is not None)
            out["repeated class"] += any(m >= 2 for m in visits.values())
            labels = [i for i, path in enumerate(paths) for _ in path[:-1]]
            fixed_ends = set(x for cls, path in recs if cls is None for x in path)
            for i, j in combinations(range(len(new)), 2):
                x, y = new[i], new[j]
                span = new[i:j+1]
                if fixed_ends.intersection(span) or cost(span) != j - i:
                    continue
                for cls, piece in enumerate(graphs):
                    if x not in piece or y not in piece:
                        continue
                    for epath in nx.all_simple_paths(piece, x, y):
                        if set(epath[1:-1]).intersection(new):
                            continue
                        if len(epath) == 2 and j == i+1:
                            continue
                        if 10*cost(epath) < S:
                            assert cost(span) + cost(epath) <= S
                            assert all(ident[e] == cls for e in edges(span))
                            assert len(set(labels[i:j])) == 1
                            assert cost(epath) >= cost(span)
                            out["minimum comparisons"] += 1
                        else:
                            out["expensive jumps"] += 1
                            out["other classes"] += any(ident[e] != cls for e in edges(span))
    assert min(out.values()) > 0 and out["other classes"] > 0
    assert out["minimum comparisons"] > 0
    print("Minimum visits", dict(out))


def returns():
    rng = Random(569811)
    out = Counter()
    # Three original disjoint runs. The comparison paths may each hit
    # vertices in other runs. Their union with the fixed edges is simple.
    for _ in range(1000):
        n = rng.randint(8, 30)
        C = list(range(3*n))
        old = [C[i*n:(i+1)*n] for i in range(3)]
        internal = [x for p in old for x in p[1:-1]]
        extras = list(range(3*n, 3*n+rng.randint(0,n)))
        reserve = internal + extras
        rng.shuffle(reserve)
        new = [[x[0]]+reserve[i::3]+[x[-1]] for i,x in enumerate(old)]
        assert len(set(sum(new, []))) == sum(map(len,new))
        windows = []
        for i, (p, q) in enumerate(zip(old, new)):
            contact = [(j,p.index(x)) for j,x in enumerate(q) if x in p]
            cover = set()
            intervals = []
            for (j,b), (k,d) in adjacent(contact):
                left,right = sorted((b,d))
                cover.update(range(left,right))
                if right-left < 3:
                    continue
                arc = q[j:k+1] if b < d else q[j:k+1][::-1]
                intervals.append((left,right,arc))
                out["reversed"] += b > d
                out["interference"] += any(v in C for v in arc[1:-1])
            assert cover == set(range(n-1))
            used = set()
            uncovered = set()
            for l,r,q0 in sorted(intervals, key=lambda a:a[1]-a[0], reverse=True):
                uncovered.update(range(l,r))
                if set(range(l,r+1)) & used:
                    continue
                used.update(range(l,r+1))
                test = p[l:r+1] + q0[-2:0:-1]
                assert q0[0] == p[l] and q0[-1] == p[r]
                assert len(test) == len(set(test)) and len(test) >= 3
                windows.append((p[l:r+1],q0))
                out["short closures"] += 1
            assert len(uncovered) <= 3 * sum(len(row)-1 for row,q0 in windows
                                               if row[0] in p)
        # Replace one internal edge per chosen span by a private ear.
        # The return paths are closures only and are never used jointly.
        G = nx.cycle_graph(3*n)
        for i, (row, q) in enumerate(windows):
            x,y = row[1],row[2]
            fresh = 4*n+i
            assert set(q).isdisjoint((x,y,fresh))
            local = row[:2]+[fresh]+row[2:]+q[-2:0:-1]
            assert len(local) == len(set(local))
            G.remove_edge(x,y)
            G.add_edges_from([(x,fresh),(fresh,y)])
        assert all(d == 2 for _,d in G.degree) and nx.is_connected(G)
        out["combined simple cycles"] += 1
    print("Shortcut windows", dict(out))


def margins():
    checks = 0
    for num in range(1,100):
        rho = Q(1,7)+num*(Q(1,6)-Q(1,7))/100
        theta = (rho+Q(1,6))/2
        gamma = (theta+Q(1,6))/2
        mu = (rho+1-6*rho)/2
        nu = (rho+mu)/2
        delta = (rho-nu)/2
        lam = (2*rho+max(rho,1-4*rho-mu))/2
        xi = (Q(1,2)-lam)/2
        for i in range(61):
            y = 2*rho + (Q(1,2)*(1-rho)-2*rho)*i/60
            x = y-rho
            assert 0 < mu < nu < rho < theta < gamma
            assert 0 < delta and delta+nu < rho < lam < 2*rho
            assert 2*y+2*rho+mu > 1 and 2*y+mu+lam > 1
            assert lam+xi+Q(1,2) < 1
            assert x+lam < y+rho < 1
            assert theta+x+lam < 1+gamma
            assert x < 1-mu
            assert max(x,1-mu-y) < y+lam
            assert max(x,1-mu-y-rho) < y+rho
            assert 1+gamma-2*y > 0
            assert x < 1-y < 1+gamma-y-theta
            checks += 1
    print("Rational seven-fifteenths tests", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    joint_minima()
    returns()
    margins()
