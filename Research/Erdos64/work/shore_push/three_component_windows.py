"""Enumerate the local contact bits, and check physical realizations at the boundary."""
from itertools import product
import json


def reason(bits):
    if any(x == y == 1 for x,y in zip(bits, bits[1:])):
        return "width_three_octagon"
    if any(x == y == 0 for x,y in zip(bits, bits[3:])):
        return "shared_foot_octagon"
    sums = [x+y for x,y in zip(bits, bits[3:])]
    if any(x == y == 1 for x,y in zip(sums, sums[1:])):
        return "width_six_octagon"
    return None


def build(bits):
    n = len(bits)+3
    adj = [set() for _ in range(n+3)]
    def edge(i,j):
        adj[i].add(j)
        adj[j].add(i)
    for i in range(1,n):
        edge(i-1,i)
    neighbors = list(range(n,n+3))
    for i,bit in enumerate(bits):
        old = neighbors[i]
        if bit:
            new = len(adj)
            adj.append(set())
            edge(old,new)
        else:
            new = old
        neighbors.append(new)
    for i,v in enumerate(neighbors):
        edge(i,v)
    return adj,n


def audit(bits):
    adj,n = build(bits)
    lengths = set()
    cycles = set()
    def path(v, visited, d):
        if v == n-1:
            lengths.add(d)
            return
        for w in adj[v]-visited:
            path(w, visited|{w}, d+1)
    def cycle(s,v,visited,d):
        if s in adj[v] and d>=2:
            cycles.add(d+1)
        for w in adj[v]-visited:
            if w>s:
                cycle(s,w,visited|{w},d+1)
    path(0,{0},0)
    for v in range(len(adj)):
        cycle(v,v,{v},0)
    return {"bits":"".join(map(str,bits)), "vertices":len(adj),
            "path_lengths":sorted(lengths),"cycle_lengths":sorted(cycles),
            "longest_reference":max(lengths)==n-1}


counts = []
for k in range(1,6):
    survivors = [b for b in product(range(2), repeat=k) if reason(b) is None]
    counts.append(len(survivors))
assert counts == [2,3,5,5,0]
boundary = [audit(b) for b in product(range(2), repeat=4) if not reason(b)]
for b in product(range(2), repeat=5):
    assert 8 in audit(b)["cycle_lengths"]
print(json.dumps({"surviving_bit_counts":counts,"seven_site_models":boundary,
                  "eight_site_chain_models_with_checked_C8":32},indent=2))
