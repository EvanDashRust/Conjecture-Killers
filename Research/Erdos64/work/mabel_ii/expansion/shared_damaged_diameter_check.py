"""Interface checks for shared_damaged_diameter.md."""
from collections import Counter
from itertools import product
from random import Random
from math import gcd
import networkx as nx

rng = Random(1243)
counts = Counter()


def actual_chain(kinds):
    # 0 retains the two poles, 1/2 one stationary pole, 3 a new pair.
    G = nx.Graph()
    poles = [(0,1)]
    panels = []
    G.add_nodes_from((0,1))
    for kind in kinds:
        p = list(poles[-1])
        for bit in range(2):
            if kind & (1<<bit):
                p[bit] = len(G)
                G.add_node(p[bit])
        choices = []
        for flip in range(1+(kind==3)):
            pieces = []
            for i,j in zip(poles[-1],p[::-1] if flip else p):
                if i == j:
                    pieces.append((i,))
                else:
                    seq = (i,len(G),j) if not flip else (i,len(G),len(G)+1,j)
                    nx.add_path(G,seq)
                    pieces.append(seq)
            choices.append(pieces)
        panels.append(choices)
        poles.append(tuple(p))
    caps = []
    for x,y in (poles[0],poles[-1]):
        caps.append((x,len(G),len(G)+1,y))
        nx.add_path(G,caps[-1])
    for route in product(*panels):
        H = nx.Graph()
        total = 0
        for seq in caps + [p for pair in route for p in pair]:
            nx.add_path(H,seq)
            total += len(seq)-1
        assert nx.is_connected(H)
        assert set(dict(H.degree()).values()) == {2}
        assert len(H) == total
        counts["physical closures"] += 1
        counts["repeated stationary sites"] += len(set(poles)) < len(poles)


for k in range(1,6):
    for kinds in product(range(4),repeat=k):
        if (0,0) in zip(kinds,kinds[1:]):
            continue
        actual_chain(kinds)

for bound in (3,8,31,60):
    for _ in range(200):
        # Neither the far cap prices nor the total baseline need be monotone.
        T = 1 << rng.randrange(9,14)
        u = rng.randrange(1,T//4+1)+bound
        l = u - 3*bound
        if l < 1:
            continue
        extra = rng.randint(1,bound)
        prefix = 0
        i = 0
        while extra < T-u:
            last = extra
            prefix += rng.randrange(i%2,bound+1)
            extra = prefix+rng.randint(1,bound)
            assert abs(extra-last) <= 2*bound
            counts["downward jumps"] += extra<last
            i += 1
        assert l <= T-extra <= u
        counts["target hits"] += 1

for g in range(1,100):
    sums = {r+g*k for k in range(16) for r in range(g+1)}
    assert min(sums)==0 and len(sums)==max(sums)+1
    counts["residue covers"] += 1

for l in range(3,400):
    assert 3*(l+1)/2 >= l+2+l/3
    counts["constant charges"] += 1
for l in (2001,10001,100001,10**6):
    assert 3*(l-1-l/20)/2 >= l+2+l/4
    counts["large-gcd charges"] += 1

for key,val in sorted(counts.items()):
    print(key,val)
print("OK")
