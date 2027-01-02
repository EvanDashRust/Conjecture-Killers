"""Integer controls for trace_budget and trace_turns."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from math import factorial
import random

import networkx as nx


stats = Counter()
rnd = random.Random(838)


def rank(data):
    pivots = {}
    for a in data:
        while a:
            j = a.bit_length()
            if j not in pivots:
                pivots[j] = a
                break
            a ^= pivots[j]
    return len(pivots)


def make_cycles(G, E):
    index = {frozenset(e): i for i, e in enumerate(E)}
    result = []
    for p in nx.simple_cycles(G):
        e = sum(1 << index[frozenset((a,b))] for a,b in zip(p,p[1:]+p[:1]))
        result.append(e)
    return sorted(set(result))


def subgraphs(E, cycles):
    out = []
    for mask in sorted(range(1, 1<<len(E)), key=int.bit_count):
        inside = [c for c in cycles if c & mask == c]
        if inside:
            g = nx.Graph(e for i,e in enumerate(E) if mask>>i&1)
            if nx.is_connected(g):
                span = 0
                for c in inside:
                    span |= c
                out.append((mask,inside,rank(inside),span))
    return out


def cost(W, c):
    return sum(u for e,u in enumerate(W) if c>>e & 1)


def spectrum(W, cycles, dim):
    chosen = []
    for c in sorted(cycles, key=lambda c: (cost(W,c),c)):
        if rank(chosen+[c]) > len(chosen):
            chosen.append(c)
    assert len(chosen)==dim
    values = [cost(W,c) for c in chosen][::-1]
    for r in set(values):
        assert rank(c for c in cycles if cost(W,c)<r)==sum(v<r for v in values)
    return values


def coord(c, forms):
    return sum((((f&c).bit_count()&1)<<i) for i,f in enumerate(forms))


def dual(W, cycles, r, dim, m):
    t = spectrum(W,cycles,dim)[r-1]
    if not t:
        return [], t
    short = [c for c in cycles if cost(W,c)<t]
    forms = []
    for f in range(1, 1<<m):
        if any((f&c).bit_count() & 1 for c in short):
            continue
        trial = forms+[f]
        if rank(coord(c,trial) for c in cycles)>len(forms):
            forms.append(f)
            if len(forms)==r:
                break
    assert len(forms)==r
    return forms,t


def carrier(Hs, cycles, forms, allowed):
    j = rank(coord(c,forms) for c in cycles)
    for H in Hs:
        m, inside, rho, edges = H
        if m & ~allowed:
            continue
        if rho>=j and rank(coord(c,forms) for c in inside)==j:
            assert j==rho
            return H
    raise AssertionError


def traces(G):
    E = sorted(G.edges)
    m = len(E)
    cyc = make_cycles(G,E)
    Hs = subgraphs(E,cyc)
    dim = rank(cyc)
    assert dim == m-len(G)+1
    for _ in range(15):
        h = rnd.randrange(1,5)
        W = [[0]*m for i in range(h)]
        for i in range(m):
            for j in range(4):
                W[rnd.randrange(h)][i] += 1
        for ids in [[1]*h, [rnd.randint(1,dim) for _ in W]]:
            tests = [dual(w,cyc,r,dim,m) for w,r in zip(W,ids)]
            forms = [f for fs,t in tests for f in fs]
            if not forms:
                continue
            M,_,s,edges = carrier(Hs,cyc,forms,(1<<m)-1)
            stats["joint representatives"] += 1
            if s<len(forms):
                stats["dependent coordinates"] += 1
            paid = 0
            for w,r,(fs,t) in zip(W,ids,tests):
                if t==0:
                    continue
                _, cc, rr, U = carrier(Hs,cyc,fs,M)
                assert rr==r and U & ~edges == 0
                assert all(cost(w,c)>=t for c in cc)
                assert cost(w,U)>=t
                paid += cost(w,U)
                stats["internal rank restrictions"] += 1
                if r>1:
                    stats["noninitial thresholds"] += 1
            assert paid <= 4*edges.bit_count()
            if max(ids)==1:
                assert sum(t for fs,t in tests) <= 4*edges.bit_count()
                stats["fractional single rows"] += 1


def boundary_turns(G):
    E = sorted(G.edges)
    cycles = make_cycles(G,E)
    dim = rank(cycles)
    for t in range(1, len(G)):
        for a in combinations(G,t):
            A = set(a)
            if not nx.is_connected(G.subgraph(A)):
                continue
            B = set(G)-A
            cut = [(x,y) if x in A else (y,x) for x,y in E if (x in A) != (y in A)]
            weight = [int(x in A or y in A) for x,y in E]
            price = spectrum(weight,cycles,dim)[0]
            T = nx.Graph()
            T.add_nodes_from(range(len(cut)))
            for i,j in combinations(T,2):
                d = 2+nx.shortest_path_length(G.subgraph(A),cut[i][0],cut[j][0])
                if d <= price:
                    T.add_edge(i,j)
            for C in nx.connected_components(G.subgraph(B)):
                I = [k for k,e in enumerate(cut) if e[1] in C]
                assert set(I) <= nx.node_connected_component(T,I[0])
                stats["paid exterior components"] += 1
            # Parity and turn costs for all colorings on a fixed actual cut.
            for mask in range(1,1<<(len(cut)-1)):
                choices = [(e,f) for i,e in enumerate(cut) if mask>>i & 1
                           for j,f in enumerate(cut) if not (mask>>j & 1)]
                if not any(nx.has_path(G.subgraph(B),e[1],f[1]) for e,f in choices):
                    continue
                color = sum(1 << E.index(tuple(sorted(e))) for i,e in enumerate(cut)
                            if mask>>i & 1)
                assert any(cost(weight,c)<=price and (color&c).bit_count()%2 for c in cycles)
                d = min(2+nx.shortest_path_length(G.subgraph(A),e[0],f[0]) for e,f in choices)
                assert d<=price
                stats["incidence parity crossings"] += 1


def budgets():
    # The tail correction used when edge weights of sampled tests exceed a.
    for n in range(1,20):
        for j in range(1,n+1):
            p = Fraction(1,j*n)
            pmf = [(1-p)**n]
            for i in range(n):
                pmf.append(pmf[-1]*Fraction(n-i,i+1)*p/(1-p) if p!=1 else Fraction(1))
            for a in range(1,n+1):
                assert sum(k*pmf[k] for k in range(a+1,n+1))<=Fraction(1,factorial(a))
                stats["binomial moments"] += 1


if __name__ == "__main__":
    assert __debug__
    for G in nx.graph_atlas_g():
        if len(G) < 3 or len(G)>6 or not nx.is_biconnected(G):
            continue
        if len(G)<=5 or len(G.edges)<=9:
            boundary_turns(G)
        if len(G)<=5 or len(G.edges)<=8:
            traces(G)
    budgets()
    for key,v in sorted(stats.items()):
        print(key, v)
    print("PASS. Local basis costs, small optimal supports, traces and sampling.")
