"""Exact binary frontier ranks and growth counts, independent of graph order tests."""

from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            i = v.bit_length()-1
            if i in pivots:
                v ^= pivots[i]
            else:
                pivots[i] = v
                break
    return len(pivots)


def prepare(graph):
    edges = list(graph.edges())
    idx = {frozenset(e):i for i,e in enumerate(edges)}
    incidence = {v:sum(1 << idx[frozenset((v,u))] for u in graph[v])
                 for v in graph}
    def code(cycle):
        return sum(1 << idx[frozenset((a,b))]
                   for a,b in zip(cycle,cycle[1:]+cycle[:1]))
    basis = list(map(code,nx.cycle_basis(graph)))
    circuits = list(map(code,nx.simple_cycles(graph)))
    masks = []
    for D in range(3,min(len(graph),7)+1):
        short = [c for c in circuits if c.bit_count()<=D]
        missing = len(basis)-rank(short)
        reach = []
        for i in range(len(edges)):
            y = 1 << i
            for row in short:
                if row & (1 << i):
                    y |= row
            reach.append(y)
        masks.append((missing,reach))
    return edges,incidence,basis,masks


def comp(edges):
    groups=[]
    for x,y in edges:
        merged={x,y}
        for row in groups[:]:
            if merged&row:
                merged|=row
                groups.remove(row)
        groups.append(merged)
    return groups


def test():
    rng=Random(111207)
    out=Counter()
    graphs=[g for g in nx.graph_atlas_g()
            if 3<=len(g)<=6 and nx.is_biconnected(g)]
    graphs.extend(nx.wheel_graph(i) for i in range(7,16))
    for G in graphs:
        edges,incidence,basis,masks=prepare(G)
        if len(G)<=5:
            samples=range(1,(1 << len(edges))-1)
        else:
            samples=[rng.randrange(1,(1 << len(edges))-1) for _ in range(220)]
        for J in samples:
            left=comp(e for i,e in enumerate(edges) if J>>i&1)
            right=comp(e for i,e in enumerate(edges) if not (J>>i&1))
            front=[v for v in G if incidence[v]&J and incidence[v]&~J]
            count=len(front)
            assert all(len(group.intersection(front))>=2 for group in left+right)
            # Matrix image of the full binary cycle space.
            image=rank(sum(((row & J & incidence[v]).bit_count()%2)<<i
                           for i,v in enumerate(front)) for row in basis)
            assert image==count-len(left)-len(right)+1
            assert 2*image>=count-2*len(left)+2
            out["partitions"]+=1
            out["disconnected fronts"]+=len(left)>1
            for loss,reach in masks:
                after=J
                for i,r in enumerate(reach):
                    if J>>i&1:
                        after|=r
                gain=(after^J).bit_count()
                served=sum(bool((after^J)&incidence[v]) for v in front)
                assert 2*gain>=served>=image-loss
                assert 4*gain>=count-2*len(left)+2-2*loss
                out["wave inequalities"]+=1
                out["positive lower estimates"]+=image>loss
        out["graphs"]+=1
    print("Exact interface tests",dict(out))


def ordered_growth():
    # The polynomial losses must be beaten throughout the iteration,
    # including the round right after the largest polynomial ratio.
    for d in (2,3,7,19,53):
        for p in (4,5,6):
            turning = next(i for i in range(10000)
                           if d*(i+2)**p <= (d+1)*(i+1)**p)
            best=(turning+1)**p*d**turning
            scale=(d+1)**turning
            for j in range(1000):
                assert (j+1)**p*d**j*scale<=best*(d+1)**j
    print("Polynomial-to-geometric comparisons",15000)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test()
    ordered_growth()
