"""Finite path enumerations independent of the block-chain argument."""
from itertools import combinations, combinations_with_replacement
from random import Random
from math import gcd

from check_mixed_movable import prices, base, sample


def theta(lengths):
    graph = [set(), set()]
    for h in lengths:
        sites = [0] + list(range(len(graph), len(graph) + h - 1)) + [1]
        graph.extend(set() for _ in range(h - 1))
        for x, y in zip(sites, sites[1:]):
            graph[x].add(y)
            graph[y].add(x)
    return graph


def test(graph):
    n = len(graph)
    vs = set(range(n))
    degree_two = {x for x in vs if len(graph[x]) == 2}
    avoid = [set() for _ in vs]
    good = [set() for _ in vs]
    for x, y in combinations(vs, 2):
        prices_xy = prices(graph, x, y)
        if {2, 6} & prices_xy:
            avoid[x].add(y)
            avoid[y].add(x)
        d = min(prices_xy)
        if gcd(*(z-d for z in prices_xy)) in (1, 2):
            good[x].add(y)
            good[y].add(x)
    for s in vs:
        # In a counterexample every other bivalent good site must be Z.
        # These forced Z sites suffice if any other target can be chosen.
        possible_targets = vs - good[s] - {s}
        forced_z = degree_two & good[s]
        if vs == degree_two:
            # All sampled cycles use their original cyclic labeling.
            if n % 2:
                h = n // 2
                assert forced_z == {(s-h) % n, (s+h) % n}
            else:
                assert any(avoid[z] & forced_z for z in forced_z)
        else:
            assert not possible_targets or any(avoid[z] & forced_z
                                               for z in forced_z), (graph, s)
    return n


if __name__ == '__main__':
    cycles = [base(n) for n in range(3, 31) if n not in (4, 8)]
    print("cycles and sources", len(cycles), sum(map(test, cycles)))
    theta_list = [theta(lengths)
                  for lengths in combinations_with_replacement(range(1, 15), 3)
                  if lengths.count(1) <= 1
                  and all(x+y not in (4, 8) for x, y in combinations(lengths, 2))]
    print("thetas and sources", len(theta_list), sum(map(test, theta_list)))
    rng = Random(2026123004)
    others = [sample(rng, 15) for _ in range(600)]
    print("random ear-extension fixtures and sources", len(others),
          sum(map(test, others)))
