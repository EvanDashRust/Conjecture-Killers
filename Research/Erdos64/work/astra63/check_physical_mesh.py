"""NetworkX. Synthetic test of cut, sparse-side and crossing-rank rules."""
import networkx as nx
from random import Random
from itertools import product
from collections import Counter
from fractions import Fraction

rng = Random(5801775)
count = Counter()


def contacts(H, S):
    return {w for v in S for w in H[v] if w not in S}


def lengths(H, u, v):
    if u == v:
        return [0]
    return sorted({len(P)-1 for P in nx.all_simple_paths(H, u, v)})


def check_cut(G, K, P, indices, A):
    X = set(P[indices[0]:indices[-1]+1])
    assert X <= K
    x, w = P[indices[0]], P[indices[-1]]
    routes = lengths(G.subgraph(K), x, w)
    J = G.subgraph(set(G)-set(K))
    y = P[indices[0]-1] if indices[0] else None
    b = P[indices[-1]+1] if indices[-1]+1 < len(P) else None
    if y is not None and b is not None and nx.has_path(J, y, b):
        count["cycle"] += 1
        for p, q in product(routes, lengths(J, y, b)):
            assert p+q+2 <= len(G) and p+q+2 >= 3
    else:
        count["terminal"] += 1
        L = [0] if y is None else [v+1 for v in lengths(J, P[0], y)]
        R = [0] if b is None else [v+1 for v in lengths(J, b, P[-1])]
        assert {i+j+k for i,j,k in product(L, routes, R)} <= set(A)
    Y = set()
    for v in K:
        for x in G[v]:
            if x not in K:
                Y.add(rng.choice([x,v]))
    for X in [set(K), *nx.connected_components(J)]:
        assert contacts(G, X-Y) <= X | Y
        count["restorations"] += 1

for G in nx.graph_atlas_g():
    if len(G)<3 or not nx.is_connected(G):
        continue
    for _ in range(3):
        s,t = rng.sample(list(G),2)
        opts = list(nx.all_simple_paths(G,s,t))
        A = [len(q)-1 for q in opts]
        P = rng.choice(opts)
        i,j = sorted(rng.sample(range(len(P)),2))
        K = set(P[i:j+1])
        for v in set(G)-set(P):
            if v in contacts(G,K) and rng.randrange(2):
                K.add(v)
        check_cut(G,K,P,[i,j],A)


def trial(m,n):
    H = nx.Graph()
    X,Y = list(range(m)), list(range(m,m+n))
    nx.add_path(H,X)
    nx.add_path(H,Y)
    rungs = []
    for _ in range(3*m):
        x,y = rng.randrange(m),rng.randrange(n)
        # Ensure the two order tests, including inversions.
        p = max([rng.randint(1,3)]+[abs(x-a)+abs(y-b)-d for a,b,d in rungs
                                    if (x-a)*(y-b)<0])
        if p > 1:
            inside = list(range(len(H),len(H)+p-1))
        else:
            inside = []
        nx.add_path(H,[X[x]]+inside+[Y[y]])
        rungs.append((x,y,p))
    Q = rng.randint(1,5)
    a=set()
    b=set()
    for i,j,p in rungs:
        if p <= Q and i not in a and j not in b:
            a.add(i)
            b.add(j)
    for i,j,p in rungs:
        diff = abs(sum(v<=i for v in a)-sum(v<=j for v in b))
        assert diff <= p+Q+2
        count["inversion_rank"] += 1
    d = nx.shortest_path_length(H, X[0], X[-1])
    assert (Q+3)*d >= len(a)-1
    s,t=-1,-2
    HH = H.copy()
    HH.add_edges_from((s,v) for v in X)
    HH.add_edges_from((v,t) for v in Y)
    S = nx.minimum_node_cut(HH,s,t)
    W = set(X)
    for C in nx.connected_components(H.subgraph(set(H)-S)):
        if C.intersection(X):
            W.update(C)
    assert not W.intersection(Y)
    assert nx.is_connected(H.subgraph(W))
    assert contacts(H, W-S) <= W|S
    assert nx.shortest_path_length(H.subgraph(W), X[0], X[-1]) == m-1
    count["sparse_cuts"] += 1

for _ in range(320):
    trial(rng.randint(4,17), rng.randint(4,17))

def exponent(y):
    return max(Fraction(9,10), (2+max(y,Fraction(4,5)))/3)
eps = Fraction(1,1000)
assert exponent(Fraction(1,2)) < 1-50*eps
assert exponent(1-4*eps) < 1-eps
assert exponent(1-48*eps) < 1-9*eps
assert 1-7*eps/10+4*eps/100 < 1-eps/100
for k in sorted(count):
    print(k,count[k])
print("strict exponent comparisons passed")
