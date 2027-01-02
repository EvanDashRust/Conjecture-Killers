"""Verify the crossing-ear certificate independently of its search code."""
import json
from collections import Counter
from pathlib import Path
import networkx as nx
import z3 as z


rows = json.loads(Path(__file__).with_name("shared_eighteen_candidate.json").read_text())
n = 18
m = z.Real("circumference")
h = (5*m + 216) / 18
point = [z.Real("entry_"+str(j)) for j in range(2*n)]
price = [z.Real("length_"+str(j)) for j in range(n)]
s = z.SolverFor("QF_LRA")
s.add(m >= 50)
first = point[n]-point[0]
s.add(first >= h, 2*first <= m)
for j in range(n):
    x, y = point[j], point[j+n]
    s.add(j*m <= 18*x, 18*x <= j*m+18, price[j] >= 0, 0 <= y, y < m)
    clockwise = z.If(y > x, y-x, m+y-x)
    s.add(first <= clockwise, first <= m-clockwise)
    s.add(clockwise-price[j] >= h, m-clockwise-price[j] >= h)
    s.add(*[y != point[i] for i in range(n)])
assert s.check() == z.sat

count = Counter()
for seq, parity in rows:
    assert type(parity) == int and parity in (0, 1)
    assert len(seq) in (4, 6) and len(seq) == len(set(seq))
    assert all(type(v) == int and 0 <= v < 2*n for v in seq)
    starts = [v for v in seq if v < n]
    assert starts == sorted(starts) and {v+n for v in starts} == set(seq)-set(starts)
    cycle = nx.Graph()
    length = 0
    for u in starts:
        cycle.add_edge(u, u+n)
        length += price[u]
    for j in range(parity, len(seq), 2):
        k = (j+1) % len(seq)
        u, v = seq[j], seq[k]
        cycle.add_edge(u, v)
        length += point[v] - point[u]
        if k == 0:
            length += m
    assert nx.is_connected(cycle)
    assert all(cycle.degree(v) == 2 for v in seq)
    assert cycle.number_of_edges() == len(seq)
    in_order = z.And(*[point[a] < point[b] for a,b in zip(seq,seq[1:])])
    # Direct length inequalities rather than a sum of omitted arcs.
    s.add(z.Implies(in_order, z.Or(length <= m-h,
                                   z.And(length >= m-1, length <= m))))
    count[len(starts)] += 1

print("starts", n)
print("verified two-ear cycles", count[2])
print("verified three-ear cycles", count[3])
answer = s.check()
print('rational linear relaxation', answer)
assert answer == z.unsat
