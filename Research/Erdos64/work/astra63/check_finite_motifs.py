"""Tiny deterministic controls for finite_motifs, junction_tree and the orbit clock.

No repository access, third-party package, or graph census is needed.
"""
from itertools import combinations, product
from math import gcd


def add_path(graph, x, y, length):
    while length > 1:
        z = len(graph)
        graph[z] = [x]
        graph[x].append(z)
        x = z
        length -= 1
    graph[x].append(y)
    graph[y].append(x)


def exact_pairs(graph):
    """Enumerate initial segments of simple paths from each start."""
    exact = []
    for start in graph:
        seen = {x: set() for x in graph}
        def walk(here, mask, length):
            seen[here].add(length)
            for v in graph[here]:
                if not ((mask >> v) & 1):
                    walk(v, mask | (1 << v), length + 1)
        walk(start, 1 << start, 0)
        exact.extend((start, end) for end in graph
                     if end > start and len(seen[end]) == 1)
    return exact


def fan(steps, spoke):
    hub = len(steps) + 1
    graph = {x: [] for x in range(hub + 1)}
    for i, length in enumerate(steps):
        add_path(graph, i, i + 1, length)
    for i in range(hub):
        add_path(graph, i, hub, spoke)
    return graph


def arms(*lengths):
    graph = {0: [], 1: []}
    for length in lengths:
        add_path(graph, 0, 1, length)
    return graph


n_fans = 0
for steps in product((1, 2), repeat=6):
    for spoke in (1, 2, 3):
        assert not exact_pairs(fan(steps, spoke))
        n_fans += 1
print("All-pairs-variable seven-center fans:", n_fans)

n_arms = 0
for a, b in combinations(range(2, 9), 2):
    assert not exact_pairs(arms(a, a, b, b))
    n_arms += 1
print("All-pairs-variable four-arm patches:", n_arms)
assert exact_pairs(arms(2, 2, 4))
assert exact_pairs(arms(3, 3, 3, 3)) == [(0, 1)]
print("Negative controls with three arms and all equal arms: accepted")

def legal(word):
    return ("WW" not in word and "WDW" not in word
            and not any(a == b == "D" for a, b in zip(word, word[2:])))

dwords = {}
for n in (4, 5):
    dwords[n] = ["".join(w) for w in product("DW", repeat=n)
                 if legal("".join(w))]
assert dwords == {4: ["WDDW"], 5: []}
print("Nonexceptional D,W words:", dwords)

# Free-product tree of a single template with two differently colored group
# junctions. Each junction has four incident copies. A legal continuation can
# use any new copy, with prices a and b between the two ends of a copy.
# The two directed states alternate and the four possible round costs generate
# the closed-walk semigroup. No quotient backtrack is lifted as a physical one.
n_clocks = 0
for a in range(1, 10):
    for b in range(a, 13):
        generators = (2 * a, a + b, 2 * b)
        h = gcd(*generators)
        assert (b - a) % h == 0 and (2 * a) % h == 0
        reach = [True]
        for t in range(1, 1025):
            reach.append(any(t >= d and reach[t - d] for d in generators))
        assert all(reach[t] == (t % h == 0) for t in range(625, 1025))
        for c in range(1, 40):
            if (512 - c) % a == 0:
                assert reach[1024 - 2 * c]
        n_clocks += 1
print("Finite period and self-sum controls:", n_clocks)
