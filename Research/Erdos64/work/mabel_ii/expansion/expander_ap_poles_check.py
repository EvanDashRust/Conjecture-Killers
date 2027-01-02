"""Finite comparisons for expander_ap_poles.md and expander_ap_paired.md.

Run python -B expander_ap_poles_check.py. We test implications of the
stated degree comparisons, not a new numerical minimum.
"""
from itertools import combinations, product
from random import Random

import networkx as nx


def power(p):
    return p > 0 and p & (p-1) == 0


def records():
    U = 64
    prices = [(a, b) for a, b in product(range(1, 22), repeat=2)
              if power(a+b)]
    same = opposite = resolved = 0
    for (a,b), (c,d) in product(prices, repeat=2):
        for j in range(1,U+1):
            x,y = {a, U-b}, {j+c, j+U-d}
            if len(x & y)==2:
                assert len({b,U-a} & y)<2 or len(x & {j+d,j+U-c})<2
                resolved += 1
            if x & y:
                assert power(b+j+c)
                if j+c == U-b:
                    opposite += 1
                else:
                    same += 1
    return same, opposite, resolved


def sumsets():
    rng = Random(8113)
    used = tested = 0
    for _ in range(500):
        sets = [{0}] * 10
        budgets = [0] * 10
        while len(sets)>1:
            A, B = sets.pop(), sets.pop()
            a, b = budgets.pop(), budgets.pop()
            A = {i+j for i,j in product(A,B)}
            assert a+b <= len(A)-1
            M = max(A)+25
            A = {i+M for i in A}
            C = set(rng.randint(3,2*M) for _ in range(7))
            if not any(power(x+y) for x,y in product(A,C)):
                credit = any(power(x+y) for x,y in product(C,repeat=2))
                assert a+b+credit <= len(A|C)-1
                used += credit
                sets.insert(0,A|C)
                budgets.insert(0,a+b+credit)
            else:
                sets.insert(0,A)
                budgets.insert(0,a+b)
            tested += 1
    return tested, used


def folds():
    """When a test edge omission forces a dyadic, unroll it at fixed poles."""
    count = duplicate = dyadic = 0
    for G in nx.graph_atlas_g():
        if not 5<=len(G)<=7 or not nx.is_connected(G):
            continue
        if any(len(set(G[i]) & set(G[j]))>=2 for i,j in combinations(G,2)):
            continue
        for x in G:
            for v in G:
                if x==v or len(G[v])!=2 or G.has_edge(x,v):
                    continue
                for z in G:
                    if z in (x,v) or G.has_edge(x,z) or G.has_edge(v,z):
                        continue
                    if len(G[z])<2:
                        continue
                    W = set(G)-{x,v,z}
                    def possible(a,b):
                        return [p for p in nx.all_simple_paths(
                            G.subgraph(W|{a,b}),a,b) if power(len(p)-1)]
                    if possible(x,v) or possible(x,z):
                        continue
                    trials = possible(v,z)
                    for gone in G[v]:
                        H = G.subgraph(W).copy()
                        H.add_node(-1)
                        repeated = False
                        for root in (x,v,z):
                            for u in G[root]:
                                if root==v and u==gone:
                                    continue
                                repeated |= H.has_edge(-1,u)
                                H.add_edge(-1,u)
                        C4 = any(len(set(H[i]) & set(H[-1]))>=2 for i in W)
                        if repeated or C4:
                            assert any(p[1]!=gone for p in trials)
                            duplicate += repeated
                            dyadic += C4
                        count += 1
    return count, duplicate, dyadic


if __name__ == '__main__':
    print('paired images, opposite signs, conflicts oriented', *records())
    print('nested excess tests and paid choices', *sumsets())
    print('edge omissions, duplicates, folded squares', *folds())
