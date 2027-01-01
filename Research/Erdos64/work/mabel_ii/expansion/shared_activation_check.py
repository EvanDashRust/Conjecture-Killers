"""Finite controls for shared_activation. Run with assertions enabled.

The random colors stand for usable sections; no atlas graph is claimed to
meet the asymptotic order condition. Marker restoration is checked separately
in an actual dyadic-free two-hub graph allowing internal degree two.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random

import networkx as nx

RNG = Random(88572)
SCORE = Counter()


def edge(x,y):
    return (min(x,y), max(x,y))


def path_edges(p):
    return {edge(x,y) for x,y in zip(p,p[1:])}


def full_paths(g, A, B):
    for x in sorted(A):
        for y in sorted(B):
            if x!=y:
                yield from nx.all_simple_paths(g,x,y)


def transit(g, A, B):
    yield from full_paths(g,A,B)
    for x in sorted(A&B):
        yield [x]


def hitting(g, paths):
    masks = {sum(1 << v for v in p) for p in paths}
    @lru_cache(None)
    def solve(mask):
        options = [p for p in masks if p&mask == p]
        if not options:
            return ()
        return max(((p,)+solve(mask ^ p) for p in options),key=len)
    pack = solve(sum(1 << x for x in g))
    for size in range(len(g)+1):
        for cut in combinations(sorted(g),size):
            mask = sum(1 << x for x in cut)
            if all(mask&p for p in masks):
                return pack,set(cut)
    raise AssertionError


def core(g,A):
    h = set(A)
    arcs = set()
    for p in full_paths(g,A,A):
        h.update(p)
        arcs.update(path_edges(p))
    assert {edge(x,y) for x,y in g.subgraph(h).edges} == arcs
    return h


def hanging(g,K):
    for w in nx.connected_components(g.subgraph(set(g)-K)):
        joins = set().union(*(g[x] for x in w)) & K
        assert len(joins)<=1
        if joins:
            yield next(iter(joins)), w


def test(g,H):
    F = g.subgraph(set(g)-H).copy()
    T = set().union(*(g[x] for x in H))-H
    assert T
    R = set(RNG.sample(sorted(T), RNG.randrange(1,len(T)+1)))
    green = {edge(x,y) for x,y in F.edges if RNG.randrange(3)==0}
    eligible = lambda p: bool(path_edges(p)&green)
    paths = [p for p in full_paths(F,R,T) if eligible(p)]
    packing,true_cover = hitting(F,paths)
    p = len(packing)
    assert len(true_cover) <= 3*p
    first = [p for p in full_paths(F,R,R) if eligible(p)]
    pack0,S0 = hitting(F,first)
    assert len(S0) <= 2*len(pack0) <= 2*p
    F0 = F.subgraph(set(F)-S0).copy()
    J = core(F0,R-S0)
    assert not any(edge(x,y) in green for x,y in F0.subgraph(J).edges)
    U = set()
    for x,w in hanging(F0,J):
        hh = F0.subgraph(w|{x})
        if any(eligible(path) for path in full_paths(hh,{x},w&T)):
            U.add(x)
    K0 = F0.subgraph(J)
    pack1,S1 = hitting(K0, list(transit(K0,R-S0,U)))
    assert len(S1)==len(pack1) <= p
    S = S0 | S1
    assert all(S.intersection(q) for q in paths)
    fs = F.subgraph(set(F)-S)
    keep = set().union(*(w for w in nx.connected_components(fs) if w & (R-S)))
    K = core(fs,keep & T)
    assert R-S <= K
    assert not any(edge(x,y) in green for x,y in F.subgraph(K).edges)
    groups = list(hanging(fs,K))
    offers = {}
    for x,w in groups:
        assert not w & T
        arcs = {edge(i,j) for i,j in fs.subgraph(w|{x}).edges}
        seen = set()
        for pth in full_paths(F.subgraph(w|{x}|S),{x},S):
            if len(pth)>2 and set(pth[1:-1]) <= w:
                seen.update(path_edges(pth))
                if eligible(pth) and (path_edges(pth) & arcs & green):
                    offers[x] = pth
        assert arcs <= seen
        SCORE["verified last cuts"] += 1
    approaches = list(transit(fs.subgraph(K),R-S,set(offers)))
    pk,Z = hitting(fs.subgraph(K),approaches)
    assert len(pk)==len(Z)
    open_used = set()
    for mask in pk:
        q = next(path for path in approaches if sum(1 << x for x in path) == mask)
        whole = q+offers[q[-1]][1:]
        assert len(whole) == len(set(whole)) and eligible(whole)
        assert whole[-1] in S and not set(whole[:-1]) & S
        assert not open_used & set(whole[:-1])
        open_used.update(whole[:-1])
        SCORE["extended paths to first cut"] += 1
    U1 = set().union(*(w for w in nx.connected_components(fs.subgraph(K-Z)) if w & (R-S-Z)))
    for x,w in groups:
        if x in U1:
            U1.update(w)
    assert R - S - Z <= U1
    assert all(set(g[x]) <= U1 | Z | S | H for x in U1)
    assert not any(edge(x,y) in green for x,y in g.subgraph(U1).edges)
    SCORE["tests"] += 1
    SCORE["both cuts nonempty"] += bool(S0 and S1)


def example():
    g = nx.Graph()
    pairs = []
    for k in range(16):
        v = 2+5*k
        nx.add_path(g,[0,v,v+1,v+2,v+3,1])
        nx.add_path(g,[v+1,v+4,v+2])
        pairs.append(([0,v,v+1,v+2,v+3,1],[0,v,v+1,v+4,v+2,v+3,1]))
    assert nx.is_biconnected(g)
    lengths = Counter(len(c) for c in nx.simple_cycles(g))
    assert set(lengths) == {3,10,11,12}
    f = g.subgraph(set(g)-{0,1})
    assert all(len(set(w)&set(g[0]))==1 for w in nx.connected_components(f))
    cycles = 0
    for i in range(0,16,2):
        for a in pairs[i]:
            for b in pairs[i+1]:
                p = a+b[-2:0:-1]
                assert len(set(p)) == len(p)
                assert all(g.has_edge(x,y) for x,y in zip(p,p[1:]+p[:1]))
                cycles += 1
    print("Two-label control, actual length counts",sorted(lengths.items()))
    print(cycles,"independent realizations over 8 pairs, exclusive first-hub packing number 1")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    example()
    for g in nx.graph_atlas_g():
        if 3 <= len(g) <= 7 and nx.is_biconnected(g):
            test(g,{RNG.choice(list(g))})
            test(g,set(RNG.sample(list(g), 2)))
    for key,num in sorted(SCORE.items()):
        print(key,num)
    print("Directed starting set, both return cores and full-star inheritance passed")
