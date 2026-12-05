"""Exact checks of the fixed atoms in MarkedCycleDensityObstruction.md."""

from collections import Counter
from itertools import combinations


def cycles(adj):
    seen = set()

    def extend(path):
        for v in adj[path[-1]]:
            if v == path[0] and len(path) >= 3:
                forward = tuple(path)
                backward = (path[0], *reversed(path[1:]))
                seen.add(min(forward, backward))
            elif v > path[0] and v not in path:
                extend([*path, v])

    for initial in range(len(adj)):
        extend([initial])
    return seen


def three_connected(adj):
    for removed in combinations(range(len(adj)), 2):
        remaining = set(range(len(adj))).difference(removed)
        stack = [min(remaining)]
        reached = set(stack)
        while stack:
            for v in adj[stack.pop()]:
                if v in remaining and v not in reached:
                    reached.add(v)
                    stack.append(v)
        if reached != remaining:
            return False
    return True


def main():
    pairs = list(map(frozenset, combinations(range(5), 2)))
    petersen = [{j for j, y in enumerate(pairs) if not x & y} for x in pairs]
    cube = [{x ^ 1, x ^ 2, x ^ 4} for x in range(8)]
    for adj in [petersen, cube]:
        assert all(len(neighbors) == 3 and x not in neighbors for x, neighbors in enumerate(adj))
        assert three_connected(adj)

    pc = cycles(petersen)
    helper = lambda c: len(c) - (0 in c)
    print("Petersen cycles by length:", sorted(Counter(map(len, pc)).items()))
    print("rooted passages / unrooted child visits:",
          max(helper(c) for c in pc if 0 in c), max(helper(c) for c in pc if 0 not in c))
    assert max(helper(c) for c in pc if 0 in c) == 8
    assert max(helper(c) for c in pc if 0 not in c) == 9
    cc = cycles(cube)
    intact = min(c for c in cc if len(c) == 4 and 0 not in c and 1 not in c)
    print("cube leaf square disjoint from root 0 and mark 1:", intact)
    assert set(range(1, 7)) in [set(c) for c in cc if len(c) == 6]
    print("connector between opposite omitted poles 0,7 has six ordinary sites")


if __name__ == "__main__":
    main()
