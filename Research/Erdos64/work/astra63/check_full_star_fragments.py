"""Synthetic expanding-step and split accounting, with explicit graph stars.
No expansion or asymptotic input is tested. Requires networkx.
"""
from math import log
from random import Random
from collections import Counter
from itertools import count
import networkx as nx
rng = Random(92161)
cnt = Counter()


def groups(units,u):
    batch = []
    size = 0
    for S in units:
        assert 0 < len(S) <= u
        batch.append(S)
        size += len(S)
        if size >= u:
            yield batch
            batch = []
            size = 0
    if batch:
        yield batch


def dfs_cut(G,u):
    cuts = set()
    roots = {}
    trees = []
    for V in nx.connected_components(G):
        H = G.subgraph(V)
        root = min(V)
        tree = nx.dfs_tree(H,root)
        trees.append((root,tree))
        roots.update(nx.single_source_shortest_path_length(tree,root))
    for root,tree in trees:
        for v in nx.dfs_postorder_nodes(tree,root):
            if v not in cuts and len(nx.descendants(tree,v))+1 > u:
                cuts.add(v)
                cuts.update(nx.ancestors(tree,v))
    assert all(len(C) <= u for C in nx.connected_components(G.subgraph(set(G)-cuts)))
    assert len(cuts) <= (max(roots.values(),default=0)+1)*len(G)//(u+1)
    return cuts


def verify():
    # Q is a prescribed deletion with arbitrary high-degree incidence.
    fresh = count()
    Q = {next(fresh) for _ in range(rng.randint(1,5))}
    robust = {next(fresh) for _ in range(rng.randint(12,32))}
    G = nx.Graph()
    G.add_nodes_from(robust|Q)
    sides = []
    for _ in range(rng.randint(10,45)):
        size = rng.randint(1,5)
        W = {next(fresh) for _ in range(size)}
        sites = sorted(W)
        nx.add_path(G,sites)

        poles = rng.sample(sorted(robust),rng.randint(1,2))
        G.add_edge(sites[0],poles[0])
        G.add_edge(sites[-1],poles[-1])
        sides.append((W,set(poles)))
    for x in sorted(set(G)-Q):
        for y in sorted(Q):
            if rng.randrange(3):
                G.add_edge(x,y)
    E = {v for v in G if rng.randrange(7)==0}
    dirty = [(W,P) for W,P in sides if W & E]
    D = set().union(*(W for W,P in dirty))
    DP = set().union(*(P for W,P in dirty))
    poles = {frozenset(W):P for W,P in dirty}
    u = rng.randint(9,23)
    Q |= dfs_cut(G.subgraph(set(G)-Q-D),u)
    other = list(nx.connected_components(G.subgraph(set(G)-Q-D)))
    pieces = []
    for batch in groups(other,u):
        child = set().union(*batch)|Q
        pieces.append((child,Q|(child & (DP|E))))
    for batch in groups([W for W,P in dirty],u):
        contacts = set().union(*(poles[frozenset(W)] for W in batch))
        child = set().union(*batch)|Q|contacts
        pieces.append((child,Q|contacts|(child&E)))
    assert set().union(*(S for S,M in pieces)) == set(G)
    appearances = Counter(v for S,M in pieces for v in S)
    for S,M in pieces:
        assert M <= S
        for x in S-M:
            assert x not in E
            assert appearances[x] == 1
            assert set(G[x]) <= S
            cnt["intact_stars"] += 1
    assert sum(len(M) for S,M in pieces) <= 5*len(E)+len(pieces)*len(Q)
    cnt["examples"] += 1
    cnt["dirty_sides"] += len(dirty)
    cnt["batches"] += len(pieces)


for _ in range(130):
    verify()
for _ in range(1000):
    # Check the coefficient of e on the logarithm scale at lambda=1/4000.
    C = rng.randint(4,10**5)
    L = (log(C)+1)*20000 + rng.randrange(10**6)
    assert log(2*C)+.8*L/4000 < L/4000
    cnt["potential_scales"] += 1
for key in sorted(cnt):
    print(key,cnt[key])
