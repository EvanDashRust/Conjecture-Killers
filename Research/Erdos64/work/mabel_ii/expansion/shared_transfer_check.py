"""Theta restoration, ordinary disjointness and the physical projection count."""
from collections import Counter
from itertools import combinations,product
from random import Random

import networkx as nx

R = Random(50037)
STAT = Counter()


def theta():
    # I and J are the two individual y-to-contact prefixes before trimming.
    # P may visit parts of either of them in arbitrary order.
    for case in range(1250):
        i = R.randrange(1,12)
        j = i+R.randrange(1,12)
        I = [0]+list(range(1,i+1))
        J = [0]+list(range(i+1,j+1))
        middle = [v for v in range(1,j+6) if v not in (i,j) and R.randrange(2)]
        R.shuffle(middle)
        P = [i]+middle+[j]
        s = next(v for v in I if v in P)
        t = next(v for v in J if v in P)
        A = I[:I.index(s)+1]
        B = J[:J.index(t)+1]
        if P.index(s)>P.index(t):
            s,t,A,B = t,s,B,A
        assert s!=t
        left = P[:P.index(s)+1]
        right = P[P.index(t):]
        replacement = left+A[-2::-1]+B[1:-1]+right
        center = P[P.index(s):P.index(t)+1]+B[-2::-1]+A[1:-1]
        assert len(set(center))==len(center) and 0 in center
        assert len(set(replacement))==len(replacement) and 0 in replacement
        # Two actual arms each have one extra triangle edge and one
        # or two final edges to the same label.
        z = j+20
        starts = [[i,j+6,z],[i,j+6,j+7,z]]
        ends = [[j,j+8,z],[j,j+8,j+9,z]]
        g = nx.Graph()
        for p in [I,J,P,*starts,*ends]:
            nx.add_path(g,p)
        for row in [P,replacement]:
            totals = set()
            for a,b in product(starts,ends):
                c = row+b[1:]+a[-2:0:-1]
                assert len(set(c))==len(c) and z in c and (0 in c)==(row is replacement)
                assert all(g.has_edge(x,y) for x,y in zip(c,c[1:]+c[:1]))
                totals.add(len(c))
                STAT["physical theta cycles"] += 1
            assert len(totals)==3
        STAT["first hits"] += 1


def traces():
    for _ in range(180):
        h = R.randrange(2,7)
        edge_paths = []
        g = nx.Graph()
        n0 = h
        count = R.randrange(1,10)
        for _ in range(count):
            a,b = R.randrange(h),R.randrange(h)
            k = R.randrange(2,5)
            p = [a,*range(n0,n0+k),b]
            nx.add_path(g,p)
            edge_paths.append({frozenset(e) for e in zip(p,p[1:])})
            n0 += k
        assert len(g.edges)-len(g)+nx.number_connected_components(g)>=count-h
        for c in nx.simple_cycles(g):
            keep = {frozenset(e) for e in zip(c,c[1:]+c[:1])}
            assert all(not keep & t or keep >= t for t in edge_paths)
            STAT["all cycles follow full passages"] += 1
        STAT["physical subgraphs"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    theta()
    traces()
    for k,v in sorted(STAT.items()):
        print(k,v)
    print("Two direct first hits, optional central visit and independent arms passed")
