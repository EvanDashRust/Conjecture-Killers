"""Finite controls of the shared-vertex deficit and stronger spare-site charge.

These are local fixtures after cleanup. A single exterior site joins all
marks, with separate disjoint leaves for every missing star incidence.
No finite fixture below is asserted to be a counterexample.
"""
from collections import Counter
from itertools import combinations
from random import Random
import argparse

import networkx as nx

STAT = Counter()
ROLE = Counter()
RNG = Random(1319407)


def choose(S, mixed=False):
    return (RNG.choice(sorted(S)) if mixed else min(S)) if S else None


def add(g, x, y):
    assert x != y and y not in g[x]
    g[x].add(y)
    g[y].add(x)


def hit(g, roots, end, distances):
    # Search true simple paths. The second mode permits any two mark ends.
    bound = max(distances)
    steps = [(x, 1 << x, 0) for x in roots]
    while steps:
        x, mask, d = steps.pop()
        if d and x in end:
            if d in distances:
                return True
            if len(end) == 1:
                continue
        if d < bound:
            for y in g[x]:
                if not mask >> y & 1:
                    steps.append((y, mask | (1 << y), d + 1))
    return False


def model(y, pp, qq):
    # y is the graph on higher sites. p represents two mark sites,
    # q one site. No basis of cycles is used to check forbidden paths.
    j = [s.copy() for s in y]
    pairs = {}
    mark = {}
    for i, rows in enumerate((pp, qq)):
        for a, b in rows:
            assert a != b and a not in mark and b not in mark
            pairs[a], pairs[b] = b, a
            for _ in range(2 - i):
                j.append(set())
            mark[a], mark[b] = len(j) - 2 + i, len(j) - 1
            add(j, a, mark[a])
            add(j, b, mark[b])
            if not i:
                add(j, mark[a], mark[b])
    P = {i for pair in pp for i in pair}
    Q = set(pairs) - P
    R = set(range(len(y))) - set(pairs)
    T = set(mark.values())
    z = [s.copy() for s in j] + [set()]
    hub = len(j)
    for t in sorted(T):
        add(z, hub, t)
    return P, Q, R, pairs, mark, z, hub


def valid(m):
    P, Q, R, pairs, mark, z, hub = m
    for x, nbr in enumerate(z):
        for u in sorted(nbr):
            if x >= u:
                continue
            z[x].remove(u)
            z[u].remove(x)
            bad = hit(z, {x}, {u}, {3, 7, 15})
            z[x].add(u)
            z[u].add(x)
            if bad:
                return False
    return True


def audit(y, m, mixed=False):
    P, Q, R, mate, mark, z0, hub = m
    z = [s.copy() for s in z0]
    leaf = {}
    for v in sorted(P | Q | R):
        while len(z[v]) < 3:
            leaf[v] = len(z)
            z.append(set())
            add(z, v, leaf[v])
    report, load = {}, Counter()
    def ticket(a, *items):
        v = items[0]
        edge = [leaf[v], *items, hub]
        assert len(edge) - 1 in (4, 8)
        assert len(set(edge)) == len(edge)
        assert all(v in z[u] for u, v in zip(edge, edge[1:]))
        assert a not in report
        report[a] = set(items)
        STAT["price " + str(len(items) + 1)] += 1
    def own(a):
        ticket(a, a, mark[a], mark[mate[a]])
    def take(S):
        return choose(S, mixed)
    qlo = {a for a in Q if len(y[a] & Q) <= 1}
    assert len(Q) <= 2 * len(qlo)
    alone = {a for a in Q if not y[a] & Q}
    assert len(alone) <= 2 * len(P | R | set(leaf.values()))
    for x in P | R:
        assert len(y[x] & (qlo - alone)) <= 2
    # Four classes on isolated P and the 2/3-site components.
    done = set()
    def double(a, v, c, alt=0):
        # First receipt v in R, predecessor c in P or active Q.
        if v is None:
            own(a)
            return
        if v in leaf:
            ticket(a, v, c, mark[c])
            return
        spare = y[v] & R
        if alt:
            spare = {t for t in spare if mate[a] not in y[t]}
        t = take(spare)
        assert t is not None and not (y[t] & (P | Q) - {c})
        load[v] += 6
        load[t] += 6
    for a in sorted(P):
        if not y[a] & P:
            continue
        done.add(a)
        if len(y[a] & P) == 2:
            ROLE["P3 middle"] += 1
            continue
        assert len(y[a] & P) == 1
        v = take(y[a] - P)
        if v is None:
            own(a)
        elif v in R:
            ROLE["component direct"] += 1
            double(a, v, a)
        else:
            ROLE["component via Q"] += 1
            w = take(y[v] - {a})
            if w is None:
                ticket(a, v, a, mark[a])
            else:
                assert w in R
                double(a, w, v)
    tri = {}
    remaining = set()
    for a in sorted(P - done):
        b = mate[a]
        v = take(y[a] & y[b])
        if v is not None:
            ROLE["common"] += 1
            double(a, take(y[a] - {v}), a, v in R)
            continue
        c = take({g for g in y[a] & Q if y[g] & y[b] & Q})
        if c is not None:
            ROLE["three through Q"] += 1
            double(a, take(y[a] - {c}), a)
            continue
        pair = take({(g, h) for g, h in combinations(sorted(y[a] & Q), 2) if h in y[g]})
        if pair is not None:
            ROLE["triangle"] += 1
            tri[a] = pair
            for g in pair:
                h = mate[g]
                gp = next(i for i in pair if i != g)
                assert not y[h] - R
                if len(y[h]) < 2:
                    ticket(a, h, mark[g], g, gp, a, mark[a], mark[mate[a]])
                    break
            if a not in report:
                for g in pair:
                    opts = sorted(y[mate[g]])
                    for n in RNG.sample(opts, 2) if mixed else opts[:2]:
                        load[n] += 2
            continue
        remaining.add(a)
    reservations = dict(load)
    # A site t that has received 2 or 4 units here has triangular charges.
    ordinary = {}
    for a in sorted(remaining):
        nb = sorted(y[a])
        if len(nb) < 2:
            own(a)
            continue
        opts = RNG.sample(nb, 2) if mixed else nb[:2]
        requests = []
        for x in opts:
            if x in R:
                requests.append((x, "d"))
            else:
                v = take(y[x] & R)
                if v is not None:
                    requests.append((v, "v"))
                else:
                    j = take(y[x] - {a})
                    if j is None:
                        ticket(a, x, a, mark[a])
                        break
                    assert j in Q
                    n = take(y[j] & R)
                    if n is None:
                        ticket(a, j, x, mark[x])
                        break
                    requests.append((n, "j"))
        if a not in report:
            ordinary[a] = requests
    owners = {}
    for a, req in ordinary.items():
        for n, typ in req:
            assert n in R
            owners.setdefault(n, []).append((typ, a))
    special = set()
    for n, who in owners.items():
        assert len(who) <= 2
        if len(who) != 2:
            continue
        (d, a), (v, b) = sorted(who)
        assert d == "d" and v == "v" and not load[n]
        assert a not in special and b not in special
        special.update((a, b))
        if a == b:
            ROLE["same competition"] += 1
            double(a, n, a)
            continue
        ROLE["mate competition"] += 1
        assert mate[a] == b
        ((w, x),) = [k for k in ordinary[a] if k[0] != n]
        ((v2, y2),) = [k for k in ordinary[b] if k[0] != n]
        assert x == y2 == "d" and v2 != w and not load[w]
        assert len(owners[w]) == len(owners[v2]) == 1
        load[n] += 6
        load[w] += 6
        assert load[v2] == 0  # the 16-cycle repair
        load[v2] += 6
    for a in sorted(set(ordinary) - special):
        paid = 0
        for n, typ in ordinary[a]:
            assert len(owners[n]) == 1 and load[n] == reservations.get(n, 0)
            assert load[n] in ((0, 2, 4) if typ == "d" else (0,))
            paid += 6 - load[n]
            load[n] = 6
        assert paid >= 8
    assert all(u in R and t <= 6 for u, t in load.items())
    assert sum(load.values()) >= 8 * len(P) - 12 * len(report)
    for a, b in combinations(report, 2):
        if mate[a] != b:
            assert not report[a] & report[b]
    assert 4 * len(P) <= 3 * len(R) + 6 * len(report)
    STAT["profiles"] += 1


