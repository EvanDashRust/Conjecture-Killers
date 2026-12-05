"""Check the irreducible terminal network with two available subdivisions."""

from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import gcd


def connected(graph, omitted):
    allowed = set(range(len(graph))) - set(omitted)
    reached = {min(allowed)}
    frontier = list(reached)
    while frontier:
        v = frontier.pop()
        for u in graph[v] & allowed - reached:
            reached.add(u)
            frontier.append(u)
    return reached == allowed


def lengths(graph, start, target):
    result = set()

    def visit(v, used):
        if v == target:
            result.add(len(used) - 1)
            return
        for u in graph[v] - used:
            visit(u, used | {u})

    visit(start, {start})
    return sorted(result)


def has_short_dyadic(graph):
    def extend(start, v, used):
        if len(used) in (4, 8) and start in graph[v]:
            return True
        return len(used) < 8 and any(
            extend(start, u, used | {u}) for u in graph[v] - used if u > start
        )

    return any(extend(s, s, {s}) for s in range(len(graph)))


def physical_graph(n, edges, costs):
    graph = [set() for _ in range(n + len(costs))]
    spare = n
    for e in edges:
        v, w = e
        for _ in range(costs.count(e)):
            graph[v].add(spare)
            graph[spare].add(v)
            v = spare
            spare += 1
        graph[v].add(w)
        graph[w].add(v)
    return graph


def check(n):
    options = list(combinations(range(n), 2))[1:]  # root edge (0,1) is virtual
    ordinary = set(range(2, n))
    stats = Counter()
    for mask in range(1 << len(options)):
        edges = [e for i, e in enumerate(options) if mask >> i & 1]
        torso = physical_graph(n, edges + [(0, 1)], ())
        if min(map(len, torso)) < 3 or not all(
            connected(torso, omitted) for omitted in combinations(range(n), 2)
        ):
            continue
        stats["labelled_torsos"] += 1
        for r in (1, 2):
            for costs in combinations_with_replacement(edges, r):
                covered = {v for e in costs if min(e) >= 2 for v in e}
                if covered != ordinary:
                    continue
                stats["weighted_cases"] += 1
                graph = physical_graph(n, edges, costs)
                menu = lengths(graph, 0, 1)
                period = gcd(*(j - menu[0] for j in menu))
                if period in (1, 2):
                    stats["path_gcd_1_or_2"] += 1
                elif has_short_dyadic(graph):
                    stats["physical_square_or_octagon"] += 1
                else:
                    raise AssertionError((edges, costs, menu))
    return dict(sorted(stats.items()))


if __name__ == "__main__":
    for order in (4, 5, 6):
        print(order, check(order))
