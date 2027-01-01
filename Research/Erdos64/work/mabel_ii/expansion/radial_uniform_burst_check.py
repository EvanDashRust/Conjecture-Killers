"""Geometric tests for growth bursts and the series-class bill.

Requires NetworkX. Synthetic graphs may include dyadic cycles or extra
degree deficits. Comparisons and the analytic exponents are separate.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from random import Random
import re
import networkx as nx

HERE = Path(__file__).resolve().parent
C = Counter()
rng = Random(810425)


def refs():
    for source in ("radial_uniform_burst.md", "radial_uniform_bridges.md", "radial_uniform_annuli.md"):
        for target in re.findall(r"\]\(([^)]+)\)", (HERE/source).read_text(encoding="utf8")):
            if "://" in target:
                continue
            name, _, anchor = target.partition("#")
            p = HERE/name
            assert p.is_file(), target
            if anchor:
                hs = (x.lstrip("# ").lower() for x in p.read_text(encoding="utf8").splitlines()
                      if x.startswith("#"))
                slugs = {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in hs}
                assert anchor in slugs, (source, target, slugs)
            C["local references"] += 1


def minimum_separator(W, A, B):
    network = nx.DiGraph()
    for v in W:
        network.add_edge((v, 0), (v, 1), capacity=1)
    for u, v in W.edges:
        network.add_edge((u, 1), (v, 0), capacity=len(W)+1)
        network.add_edge((v, 1), (u, 0), capacity=len(W)+1)
    for a in A:
        network.add_edge("s", (a, 0), capacity=len(W)+1)
    for b in B:
        network.add_edge((b, 1), "t", capacity=len(W)+1)
    k, (left, right) = nx.minimum_cut(network, "s", "t")
    S = {v for v in W if (v, 0) in left and (v, 1) in right}
    assert len(S) == k
    return S


def burst():
    T, L = rng.randrange(7, 21), rng.randrange(8, 24)
    H = nx.cycle_graph(2*T)
    hub = len(H)
    H.add_node(hub)
    m = rng.randint(2, 7)
    starts = rng.sample(list(range(1, 2*T)), m)
    fingers = []
    for x in starts:
        path = [x]+list(range(len(H), len(H)+T+L+2))+[hub]
        nx.add_path(H, path)
        fingers.append(path)
    assert nx.is_biconnected(H)
    dist = nx.single_source_shortest_path_length(H, 0)
    A = {x for x in H if dist[x] <= T}
    assert not nx.has_path(H.subgraph([v for v in H if 0 < dist[v] < T]), 1, 2*T-1)
    assert nx.has_path(H.subgraph(A-{0}), 1, 2*T-1)
    t = rng.randint(T+(L+1)//2, T+L)
    W = H.subgraph([v for v in H if dist[v] <= t]).copy()
    Z = {v for v in H if dist[v] == t}
    cut = minimum_separator(W, A, Z)
    assert len(cut) == m
    R = set(cut)
    for comp in nx.connected_components(nx.restricted_view(W, cut, [])):
        if comp & A:
            assert not comp & Z
            R |= comp
    assert A <= R
    assert all(set(H[x]) <= R for x in R-cut)
    C["restored minimum cuts"] += 1

    used, branches = set(), []
    for path in fingers:
        first = max(i for i, x in enumerate(path) if x in A)
        stop = min(i for i, x in enumerate(path) if x in Z)
        route = path[first:stop+1]
        assert len(route)-1 >= L/2 and not used & set(route)
        used.update(route)
        i = rng.randint(1, L//4-1)
        x = route[i]
        D = set(nx.node_connected_component(nx.restricted_view(W, [x], []), route[i+1]))
        assert not D & A and route[i-1] not in D
        assert all(not D & old and x not in old and prev not in D for prev, old in branches)
        assert route[0] in A and not (set(route[1:]) & A)
        branches.append((x, D))
        C["private branch cuts"] += 1
    for cycle in nx.simple_cycles(H):
        arcs = list(zip(cycle, cycle[1:]+cycle[:1]))
        if 0 in cycle:
            assert max(dist[x] for x in cycle) >= T and len(cycle) >= T
        for x,D in branches:
            if sum((a == x and b in D) or (b == x and a in D) for a,b in arcs) % 2:
                inside = sum(a in D and b in D for a,b in arcs)
                assert inside+1 >= L/4
                C["disjoint outward witness charges"] += 1


def bridges():
    s = 0
    H = nx.Graph()
    joins = []
    N = rng.randint(4, 14)
    end = None
    ids = 0
    for _ in range(N):
        if end is None:
            a = 0
        elif rng.random() < .3:
            a = end
            ids += 1
        else:
            a = len(H)
            joins.append((end, a))
            H.add_edge(end, a)
        idx = max(max(H, default=-1), a)+1
        length = rng.randint(4, 8)
        vertices = [a]+list(range(idx,idx+length-1))
        nx.add_cycle(H, vertices)
        end = vertices[-2]
    nx.add_path(H, [s,len(H),end])
    assert nx.is_biconnected(H)
    assert len(joins)+ids == N-1
    for i,e in enumerate(joins):
        for f in joins[:i]:
            F0 = nx.restricted_view(H, [], (e,f))
            assert not nx.is_connected(F0)
            C["genuine ambient cut pairs"] += 1


def first_use():
    # A cycle of disjoint clique pieces joined by one true edge per step.
    # Enumerate reachable first edges for many connected initial sets.
    k = rng.randrange(3, 21)
    H = nx.Graph()
    for i in range(k):
        H.add_edges_from((3*i+a,3*i+b) for a,b in ((0,1),(0,2),(1,2)))
    ring = [(3*i+1, (3*i+3) % (3*k)) for i in range(k)]
    H.add_edges_from(ring)
    for _ in range(20):
        A = {rng.choice(list(H))}
        for _ in range(rng.randint(0, 3*k-2)):
            outside = {w for v in A for w in H[v]} - A
            A.add(rng.choice(sorted(outside)))
        assert nx.is_connected(H.subgraph(A))
        projected = {v//3 for v in A}
        starts = [(x,y) for x,y in ring if (x not in A or y not in A)
                  and (x//3 in projected or y//3 in projected)]
        assert len(starts) <= 2
        C["connected first-use projections"] += 1


def annuli():
    for _ in range(2000):
        L = rng.randrange(32, 10**10)
        d = rng.randint(1, 10**6)
        ell = []
        q = L//2
        while q >= 8:
            ell.append(q)
            q //= 2
        assert sum(ell) <= L
        assert 16**(len(ell)-1)*d >= d*(L//32)**4//16
        for i, x in enumerate(ell):
            assert 16**i * x**3 * 64 >= L**3
            C["geometric size comparisons"] += 1
        w = rng.randint(d, d*L**2)
        J = (2*w//d).bit_length()+2
        assert d*(2**(J-1)) > w
        C["doubling schedules"] += 1


def exponents():
    for i in range(4, 2049):
        delta = F(1, i)
        mu, p, b = delta/(2-delta), 1/(1-delta), 1/(2-delta)
        q = p+1
        assert mu == delta/2/(1-delta/2)
        assert 1/(1-b) == q and b*q == p
        assert 1+q > 3 and q > 2+delta
        assert 1/(1-mu) == (1+p)/2
        assert p*(1-delta) == 1
        assert (1-mu/delta)*delta == delta-mu
        C["burst and series exponents"] += 1


if __name__ == "__main__":
    refs()
    for _ in range(90):
        burst()
    for _ in range(320):
        bridges()
    for _ in range(70):
        first_use()
    annuli()
    exponents()
    for name, count in sorted(C.items()):
        print(name, "=", count)
    print("PASS finite geometry only. Synthetic hosts are not candidate minima.")