def pair_types(A):
    if not A:
        yield (), ()
        return
    a = A[0]
    yield from pair_types(A[1:])
    for i in range(1, len(A)):
        pair = ((a, A[i]),)
        for p, q in pair_types(A[1:i] + A[i+1:]):
            yield pair + p, q
            yield p, pair + q


def negative():
    # The apparent contest between opposite P requests and a triangle:
    # deleting the length-fourteen test makes this an admissible placement.
    y = [set() for _ in range(18)]
    for e in [(0,10),(10,4),(4,1),(0,11),(1,12),(12,7),(2,6),
              (2,8),(6,8),(11,13),(11,14),(7,15),(9,16),(9,17)]:
        add(y, *e)
    m = model(y, [(0,1),(2,3)], [(4,5),(6,7),(8,9)])
    graph = nx.Graph()
    for x, nbr in enumerate(m[5]):
        for v in nbr:
            graph.add_edge(x, v)
    lengths = Counter(len(c) for c in nx.simple_cycles(graph))
    assert not lengths[4] and not lengths[8]
    assert lengths[16] and not valid(m)
    witness = [22,4,10,0,18,19,1,12,7,23,6,8,2,20,21,25]
    assert len(set(witness)) == 16
    assert all(graph.has_edge(x, v) for x, v in zip(witness, witness[1:] + witness[:1]))
    print("Price-16 contest control, dyadics", {k:lengths[k] for k in (4,8,16)})


def run(stress):
    negative()
    for g in nx.graph_atlas_g():
        if len(g) > 6:
            continue
        y = [set(g[i]) for i in range(len(g))]
        for pp, qq in pair_types(list(range(len(y)))):
            m = model(y, pp, qq)
            STAT["atlas tried"] += 1
            if valid(m):
                audit(y, m)
                STAT["atlas accepted"] += 1
    for step in range(1700 if stress else 240):
        n = RNG.randrange(6, 34)
        pp = RNG.randrange(1, 1 + n // 5)
        qq = RNG.randrange((n - 2 * pp) // 3 + 1)
        P = [(2*i, 2*i+1) for i in range(pp)]
        Q = [(2*i, 2*i+1) for i in range(pp, pp+qq)]
        y = [set() for _ in range(n)]
        m = model(y, P, Q)
        z = m[5]
        edges = list(combinations(range(n), 2))
        RNG.shuffle(edges)
        for v, w in edges:
            if len(y[v]) >= 5 or len(y[w]) >= 5:
                continue
            if not hit(z, {v}, {w}, {3, 7, 15}):
                add(y, v, w)
                add(z, v, w)
        audit(y, m)
        audit(y, m, True)
        STAT["growth"] += 1
    for name, d in (("Count", STAT), ("Role", ROLE)):
        for k, v in sorted(d.items()):
            print(name, k, v)
    print("Local path, reservation, distinct-label and repair checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser()
    parser.add_argument("--stress", action="store_true")
    run(parser.parse_args().stress)
