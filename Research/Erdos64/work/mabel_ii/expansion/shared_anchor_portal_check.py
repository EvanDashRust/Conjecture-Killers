"""Run python -B shared_anchor_portal_check.py with NetworkX."""
from itertools import combinations, product
from random import Random
import networkx as nx

rng = Random(52301)


def portal():
    cases = fans = singles = 0
    for _ in range(2000):
        H = nx.Graph()
        H.add_nodes_from(range(9))
        H.add_edges_from((a,b) for a,b in combinations(range(9),2)
                         if b >= 3 and rng.randrange(4) == 0)
        R = rng.randint(2,6)
        paths = [p for i in range(3) for p in nx.all_simple_paths(H,i,8,cutoff=R)
                 if min(p[1:])>=3]
        if not paths:
            continue
        first = paths[0]
        picked = [first]
        for v in first:
            avoiding = next((p for p in paths if v not in p), None)
            if avoiding:
                picked.append(avoiding)
        c = next(x for x in first if all(x in p for p in picked))
        assert all(c in p for p in paths)
        G = nx.Graph()
        for p in picked:
            nx.add_path(G,p)
        assert G.number_of_edges() <= R*(R+1)
        if c<3:
            assert all(p[0]==c for p in paths)
            singles += 1
        else:
            G.add_edges_from((-1,i) for i in range(3))
            disjoint = list(nx.node_disjoint_paths(G,c,-1))
            assert len(disjoint) >= 2
            f = [p[:next(j for j,v in enumerate(p) if 0<=v<3)+1] for p in disjoint[:2]]
            assert set(f[0]) & set(f[1]) == {c}
            assert sum(len(p)-1 for p in f) <= R*(R+1)
            fans += 1
        cases += 1
    print("Portal tests",cases,"one source",singles,"two arms",fans)


def transfer():
    tests = 0
    for _ in range(3000):
        fan = [0]+list(range(3,10))+[1]
        c = rng.choice(fan[1:-1])
        start = rng.randrange(3)
        possible = [v for v in range(3,15) if v!=c]
        arc = [start]+rng.sample(possible,rng.randrange(8))+[c]
        for e in range(len(arc)-1):
            left = [i for i,v in enumerate(arc) if v in fan and i<=e]
            q = next(i for i,v in enumerate(arc) if v in fan and i>e)
            if left:
                p = left[-1]
                i,j = fan.index(arc[p]),fan.index(arc[q])
                portion = arc[p:q+1]
                if j<i:
                    i,j = j,i
                    portion.reverse()
                walk = fan[:i]+portion+fan[j+1:]
            else:
                walk = arc[:q] + fan[fan.index(arc[q]):]
            assert len(set(walk)) == len(walk)
            assert walk[0] != walk[-1] and max(walk[0],walk[-1])<3
            assert all(x>=3 for x in walk[1:-1])
            assert any({a,b} == set(arc[e:e+2]) for a,b in zip(walk,walk[1:]))
            tests += 1
    print("Distinguished-edge transfers",tests)


def constants():
    cases = 0
    for R,k,A in product((2,10,100,999),(5,8,51,999),(1,17,307)):
        # eta=1/k, equality at the cost threshold.
        H = 2000*A*k
        B = 5*H**2
        m = 10**18*A**3 * R**2*k**4
        T = m//(k*10**5*A)
        j = 4*B*k+1
        assert B*4*R**2*10**9*k**2*A <= m
        assert (j+2*T+B*4*R**2+T+j*R)*1000*A*k <= m
        assert B*(1+k)<j
        cases += 1
    print("Rounded gate charges",cases)


if __name__ == "__main__":
    portal()
    transfer()
    constants()
