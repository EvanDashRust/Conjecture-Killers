"""Whole-path transfer of a single private +2 pulse, including socket permutations."""

from itertools import permutations

from twelve_rim_edges_independent import (
    STATES, physical_edge_masks, representatives, survives_physical_cuts, verify)


FULL = 511
HEALTHY = tuple(FULL ^ (1 << j) for j in (6, 7, 8))


def permutations_of_masks():
    transformations = []
    for p in permutations(range(4)):
        move = [STATES.index(tuple(sorted(tuple(sorted((p[a], p[b])))
                                          for a, b in state))) for state in STATES]
        transformations.append([sum(1 << move[i] for i in range(9) if z & (1 << i))
                                for z in range(512)])
    return transformations


def unary_programs():
    edge_masks = physical_edge_masks()
    programs = set()
    for word, _ in representatives():
        if not survives_physical_cuts(word):
            continue
        tables = verify(word, edge_masks, transition_tables=True)
        for side in (0, 1):
            for other in HEALTHY:
                gates = [sum(1 << (9 * i+j if side == 0 else 9*j+i)
                             for j in range(9) if other & (1 << j)) for i in range(9)]
                programs.add(tuple(tuple(sum(1 << i for i, gate in enumerate(gates) if t & gate)
                                         for t in table) for table in tables))
    return programs


def antichain(candidates):
    output = []
    for r, g in sorted(candidates, key=lambda state: sum(v.bit_count() for v in state)):
        if not any((s & ~r) == 0 and (h & ~g) == 0 for s, h in output):
            output.append((r, g))
    return output


def good(g):
    return (g & 63) == 63 and g.bit_count() >= 8


def main():
    programs = unary_programs()
    moves = permutations_of_masks()
    print('distinct unary programs', len(programs))
    candidates = {(r, 0) for r in HEALTHY}
    seen = set()
    for length in range(1, 10):
        out = set()
        for possible, carried in candidates:
            for normal, pulse in programs:
                r = sum(1 << i for i, gates in enumerate(normal) if gates & possible)
                g = sum(1 << i for i, (gates, plus) in enumerate(zip(normal, pulse))
                        if gates & carried or plus & possible)
                assert good(r)
                out.add((r, g))
        labelled = {(move[r],move[g]) for r,g in out for move in moves}
        weakest = antichain(labelled)
        print('path cells', length, 'weakest labelled profiles', len(weakest),
              'min singles', min((g&63).bit_count() for _,g in weakest),
              'min doubles', min((g>>6).bit_count() for _,g in weakest),
              'all profiles carry a full bank', all(good(g) for _,g in weakest))
        if all(good(g) for _,g in weakest):
            return
        candidates = frozenset(weakest)
        if candidates in seen:
            print('stable weak profiles', sorted(candidates)[:12])
            return
        seen.add(candidates)


if __name__ == '__main__':
    main()
