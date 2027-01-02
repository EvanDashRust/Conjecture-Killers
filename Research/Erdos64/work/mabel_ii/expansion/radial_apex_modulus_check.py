"""Access through one removed site, placement and common-gcd checks."""
from collections import Counter
from itertools import combinations
from math import gcd
import random

import networkx as nx


C = Counter()
rng = random.Random(881)


def wave():
    # A fan of long angular diameter and many cycles through the same apex.
    for length in range(18,60):
        F = nx.path_graph(length)
        for i in range(1,length-2):
            if rng.randrange(2):
                nx.add_path(F,[i,("a",i),i+1])
        X = F.copy()
        y = -1
        for x in F.nodes:
            if rng.randrange(3)==0:
                X.add_edge(x,y)
        cycles = nx.cycle_basis(X)
        idx = length//2
        front = {frozenset((idx,idx+1))}
        costs = {idx:0,idx+1:0}
        distance = nx.multi_source_dijkstra_path_length(F,[idx,idx+1])
        for _ in range(4):
            for cycle in cycles:
                edges = {frozenset((i,j)) for i,j in zip(cycle,cycle[1:]+cycle[:1])}
                hit = edges & front
                if not hit:
                    continue
                budget = min(costs[x] for e in hit for x in e if x!=y)+len(cycle)
                for x in set(cycle)-{y}:
                    costs[x] = min(costs.get(x,budget),budget)
                    assert distance[x] <= costs[x]
                front |= edges
                C["edge-overlap transfers off the apex"] += 1


def placement():
    for _ in range(230):
        B = rng.randint(2,13)
        vals = sorted(rng.sample(range(1,B+1),rng.randint(1,B)))
        g = gcd(*vals)
        k = g+rng.randrange(6)
        # Test with scaled down constants for speed.
        W = rng.randint(3,9)
        J = 4*B*B+3*W+k
        D = 4 << (J+3*W+k+100).bit_length()
        target = D
        paid = {0:[]}
        for t in range(J+2*W+1):
            if t in paid:
                for delta in vals:
                    if t+delta <= J+2*W:
                        paid[t+delta] = paid[t]+[delta]
        assert all(t%g or t in paid for t in range(B*B,J+2*W+1))
        for error in range(-2*W,W+1):
            need = J+error
            step = need%g
            assert step <= k
            assert need-step in paid
            assert len(paid[need-step]) <= need
            C["greedy payment margins"] += 1
        # Install one actual simple cycle from the resulting list.
        need = J+rng.randint(-2*W,W)
        step = need%g
        G = nx.Graph()
        origin = -1
        now = 0
        entrance = [origin]+[("access",j) for j in range(1,step+1)]+[now]
        nx.add_path(G,entrance)
        used = entrance[:]
        angular = target-need-2
        assert angular > len(paid[need-step])
        for gain in paid[need-step]:
            G.add_edge(now,now+1)
            route = [now]+[(now,j) for j in range(gain)]+[now+1]
            nx.add_path(G,route)
            used.extend(route[1:])
            now += 1
        nx.add_path(G,list(range(now,angular+1)))
        used += list(range(now+1,angular+1))
        G.add_edge(angular,origin)
        assert nx.is_simple_path(G,used) and len(used)==target
        assert G.has_edge(used[-1],used[0])
        C["genuine single-apex cycles"] += 1


def residues():
    # Cofinite order lemma checked separately for every small value set.
    for d in range(1,12):
        for vals in combinations(range(1,12),d):
            g = gcd(*vals)
            B = vals[-1]
            reach = [True]
            for i in range(1,B*B+2*B+1):
                reach.append(any(i>=a and reach[i-a] for a in vals))
            assert all(reach[i] for i in range(B*B,len(reach)) if i%g==0)
            C["finite positive generators"] += 1


if __name__ == "__main__":
    wave()
    placement()
    residues()
    for key in sorted(C):
        print(key,C[key])
    print("All checks passed")
