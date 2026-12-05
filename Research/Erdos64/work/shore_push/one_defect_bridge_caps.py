"""Exact comparison signatures at a separating edge of the four-socket exterior."""
from itertools import combinations


def caps(pending, hubs, edges):
    if not pending:
        for join in (False, True) if len(hubs) == 2 else (False,):
            yield tuple(edges) + ((tuple(hubs),) if join else ())
        return
    a, *tail = pending
    for i, b in enumerate(tail):
        yield from caps(tail[:i]+tail[i+1:], hubs, edges+[(a, b)])
    for b in hubs:
        yield from caps(tail, hubs, edges+[(a, b)])


def node(p):
    return p if p >= 6 else p // 3


def cycle_signatures(edges):
    answer = set()
    for size in range(1, min(5, len(edges))+1):
        for used in combinations(edges, size):
            adjacency = {}
            sites = [[], []]
            for a, b in used:
                u, v = node(a), node(b)
                adjacency.setdefault(u, []).append(v)
                adjacency.setdefault(v, []).append(u)
                for p in (a, b):
                    if p < 6:
                        sites[p//3].append(p%3)
            if any(len(n) != 2 for n in adjacency.values()):
                continue
            reached = {next(iter(adjacency))}
            for _ in adjacency:
                reached |= {w for u in reached for w in adjacency[u]}
            if len(reached) == len(adjacency):
                answer.add((tuple(sorted(sites[0])), tuple(sorted(sites[1])), size))
    return frozenset(answer)


def available():
    for m in range(3):
        hubs = range(6, 6+m)
        for edges in caps(list(range(6)), hubs, []):
            degrees = [sum(h in e for e in edges) for h in hubs]
            if any(d < 2 for d in degrees) or degrees.count(2) > 1:
                continue
            yield m, edges, cycle_signatures(edges)


def run():
    physical = cycle_signatures(((0,6),(1,7),(2,5),(3,6),(4,7),(6,8),(8,7)))
    print('actual cycles', sorted(physical))
    for m in range(3):
        distinct = {}
        for j, edges, sig in available():
            if j == m:
                distinct.setdefault(sig, edges)
        surviving = [edges for sig, edges in distinct.items() if sig <= physical]
        gap = min(len(sig-physical) for sig in distinct)
        best = [(sorted(sig-physical),e) for sig,e in distinct.items() if len(sig-physical)==gap]
        print('new sites',m,'distinct',len(distinct),'exact replacements',len(surviving),
              'minimum new signatures',gap,'example',best[0])
        for edges in surviving:
            print('replacement', edges)


if __name__ == '__main__':
    run()
