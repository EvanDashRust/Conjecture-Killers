"""Physical controls and marked-edge traces of shared_joint_price.md."""
from collections import Counter
from itertools import combinations, permutations
from random import Random
import networkx as nx

counts = Counter()
rng = Random(8134)

# Two prescribed reversed pairings between four linearly ordered groups.
for source, opposite, third in permutations([0,1,2]):
    order = [source, (source+1)%3, (source+2)%3]
    first = [opposite,third] if order[1] == opposite else [third,opposite]
    grouped = []
    for v in range(3):
        if v == source:
            grouped.extend((source,x) for x in first)
        else:
            grouped.append((v,source))
    assert grouped[0][::-1] == grouped[2] and grouped[1][::-1] == grouped[3]
    tips = list(range(2,40,5))
    jumps = [(tips[0],tips[5]),(tips[1],tips[4]),(tips[2],tips[7]),(tips[3],tips[6])]
    G = nx.path_graph(40)
    H = G.copy()
    for i in range(0,8,2):
        for j in range(tips[i],tips[i+1]):
            H.remove_edge(j,j+1)
    for i,(x,y) in enumerate(jumps):
        nx.add_path(H,[x,40+i,y])
    line = nx.shortest_path(H,0,39)
    assert [tips.index(x)+1 for x in line if x in tips] == [1,6,7,4,5,2,3,8]
    retained = {frozenset(e) for e in zip(line,line[1:])}
    for i in range(3):
        edge = (tips[2*i+1]+1, tips[2*i+1]+2)
        assert frozenset(edge) in retained
        if line.index(edge[0]) > line.index(edge[1]):
            counts["reversed prescribed edges"] += 1
    counts["four-link orders"] += 1

for gap in range(3,18):
    i,j,k,l = 1, 1+gap, 9+gap, 9+2*gap
    line = list(range(i+1)) + list(range(k,j-1,-1)) + [l,l+1]
    assert len(line) == len(set(line)) and len(line) < l+2
    for w in range(j,k):
        assert line.index(w+1)+1 == line.index(w)
        counts["reversed prescribed edges"] += 1

# Monotone matching with no assumption of wide spacing on the second rail.
for _ in range(500):
    d = rng.randint(1,9)
    r = rng.randint(20,80)
    A = [10*d*i for i in range(r)]
    B = sorted(rng.sample(range(2*r),r),reverse=True)
    for _ in range(90):
        a = rng.randrange(A[-1]+1)
        b = rng.randrange(2*r)
        i = sum(x<=a for x in A)
        j = sum(y>=b for y in B)
        if abs(i-j) <= 5*d:
            continue
        assert any((x-a)*(y-b)>0 and abs(x-a)>2*d for x,y in zip(A,B))
        counts["rank inversions"] += 1
    for _ in range(10):
        t = sorted(rng.sample(range(4*r), 2*r), reverse=True)
        chosen = [min(t[2*j:2*j+2]) for j in range(r)]
        assert all(x>y for x,y in zip(chosen, chosen[1:]))
        counts["two-tip lists"] += 1
    for q in range(2,10):
        assert 1000*q*d*d - 100*q*d > (2*q+1)*30*d*d
        assert q*10*d*(2+1000*q*(q-1)*d*d) <= 10**5*q**3*d**3
        counts["rank and order budgets"] += 1

# Deleting a small actual list and taking the first underpriced leg.
for m in (50,75,90):
    for _ in range(2):
        G = nx.path_graph(m)
        for x in range(m):
            for y in rng.sample(range(m),4):
                if x != y:
                    G.add_edge(x,y)
        for _ in range(8):
            deleted = set(rng.sample(range(m//2,m),rng.randrange(7)))
            J = G.subgraph(set(G)-deleted)
            d = max(nx.diameter(J.subgraph(C)) for C in nx.connected_components(J))
            if 4*d >= m//2:
                continue
            c = rng.randint(2*d,m//2-2*d)
            route = nx.shortest_path(J,c,c+2*d)
            idx = next(i for i,(x,y) in enumerate(zip(route,route[1:])) if abs(x-y)>1)
            assert abs(route[idx]-c)<=d and route[idx+1] not in deleted
            counts["first saving legs"] += 1
assert counts["reversed prescribed edges"] and counts["first saving legs"]
for key,val in sorted(counts.items()):
    print(key,val)
print("OK")
