"""Finite controls for shared_depth_endpoint.md and shared_pair_endpoint.md."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import networkx as nx
from random import Random

rng = Random(102040)
count = Counter()


def depth_test(G):
    V = frozenset(G)

    @lru_cache(None)
    def depth(U):
        if not U:
            return 0
        parts = list(map(frozenset, nx.connected_components(G.subgraph(U))))
        if len(parts) > 1:
            return max(map(depth, parts))
        return 1 + min(depth(U - {x}) for x in U)

    sets = [frozenset(S) for t in range(len(G)+1) for S in combinations(V, t)]
    values = {S: depth(S) for S in sets}
    for j in range(1, max(values.values(), default=0)):
        R = next(R for R in sets if values[V-R] <= j)
        assert all(values[V-S] > j for S in sets if len(S) < len(R))
        count["minimum deletions"] += 1
        for I in sets:
            if len(R & I) <= j:
                assert values[I] <= values[I-R] + len(I & R) <= 2*j
                count["terminal deductions"] += 1
    count["atlas graphs"] += 1


for G in nx.graph_atlas_g():
    depth_test(G)


def robust_case(k):
    # Common hubs and private cliques. The terminals and the budget
    # charges are computed in the original witness sets throughout.
    h = 24
    R = set(range(3))
    private, witnesses, terminals, raw = [], [], [], []
    offset = len(R)
    for _ in range(k):
        new = set(range(offset, offset + h + 3))
        offset += h + 3
        common = set(rng.sample(sorted(R), rng.randrange(1, 4)))
        F = new | common
        T = set(rng.sample(sorted(F), h))
        private.append(new)
        witnesses.append(F)
        terminals.append(T)
        raw.append(Fraction(rng.randint(1, 4), 5))
    loads = Counter()
    for W, f in zip(witnesses, raw):
        for pair in combinations(sorted(W), 2):
            loads[pair] += f
    weights = [f/max(loads.values()) for f in raw]
    A = set().union(*private)
    B = set(R)
    while True:
        ids = [j for j, T in enumerate(terminals) if 10*len(T & A) >= 9*h]
        if not ids:
            break
        t = sum(weights[j] for j in ids)
        S = set(rng.sample(sorted(A), rng.randint(0, min(len(A), k*2))))
        D = B | S
        retired = {j for j in ids if len(witnesses[j] & D)*10 > h}
        sum_cost = sum(weights[j] * (len(witnesses[j] & D)
                                     * (len(witnesses[j] & D) - 1) // 2)
                       for j in retired)
        assert sum_cost <= len(D)*(len(D)-1)//2
        count["retired witnesses"] += len(retired)
        count["pair charge checks"] += 1
        if len(A) <= 30:
            break
        first, second = set(), set()
        for part in private:
            if part & A:
                (first if len(first) <= len(second) else second).update((part & A)-D)
        group = [first, second]
        total = sum(weights[j]*len(terminals[j] & A) for j in ids)
        for j in ids:
            if j in retired:
                continue
            W = witnesses[j] - D
            good = [V for V in group if 10*len(terminals[j] & V) >= 9*h]
            # This family consists of cliques. Nonempty surviving
            # terminals off the current cut force that entire clique
            # into one child, despite using original witness sets.
            assert len(good) == 1 and W <= good[0]
            count["restored majorities"] += 1
        for V in group:
            value = sum(weights[j]*len(terminals[j] & V) for j in ids)
            if value*4 <= 3*total:
                t1 = sum(weights[j] for j in ids if j not in retired
                         and len(terminals[j] & V)*10 >= 9*h)
                assert 6*t1 <= 5*t
                count["mass contractions"] += 1
        A = first
        B.update(S)


for k in range(2, 25):
    for _ in range(4):
        robust_case(k)

# Exact cancellation in the critical recurrence, and independently
# for the two exponents of the weighted squared cost.
for beta in [Fraction(i, 500) for i in range(150, 250)]:
    p = 1/beta
    assert p*(1-beta) == p-1 and 2*beta*p == 2
    P = p+Fraction(1, 1000)
    eps = (1-2*beta)/2
    assert eps > 0 and eps < 1-2*beta < 1-2/P
    assert 2*p/P-2 < 0
    count['critical exponent checks'] += 1

for key in sorted(count):
    print(key, count[key])
