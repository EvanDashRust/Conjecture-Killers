"""Necessary terminal-spectrum conditions for the repeated one-hub 12-wall case."""
from functools import cache
from itertools import combinations
import json

from apex_modular_wall import maximal_cliques


MOD = 24
RECUR = {8, 16}
POWERS = {4, 8, 16}


def obstructed(left, right, two_hubs=False, weight=12):
    gain = left + right - weight
    shifts = {(k * gain + tail) % MOD for k in range(MOD)
              for tail in (0, 2 * left, 2 * right)}
    forbidden = frozenset((dyadic - shift) % MOD
                          for dyadic in RECUR for shift in shifts)
    return survivors(forbidden, two_hubs)


@cache
def survivors(forbidden, two_hubs):
    if 4 in forbidden:
        return ()
    pair_offsets = (6, 8) if two_hubs else (6,)
    vertices = {s for s in range(MOD)
                if (two_hubs or (s + 5) % MOD not in forbidden)
                and all((2*s+k) % MOD not in forbidden for k in pair_offsets)}
    adj = {s: set() for s in vertices}
    for a, b in combinations(vertices, 2):
        if all((a+b+k) % MOD not in forbidden for k in pair_offsets):
            adj[a].add(b)
            adj[b].add(a)
    result = []
    for clique in maximal_cliques(adj, [], set(vertices), set()):
        S = set(clique)
        if not any((s + 1) % MOD in S for s in S):
            continue
        if not all(any((s + offset) % MOD in (RECUR if offset == 4 else POWERS)
                       for s in S) for offset in (0, 1, 2, 4)):
            continue
        if not any((a + b + 1) % MOD in RECUR for a in S for b in S):
            continue
        result.append(tuple(sorted(S)))
    return tuple(sorted(result))


def main():
    for two_hubs in (False, True):
        phases = [(a,b) for a in range(MOD) for b in range(MOD)
                  if obstructed(a,b,two_hubs)]
        deltas = [d for d in range(MOD) if survivors(frozenset(
            (z-k*d) % MOD for k in range(3) for z in RECUR), two_hubs)]
        print(json.dumps({'hubs': 2 if two_hubs else 1,
                          'phase_pairs_tested': MOD**2,
                          'surviving_ordered_pairs': phases,
                          'surviving_extra_tail_shifts': deltas}))
    weighted = {}
    for weight in range(0, MOD, 3):
        phases = [(a,b) for a in range(MOD) for b in range(MOD)
                  if obstructed(a,b,False,weight)]
        assert not any(obstructed(a,b,True,weight)
                       for a in range(MOD) for b in range(MOD))
        weighted[weight] = phases
    print(json.dumps({'weighted_one_hub_survivors': weighted}))

    # An integer menu testing the exact offsets and all mixed rings, including
    # the stronger 0..n+2 bare-edge range. This is an abstract path menu.
    S = {4, 7, 8, 9, 14}
    A = {2} | {s+3 for s in S}
    assert not ({(x+y) % MOD for x in A for y in A} & RECUR)
    assert all(any(is_dyadic(s+r) for s in S) for r in (0,1,2,4))
    assert not any(is_dyadic(s+3) for s in S)
    sums = {0}
    for n in range(1, 13):
        sums = {a+b for a in sums for b in S}
        if n >= 2:
            assert all(any(is_dyadic(x+r) for x in sums) for r in range(n+3))
    # [4n+19,14n-19] is filled for every n: it holds at 12, and
    # translation by 4 and 14 produces overlapping intervals inductively.
    assert set(range(4*12+19,14*12-19+1)) <= sums
    # For all n>=12 and r<=n+2, 14n-19+r >= 2(4n+19+r).
    assert 5*12 >= 59
    print(json.dumps({'integer_menu': sorted(S), 'arm_lengths': sorted(A),
                      'all_ring_offsets_verified_from': 2}))


def is_dyadic(x):
    return x >= 4 and x & (x-1) == 0


if __name__ == '__main__':
    main()
