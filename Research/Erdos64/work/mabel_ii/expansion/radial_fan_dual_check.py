"""Finite controls for radial_fan_dual.md and radial_angle_support.md."""
from collections import Counter
from fractions import Fraction
import random
import networkx as nx

rng = random.Random(202701021123)
cnt = Counter()


def cover(b, intervals):
    costs = [0]
    optimal = [[]]
    for i in range(1, b+1):
        candidates = [(costs[a-1]+c, a, d, c)
                      for a,d,c in intervals if a <= i <= d]
        if not candidates:
            return None, i
        value,a,d,c = min(candidates)
        costs.append(value)
        optimal.append(optimal[a-1]+[(a,d,c)])
    lambdas = [0]+[v-u for u,v in zip(costs, costs[1:])]
    assert min(lambdas) == 0
    for a,d,c in intervals:
        assert sum(lambdas[a:d+1]) <= c
    for a,d,c in optimal[-1]:
        assert sum(lambdas[a:d+1]) == c
    for first,last in zip(optimal[-1], optimal[-1][2:]):
        assert first[1] + 2 <= last[0]
    return lambdas, optimal[-1]


def make_fixture(b, h, drop):
    G = nx.Graph()
    for i in range(b+1):
        G.add_edge(i,i+1,weight=int(i<b))
    intervals = []
    for i in range(1,b+1):
        for offset in range(1,5):
            j = i+offset-1
            if j>b:
                continue
            cost = rng.randrange(5*h//8, h)
            if i<=drop<=j:
                cost += h
            G.add_edge(i-1,j+1,weight=cost)
            if cost < h:
                intervals.append((i,j,cost))
    lambdas, chosen = cover(b, intervals)
    if lambdas is None:
        assert chosen == drop
        Q = G.subgraph(set(G)-{drop})
        assert nx.shortest_path_length(Q,0,b+1,weight="weight") >= h
        cnt["uncovered"] += 1
        return
    assert sum(lambdas)>20*h
    choice = max((chosen[::2],chosen[1::2]),key=lambda q:sum(a[2] for a in q))
    used = set()
    total = 0
    for l,r,c in choice:
        used.update(range(l,r+1))
        total += c
        if total>=h:
            break
    assert total == sum(lambdas[i] for i in used)
    H = G.subgraph(set(G)-used)
    d = nx.shortest_path_length(H,0,b+1,weight="weight")
    assert h<=d<=2*h+b
    cnt["retained"] += 1


def random_intervals():
    for b in range(2,18):
        for _ in range(20):
            intervals = [(i, rng.randrange(i,b+1), rng.randrange(1,40))
                         for i in range(1,b+1) for _ in range(3)]
            f,chosen = cover(b, intervals)
            # Independent shortest-walk calculation of the interval cost.
            D = nx.DiGraph()
            for i in range(1,b+1):
                D.add_edge(i, i-1, weight=0)
            for i,j,w in intervals:
                D.add_edge(i-1,j,weight=min(w,D.get_edge_data(i-1,j,{}).get("weight",w)))
            price = nx.shortest_path_length(D,0,b,weight="weight")
            assert sum(f)==price==sum(row[2] for row in chosen)
            cnt["dual"] += 1


def support():
    for m in range(5,30):
        R = nx.path_graph(m+2)
        marker = (0,m+1)
        R.add_edge(*marker)
        near = rng.randrange(1,m-2)
        far = rng.randrange(near+1,m)
        nx.add_path(R,[near,"a", "b", "w", far])
        # The second ear is allowed to share both sites and genuine edges
        # with the first, and its arrival can be a different old site.
        c = rng.choice([i for i in range(1,m+1) if i!=near])
        new = [near,"a", "u", "z", "w", "s",c]
        nx.add_path(R,new)
        assert nx.is_biconnected(R)
        R.remove_edge(*marker)
        assert any("u" in p and "z" in p and "s" in p
                   for p in nx.all_simple_paths(R,0,m+1))
        cnt["supports"] += 1


def scales():
    for a in range(1,10):
        for r in range(1,10):
            depth = (400+a*r-1)//(a*r)
            theta = min(Fraction(1,2000*depth),Fraction(r,2000))
            e = 1-15*depth*theta
            B = e-4*theta
            m = B-theta
            L = B-4*theta
            assert e>Fraction(9,10)
            assert m > 3*theta
            assert L-theta>e-15*theta
            assert L+3*theta < B
            cnt["scales"] += 1


if __name__ == "__main__":
    random_intervals()
    for _ in range(24):
        make_fixture(150, 2500, 0)
        make_fixture(150, 2500, rng.randrange(1,151))
    support()
    scales()
    print("PASS  interval dual, true path after removal, simultaneous support")
    print("  ".join("%s=%d" % p for p in cnt.items()))
