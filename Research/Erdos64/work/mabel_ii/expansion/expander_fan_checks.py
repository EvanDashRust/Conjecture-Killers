"""Finite controls for the grouped-cut, marginal delay and scale arguments.

Run python -B expander_fan_checks.py with NetworkX. These graph fixtures
need not be dyadic-free. They test network assertions and exact inequalities,
not the asymptotic path estimate or the conjecture.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random

import networkx as nx


def maximal_sets(family):
    accepted = []
    for mask in sorted(family, key=int.bit_count, reverse=True):
        if not any((mask | u) == u for u in accepted):
            accepted.append(mask)
    return accepted


def single_network(n, sources, arcs, out):
    # n indexed non-sink vertices. Each unit arc is one distinct gate.
    # Replacing the unit arc by a private split vertex gives the same rank.
    # Use a literal cut table, independent of the network simplex tests below.
    arcs = [(1 << i, 1 << j) for i, j in arcs]
    cuts = [tuple(k for k, (i, j) in enumerate(arcs) if i & mask and not j & mask)
            for mask in range(1 << n)]
    costs = [len(cut) for cut in cuts]
    full = (1 << sources) - 1
    feasible = []
    for S in range(1 << sources):
        if all(cost >= 3*(S & m).bit_count() for m, cost in enumerate(costs)):
            feasible.append(S)
    peak = maximal_sets(feasible)
    out["instances"] += 1
    out["varying maxima"] += len({x.bit_count() for x in peak}) > 1
    out["cut rows"] += 1 << n
    for S in peak:
        out["maximal packings"] += 1
        s = S.bit_count()
        p = [cost - 3*(S & m).bit_count() for m, cost in enumerate(costs)]

        def heads(m):
            h = 0
            for a in cuts[m]:
                h |= arcs[a][1]
            return h

        u0 = 0
        for m, val in enumerate(p):
            if val == 0:
                u0 |= m
        assert not p[u0]
        one = maximal_sets([m for m in range(1 << n) if p[m] <= 1])
        two = maximal_sets([m for m in range(1 << n) if p[m] <= 2])
        assert all((x & y) == u0 for x, y in combinations(one, 2))
        assert all(p[x & y] <= 1 for x, y in combinations(two, 2))
        u1 = u0
        test0 = (S & ~u0) | heads(u0)
        assert sum(bool(test0 & x) for x in one) <= 4*s
        for x in one:
            if x & test0:
                u1 |= x
        # Passivity prevents even one further expansion of this union.
        assert not any(x & heads(u1) for x in one)
        assert costs[u1] <= 7*s and p[u1] <= 4*s
        test1 = (S & ~u1) | heads(u1)
        assert not any(test1 & m for m in one)
        assert sum(bool(test1 & x) for x in two) <= 8*s
        u2 = u1
        for x in two:
            if x & test1:
                u2 |= x
        assert costs[u2] <= 23*s
        removed = set(cuts[u1]) | set(cuts[u2])
        assert len(removed) <= 30*s
        for j in range(sources):
            bit = 1 << j
            if S & bit:
                continue
            rank = min(len(set(cut) - removed)
                       for m, cut in enumerate(cuts) if m & bit)
            assert rank <= 2
            out["rank drops"] += min(costs[m] for m in range(1 << n) if m & bit) >= 3
            if not u2 & bit:
                d = next(x for x in two if x & bit)
                assert costs[u1 | d] - costs[u1] <= 2
                out["outer witnesses"] += 1


def grouped_cut_tests():
    out = Counter()
    # All 2^12 directed incidence patterns on three sources, four unit
    # terminals, plus one sink. A source may use any three available sites.
    for pattern in range(4096):
        arcs = [(i, 3+j) for i in range(3) for j in range(4)
                if (1 << (4*i+j)) & pattern]
        arcs.extend((3+j, 7) for j in range(4))
        single_network(7, 3, arcs, out)
    rng = Random(663189)
    for _ in range(320):
        n = rng.randrange(7, 12)
        sources = 3
        arcs = [(i, j) for i in range(n) for j in range(sources, n+1)
                if i != j and rng.random() < (0.68 if i < sources or j == n else 0.25)]
        single_network(n, sources, arcs, out)
    # More than one size of maximal packing. Source 0 takes one gate
    # from each of three otherwise disjoint triples.
    arcs = [(i, 4+j) for i in range(1, 4) for j in range(3*(i-1), 3*i)]
    arcs += [(0, 4+j) for j in (0, 3, 6)] + [(4+j, 13) for j in range(9)]
    single_network(13, 4, arcs, out)
    assert out["rank drops"] and out["outer witnesses"] and out["varying maxima"]
    print("All grouped source tests", dict(out))


def mincost_tests():
    rng = Random(6174)
    out = Counter()
    for _ in range(400):
        n = rng.randrange(7, 21)
        g = nx.cycle_graph(n)
        for i, j in combinations(range(n), 2):
            if rng.random() < .12:
                g.add_edge(i, j)
        h = nx.DiGraph()
        s, z = 2*n, 2*n+1
        for i in range(n):
            h.add_edge(2*i, 2*i+1, capacity=1, weight=1)
        for i, j in g.edges:
            h.add_edge(2*i+1, 2*j, capacity=4, weight=0)
            h.add_edge(2*j+1, 2*i, capacity=4, weight=0)
        for i in rng.sample(range(n), 3):
            h.add_edge(s, 2*i, capacity=4, weight=0)
        for i in rng.sample(range(n), 3):
            h.add_edge(2*i+1, z, capacity=4, weight=0)

        def optimum(k):
            h.nodes[s]["demand"] = -k
            h.nodes[z]["demand"] = k
            return nx.network_simplex(h)

        old, flow = optimum(0)
        for k in (1, 2, 3):
            residual = nx.DiGraph()
            residual.add_nodes_from(h)
            for a, b, attrs in h.edges(data=True):
                if flow[a][b] < attrs["capacity"]:
                    residual.add_edge(a, b, weight=attrs["weight"])
                if flow[a][b]:
                    residual.add_edge(b, a, weight=-attrs["weight"])
            pi = nx.single_source_bellman_ford_path_length(residual, s)
            if z not in pi:
                assert nx.maximum_flow_value(h, s, z) < k
                out["infeasible"] += 1
                break
            unreached = set(h) - set(pi)
            if unreached:
                sub = residual.subgraph(unreached).copy()
                sub.add_weighted_edges_from([(-1, i, 0) for i in unreached])
                distance = nx.single_source_bellman_ford_path_length(sub, -1)
                pi.update({i: 10*n + distance[i] for i in unreached})
            assert all(pi[b] - pi[a] <= data["weight"]
                       for a, b, data in residual.edges(data=True))
            cost, flow = optimum(k)
            assert pi[z] == cost-old <= cost
            old = cost
            delays = [max(0, pi[2*i+1]-pi[2*i]-1) for i in range(n)]
            assert sum(delays) == k*pi[z]-cost <= (k-1)*cost
            for a, b in h.edges:
                if flow[a][b]:
                    if h[a][b]["weight"]:
                        assert pi[b]-pi[a] == 1+delays[a//2]
                    else:
                        assert pi[b] == pi[a]
            out["nonzero delay"] += bool(sum(delays))
            out["marginal duals"] += 1
            # Verify the potential-interval argument on every physical ball.
            for v in range(n):
                distances = nx.single_source_dijkstra_path_length(
                    g, v, weight=lambda a,b,d: 1+delays[a])
                rev = nx.single_source_dijkstra_path_length(
                    g, v, weight=lambda a,b,d: 1+delays[b])
                for rr in (1, 2, 3):
                    ball = [i for i in range(n) if max(distances[i], rev[i]) <= rr]
                    assert max(pi[2*i] for i in ball)-min(pi[2*i] for i in ball) <= 2*rr
                    on_paths = sum(flow[2*i][2*i+1] for i in ball)
                    assert on_paths <= k*(2*rr+1)
                    out["hazard intervals"] += 1
    print("Marginal potentials", dict(out))


def arithmetic_tests():
    # Pure power margins. The switch budget, disjoint long path count,
    # buffer weight and sample threshold each have a strict saving.
    cases = 0
    for e in range(1, 201):
        delta = Q(1, 10**e)
        for q in (Q(1,2), Q(19,10), Q(19999,10000)):
            sigma = delta*q
            rho = (sigma/2+delta)/2
            eta = min(2*rho-sigma, delta-rho)/2
            order = 3-sigma
            r = 1-rho
            f = order-1-eta
            assert Q(3,2) < 2*r < f
            assert order-1-delta+rho < f < order-1
            assert 1+2*r < order and 1+r-delta < 2*r
            assert 1 < order-1-Q(3,4)*eta < order-1-eta/2
            cases += 1
    # One conflict pair can collide at two opposite signs only when R
    # is twice the larger arm. The short offerings exclude this.
    count = 0
    for j in range(2, 101):
        R = 1 << j
        for i in range(j-1):
            for k in range(j-1):
                x, y = 1 << i, 1 << k
                assert abs(x-y) != R-x-y
                count += 1
    # Endpoint margins, comparing the powers of L after factoring t.
    r, u, f, m, q0 = 10, 29, -8, -4, -6
    assert 3 < r and 2*r < u+f and f+2 < 0
    assert 2*r+6 < u and r+6 < 2*r
    assert 3+m < 0 and q0+1 < m and f+1 < q0 and 1-r < f
    assert 256**2 >= 4*8*2000
    print("Exact power margins", cases, "pair coincidence checks", count)


if __name__ == "__main__":
    grouped_cut_tests()
    mincost_tests()
    arithmetic_tests()
