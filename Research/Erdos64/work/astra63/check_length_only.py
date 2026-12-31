"""Profile checks. Uses NetworkX only to get small graphs."""
from collections import Counter
import networkx as nx


def inventory(G):
    edges = {frozenset(e):i for i,e in enumerate(G.edges())}
    C = []
    for L in nx.simple_cycles(G):
        C.append((len(L), sum(1 << edges[frozenset((a,b))]
                              for a,b in zip(L,L[1:]+L[:1]))))
    F = Counter()
    def add(i, A, mask):
        F[tuple(sorted(A))] += 1
        for j in range(i,len(C)):
            l, E = C[j]
            if E & mask == 0:
                add(j+1,A+(l,),mask|E)
    add(0,(),0)
    return [p for p,k in F.items() if k&1]


def valuation(F, r):
    terms = Counter()
    for g in F:
        for m in range(1 << len(g)):
            h = tuple(sorted(v for i,v in enumerate(g) if m>>i&1))
            w = sum(g)-sum(h)
            terms[h] ^= 1 << w
    cost = None
    for h, z in terms.items():
        if not z:
            continue
        powers = []
        while z:
            u = z & -z
            powers.append(u.bit_length()-1)
            z ^= u
        for i in range(max(powers)+1):
            if sum((j&i)==i for j in powers)%2:
                assert sum(h)+i >= r
                if cost is None or sum(h)+i < cost:
                    cost = sum(h)+i
                break
    return cost


def template(p):
    return [(),(2*p+1,), (p-1,p+1),(p-1,p+2),(p-1,2*p+1),
            (p-1,2*p+2),(p+1,2*p-1),(p+2,2*p-1)]

tests = 0
for G in nx.graph_atlas_g():
    if 3<=len(G)<=6:
        F = inventory(G)
        r = G.size()-len(G)+nx.number_connected_components(G)
        assert valuation(F,r)>=r
        tests += 1
print("graph family polynomials",tests)
for j in range(2,15):
    P = 1<<j
    F = template(P)
    assert valuation(F, 2*P) == 2*P
    assert len(set(F))==8 and max(map(sum,F)) == 3*P+1
    assert all(l & (l-1) and l >= P-1 for g in F for l in g)
    assert [g for g in F if g and not sum(g)&(sum(g)-1)]==[(P-1,P+1)]
print("power rank tables",13)
for r in range(25,65):
    R = (r+7)//8*8
    W = [()]
    for j in range(3,7):
        if R>>j & 1:
            W = [v+w for v in W for w in template(1<<(j-1))]
    assert valuation(W,r) == R and W.count(())==1
    if r>=34:
        assert max(map(sum,W)) <= 2*r-2
print("rounded rank tests",40)
