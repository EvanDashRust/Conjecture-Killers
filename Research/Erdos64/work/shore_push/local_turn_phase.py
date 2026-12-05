"""Which adjacent physical turn menus force a common-scale cycle?"""
from itertools import combinations_with_replacement
from itertools import combinations

from check_primitive_torso import BASE, find_cycle, sites, unpack
from serial_turn_check import routes


def minimal_hits(constraints):
    solutions = {frozenset()}
    for clause in constraints:
        expanded = set()
        for chosen in solutions:
            if chosen & clause:
                expanded.add(chosen)
            else:
                expanded.update(chosen | {v} for v in clause)
        solutions = {s for s in expanded if not any(t < s for t in expanded)}
    return sorted(solutions, key=lambda s: (len(s), sorted(s)))


def phases():
    requirements = [{-2}, {-1}, {0}]
    for a, b in [(1, 2), (3, 6), (5, 14)]:
        for joins_removed in range(3):
            requirements.append(set(range(a-joins_removed, b+1-joins_removed)))
    return minimal_hits(requirements)


def actual_ends():
    by_cost = {0: {(1,)}, 2: set(), 4: set(), 6: set()}
    for n in (6, 8, 10):
        for token in (BASE / f"cub{n:02}.g6").read_bytes().splitlines():
            graph = unpack(token)
            for u, v in combinations(range(n), 2):
                if not (graph[u] >> v & 1):
                    continue
                banned = (1 << u) | (1 << v)
                left, right = [tuple(sites(graph[t] & ~banned)) for t in (u, v)]
                if len(set(left + right)) < 3 or find_cycle(graph, banned):
                    continue
                cross = [{h for _, h in routes(graph, a, b, banned)}
                         for a in left for b in right]
                if not all(cross):
                    continue
                d, f = list(map(min, cross)), list(map(max, cross))
                m, q = sorted((d[0]+d[3], d[1]+d[2]))
                charge = max(f[0]+f[3], f[1]+f[2])-2*m-2
                if charge not in (2, 4, 6) or q > charge+2:
                    continue
                for side in (left, right):
                    turns = tuple(sorted({h for _, h in routes(graph, *side, banned)}))
                    by_cost[charge].add(turns)
    return by_cost


def run():
    ends = {'root': {0}, 'rung': {1}, 'Z': {2, 3}, 'U': {3, 4},
            'Uwide': {2, 3, 4}, 'E4': {3, 5}}
    options = phases()
    print('minimal single-arm menus', len(options))
    sums = [(a, b, {u+v for u in a for v in b})
            for a, b in combinations_with_replacement(options, 2)]
    for x, y in combinations_with_replacement(ends, 2):
        turns = {u+v for u in ends[x] for v in ends[y]}
        fail = next(((sorted(a), sorted(b)) for a, b, s in sums if not turns & s), None)
        print(x, y, 'forced' if fail is None else fail)
    print('complete small-cell test')
    menus = actual_ends()
    print({charge: sorted(turns) for charge, turns in menus.items()})
    banks = sorted({(0,)} | set.union(*menus.values()))
    generators = [(0,), (1,), (2, 3), (3, 4), (2, 4)]
    assert all(any(set(g) <= set(x) for g in generators) for x in banks)
    lean_clauses = [{-2}, {-1}, {0}, {1, 2}, {3, 4, 5, 6}]
    concise = minimal_hits(lean_clauses)
    assert len(concise) == 8
    assert all({u+v for u in a for v in b} & {c+d for c in x for d in y}
               for a, b in combinations_with_replacement(concise, 2)
               for x, y in combinations_with_replacement(generators, 2))
    for x, y in combinations_with_replacement(banks, 2):
        turns = {u+v for u in x for v in y}
        failed = next(((sorted(a), sorted(b)) for a, b, s in sums if not turns & s), None)
        if failed:
            print('unresolved', x, y, failed)
        assert not failed
    print('endpoint menu pairs checked', len(banks)*(len(banks)+1)//2)


if __name__ == '__main__':
    run()
