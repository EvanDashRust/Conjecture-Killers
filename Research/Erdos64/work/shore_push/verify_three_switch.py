"""Independent finite checks of the 18-site clean input and the physical starting shore."""
from collections import Counter
from itertools import permutations, product
import json
from pathlib import Path


def linear(a, b, c):
    return tuple((a if n&1 else 0) ^ (b if n&2 else 0) ^ (c if n&4 else 0)
                 for n in range(8))


def neighbor_sets(n, pairs):
    neighbors = [set() for _ in range(n)]
    for u,v in pairs:
        neighbors[u].add(v)
        neighbors[v].add(u)
    return neighbors


def connected(adj, omitted=None):
    seed = next(x for x in range(len(adj)) if x != omitted)
    found = {seed}
    todo = [seed]
    while todo:
        u = todo.pop()
        for v in adj[u]:
            if v != omitted and v not in found:
                found.add(v)
                todo.append(v)
    return len(found) == len(adj)-(omitted is not None)


def rank(rows):
    piv = {}
    for row in rows:
        while row and (j:=row.bit_length()-1) in piv:
            row ^= piv[j]
        if row:
            piv[row.bit_length()-1] = row
    return len(piv)


maps = [f for a,b,c in permutations(range(1,8),3) if len(set(f:=linear(a,b,c)))==8 and f[3]==3]
allowed = (1,2,4,5,6,7)
bases = [b for b in permutations(allowed,3) if len(set(linear(*b)))==8]
assert len(maps)==24 and len(bases)==96
blocks = ("012","012","012","012","021","102","012","120","210")
base_edges = [(3*i+s, 3*j+int(blocks[3*i+j][s])) for i,j,s in product(range(3),repeat=3)]
labels = [[(1,5,4)[i//3] ^ (3 if mask>>i&1 else 0) for i in range(9)] for mask in (153,202)]
types = {(labels[0][i],labels[1][j]) for i,j in base_edges}
patterns = {frozenset((f[x],g[y]) for x,y in types) for f,g in product(maps,repeat=2)}
assert all(any(set(zip(x,y))<=p for p in patterns) for x,y in product(bases,repeat=2))
print("matched all", len(bases)**2, "ordered basis pairs directly using", len(patterns),
      "distinct transformed clean type sets")

for orient in (0,1):
    nbs = [set() for _ in range(9)]
    for edge in base_edges:
        nbs[edge[orient]].add(edge[1-orient])
    assert rank(sum(1<<j for j in row) for row in nbs)==6
    lines = {}
    for row in nbs:
        p = tuple(sorted(labels[1-orient][j] for j in row))
        assert p[0]^p[1]^p[2]==0
        lines.setdefault(p,[]).append(row)
    assert len(lines)==3
    for rows in lines.values():
        degree = Counter(j for row in rows for j in row)
        # Allocate thirds of a row's capacity. Each column must get five thirds
        # and the three-third budget of each projected row may not be exceeded.
        load = Counter()
        for row in rows:
            has_leaf = any(degree[j]==1 for j in row)
            weights = {j: (3 if degree[j]==1 else 2 if degree[j]==2 and not has_leaf else 1)
                       for j in row}
            assert sum(weights.values()) == 5
            load.update(weights)
        assert all(w==3 for w in load.values())
print("all six clean line graphs admit the exact 5/3 fractional neighbor bound")

here=Path(__file__).resolve().parent
seed=json.loads((here/"mutual_girth10.json").read_text())
cert=json.loads((here/"mutual_girth10_check.json").read_text())
cols=seed["cols"]
m=len(cols)
edges={(x,m+y) for x,col in enumerate(cols) for y in col}
B=neighbor_sets(2*m, edges)
assert all(connected(B,v) for v in range(2*m))
assert rank(sum(1<<j for j in c) for c in cols)==m
used=set()
for route,(a,b) in zip(cert["cut_witness"], [(0,1),(m,m+1),(2,m+2),(2,m+2)], strict=True):
    assert route[0]==a and route[-1]==b and len(set(route))==len(route)
    for u,v in zip(route,route[1:]):
        e=tuple(sorted((u,v)))
        assert e in edges and e not in used
        used.add(e)
print("verified biconnected seed, invertibility and all four physically disjoint-edge demands")
