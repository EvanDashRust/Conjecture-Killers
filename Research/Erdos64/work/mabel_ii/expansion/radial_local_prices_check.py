"""Graph and arithmetic checks for the frame and bounded-list proofs."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import math
import random

import networkx as nx


rng = random.Random(878)
C = Counter()


def thinning():
    t = rng.randrange(3,7)
    leaves = rng.randrange(4,8)
    m = t*(leaves+1)
    sites = list(range(t,m,t))
    G = nx.path_graph(m+1)
    owners = ["red","green","blue"]
    for x in sites:
        hub = rng.choice(owners)
        arm = [x]+[(x,j) for j in range(rng.randrange((t-3)//2+1))]+[hub]
        nx.add_path(G,arm)
    for path in nx.all_simple_paths(G,0,m):
        used = {min(a,b) for a,b in zip(path,path[1:])
                if isinstance(a,int) and isinstance(b,int)}
        missing = set(range(m))-used
        pieces = [j for j in missing if j-1 not in missing]
        tips = [i for i in sites if i in path]
        assert all(i in tips for i in pieces)
        turns = sum(isinstance(a,int) and not isinstance(b,int)
                    for a,b in zip(path,path[1:]))
        assert turns == len(pieces)
        if turns:
            assert len(missing) >= turns*t
            assert len(path)-1 < m
        C["thinned forest paths"] += 1


def increment_test():
    for m in range(5,16):
        for x,u,y,v in combinations(range(m+1),4):
            p = 2+(x+y+u+v)%4
            first = [x]+[("a",j) for j in range(p-1)]+[y]
            second = [u]+[("b",j) for j in range(p-1)]+[v]
            G = nx.path_graph(m+1)
            nx.add_path(G,first)
            nx.add_path(G,second)
            rev = list(range(x))+first+list(range(y-1,u,-1))+second+list(range(v+1,m+1))
            assert nx.is_simple_path(G,rev)
            assert 2*p-((len(rev)-1-m)-(p+u-v)) == p+2*u-x-y
            C["fixed-price signed reversals"] += 1


def frame():
    H = rng.randrange(15,33)
    width = rng.randrange(2,5)
    G = nx.grid_2d_graph(4*H,width)
    P = [(i,0) for i in range(4*H)]
    o,p = P[0],P[-1]
    f = nx.single_source_shortest_path_length(G,o)
    g = {}
    for j in reversed(range(f[p]+1)):
        high = G.subgraph([x for x in G if f[x]>=j])
        for x in nx.node_connected_component(high,p):
            g.setdefault(x,j)
    assert all(g[x] == i for i,x in enumerate(P))
    old = set()
    for a in [0,H,2*H,3*H]:
        b = a+H-1
        S = {x for x in G if g[x] in [a+1,b-1]}
        inside = nx.node_connected_component(G.subgraph(set(G)-S),P[a+H//2])
        F = G.subgraph(inside | set(nx.node_boundary(G,inside)))
        assert not old & set(F)
        old.update(F)
        assert all(v in S or G.degree(v)==F.degree(v) for v in F)
        assert all(a <= g[v] <= b for v in F)
        middle = P[a+H//3:a+2*H//3]
        blocks = [U for U in nx.biconnected_components(F) if set(middle)<=U]
        assert len(blocks) == 1
        sites = [i for i,x in enumerate(P) if x in blocks[0]]
        assert max(sites)-min(sites) >= H//5
        assert len(sites)==max(sites)-min(sites)+1
        C["physical frames and pole choices"] += 1


def interval_budget():
    for i in range(21,501):
        A = Fraction(i,10)
        k = math.ceil(200*(A+1))
        for d in [int(10**6*k), 10**8*k + 911]:
            H = d//(10*k)
            start = math.ceil(Fraction(d,10))
            assert start+k*H < d//4 - d//25
            assert start > d//16
            assert d//100-H >= Fraction(d,125)
            assert Fraction(d,25) < d//16-1
            assert d+(k-2)*Fraction(d,125) > A*d
            C["frame scale margins"] += 1


if __name__ == "__main__":
    for _ in range(250):
        thinning()
    for _ in range(20):
        frame()
    increment_test()
    interval_budget()
    for key in sorted(C):
        print(key,C[key])
    print("All checks passed")
