"""Test the exact spoke pairing, barrier and arbitrary-cut formula.

Actual dyadic-free minimum examples are not available. The small positive
fixtures use hereditary minimality inside one graph, as required in the
deletion argument. General cut tests need no such minimality.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random

import networkx as nx

R = Random(530027)
COUNT = Counter()


def subsets(A):
    A = sorted(A)
    for size in range(len(A)+1):
        yield from (set(row) for row in combinations(A, size))


def threshold(g, defects):
    if not len(g):
        return False
    d = [v for _, v in g.degree()]
    return min(d) >= 2 and sum(x == 2 for x in d) <= defects


def minimal(g, defects):
    return threshold(g, defects) and all(
        not threshold(g.subgraph(S), defects) for S in subsets(g) if S != set(g))


def endpoints(g, H):
    return [(x,y) for x in sorted(set(g)-H) for y in sorted(g[x]) if y in H]


def barrier(g, H, tokens):
    T = Counter(x for x,y in tokens)
    best = -1
    for S in subsets(set(g)-H):
        c = list(nx.connected_components(g.subgraph(set(g)-H-S)))
        odd = [w for w in c if sum(T[x] for x in w) % 2]
        d = sum(T[x] for x in S)+len(odd)-2*len(S)
        if d > best:
            best = d
            witness = S,c,odd
    S,c,odd = witness
    for x in S:
        assert T[x]+sum(bool(set(g[x]) & w) for w in odd) >= 4
        for w in c:
            assert len(set(g[x])-w) >= 3
    return best,S,c


def twin(g, H, tokens):
    f = g.subgraph(set(g)-H)
    j = nx.Graph()
    for x in f:
        j.add_edge((x,0),(x,1))
    for x,y in f.edges:
        j.add_edges_from(((x,i),(y,k)) for i in range(2) for k in range(2))
    for a,(x,y) in enumerate(tokens):
        j.add_edge((-1,a),(x,0))
        j.add_edge((-1,a),(x,1))
    return len(j)-2*len(nx.max_weight_matching(j, maxcardinality=True))


def direct(g, H, tokens):
    # Enumerate the actual ordinary open portions and then pack disjoint
    # masks, independently of both matching and odd-component formulas.
    f = g.subgraph(set(g)-H)
    choices = set()
    for ((x,a),(y,b)) in combinations(tokens, 2):
        for p in ([[x]] if x == y else nx.all_simple_paths(f,x,y)):
            closed = [a,*p,b]
            assert (a == b and len(set(closed)) == len(closed)-1
                    or a != b and len(set(closed)) == len(closed))
            assert all(g.has_edge(u,v) for u,v in zip(closed,closed[1:]))
            choices.add(sum(1 << i for i in p))
    @lru_cache(None)
    def pack(rem):
        return max((1+pack(rem ^ p) for p in choices if p & rem == p), default=0)
    return len(tokens)-2*pack(sum(1 << i for i in f))


def test(g, H, tokens):
    d,S,c = barrier(g,H,tokens)
    assert d == twin(g,H,tokens) == direct(g,H,tokens)
    COUNT["barrier and packing"] += 1
    COUNT["nonempty least S"] += bool(S)
    COUNT["multiple tokens at a foot"] += len(tokens) > len(set(x for x,y in tokens))
    if max(nx.core_number(g).values(),default=0) <= 2:
        low = sum(x < 3 for _,x in g.degree())
        assert d <= 2*len(H)-len(g.subgraph(H).edges)+low
        COUNT["orientation"] += 1
    return d,S,c


def uniform_star(g,y):
    # A fixed tree to support every even selection, in the hereditary
    # one-defect class only. Choose a different elimination order at each y.
    low = [x for x in g if g.degree(x)<3 and x != y]
    first = low[0] if low else min(x for x in g if x!=y and g.degree(x)<=3)
    order = [first]
    left = set(g)-{first}
    while len(left)>1:
        v = min(x for x in left if x!=y and len(left & set(g[x]))<=2)
        order.append(v)
        left.remove(v)
    assert left == {y}
    forest = nx.Graph()
    forest.add_nodes_from(order)
    for i,v in enumerate(order[1:],1):
        p = min(set(order[:i]) & set(g[v]))
        forest.add_edge(v,p)
    spoke = []
    for v in g[y]:
        leaf = len(g)+len(spoke)
        spoke.append(leaf)
        forest.add_edge(leaf,v)
    assert nx.is_tree(forest) and max(dict(forest.degree()).values())<=3
    root = order[0]
    parent = {v:p for p,v in nx.bfs_edges(forest,root)}
    for chosen in subsets(spoke):
        if len(chosen)%2:
            continue
        active = nx.Graph()
        for x in chosen:
            while x != root:
                p = parent[x]
                if active.has_edge(x,p):
                    active.remove_edge(x,p)
                else:
                    active.add_edge(x,p)
                x = p
        assert max(dict(active.degree()).values(),default=0)<=2
        assert {x for x in active if active.degree(x)==1} == chosen
        COUNT["uniform even choices"] += 1


def minimum_tests(g, d):
    COUNT["hereditary class "+str(d)] += 1
    for y in g:
        if d == 1:
            uniform_star(g,y)
        calls = endpoints(g, {y})
        for R0 in subsets(range(len(calls))):
            tokens = [calls[i] for i in R0]
            deficit,S,c = test(g, {y},tokens)
            assert not S
            assert deficit == sum(sum(x in W for x,b in tokens)%2 for W in c)
            COUNT["all selected stars"] += 1
    H = {v for v in g if g.degree(v) >= 4}
    if not g.subgraph(H).number_of_edges():
        for J in subsets(H):
            if len(J) < 2:
                continue
            T = endpoints(g,J)
            for tokens in [T,T[::2]]:
                deficit,S,c = test(g,J,tokens)
                bound = sum(2 if g.degree(v) == 4 else 1 for v in J)
                assert deficit <= bound-2*len(S)
                assert len(c) <= bound
                for W in c:
                    assert any(len(set(g[x])-W) <= 2 for x in J)
                COUNT["several high labels"] += 1


def negative():
    g = nx.Graph()
    for t in range(4):
        a = 2+4*t
        g.add_edges_from((x,y) for x,y in combinations(range(a,a+4),2) if (x,y) != (a,a+1))
        g.add_edges_from([(0,a),(1,a+1)])
    assert nx.is_biconnected(g)
    assert all(min(g.degree(x),g.degree(y)) == 3 for x,y in g.edges)
    assert min(x for _,x in g.degree()) == 3
    assert threshold(g.subgraph(set(g)-set(range(2,6))),0)
    # For this larger example use the explicit barrier S={1} and matching.
    assert twin(g,{0},endpoints(g,{0})) == 2
    assert nx.number_connected_components(g.subgraph(set(g)-{0,1})) == 4
    print("Order comparison control: 2-connected, high independent, four spokes, two unpaid")
    w = nx.wheel_graph(5)
    assert minimal(w,0)
    assert direct(w,{0},endpoints(w,{0})) == 0
    f = w.subgraph([1,2,3,4])
    assert all(set(p) & set(q) for p in nx.all_simple_paths(f,1,3)
                               for q in nx.all_simple_paths(f,2,4))
    print("Wheel control: free pairing works, prescribed opposite pairing fails")


def run():
    negative()
    for g in nx.graph_atlas_g():
        if len(g) < 3 or not nx.is_connected(g):
            continue
        for d in (0,1):
            if minimal(g,d):
                minimum_tests(g,d)
        H = set(R.sample(list(g), R.randrange(1,len(g))))
        tokens = endpoints(g,H)
        test(g,H,tokens)
        test(g,H,[xy for xy in tokens if R.randrange(2)])
    for k,v in sorted(COUNT.items()):
        print(k,v)
    print("Direct simple-path packings, twin matchings and all least barriers agree")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
