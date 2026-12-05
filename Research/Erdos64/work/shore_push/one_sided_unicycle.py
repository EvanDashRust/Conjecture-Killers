"""Enumerate extreme geodesics and all rail placements for a cubic one-sided unicycle."""

from collections import Counter
from itertools import combinations


def path_lengths(graph, start, goal):
    if start == goal:
        return {0}
    lengths = set()
    stack = [(start, 1 << start, 0)]
    while stack:
        site, used, distance = stack.pop()
        for target in graph[site]:
            if target == goal:
                lengths.add(distance + 1)
            elif not used & (1 << target):
                stack.append((target, used | (1 << target), distance + 1))
    return lengths


def dyadic(length):
    return length >= 4 and length & (length - 1) == 0


def placements(graph, spine, span, excess_site=None):
    n = len(graph)
    amounts = [3-len(neighbors) for neighbors in graph]
    if excess_site is not None:
        amounts[excess_site] += 1
    if amounts[0] < 1 or amounts[spine-1] < 1:
        return
    distances = [[path_lengths(graph, i, j) for j in range(n)] for i in range(n)]
    if min(distances[0][spine-1]) != spine-1:
        return
    # An actual rail and a shortest extreme passage both realize this span.
    if min(distances[0][spine-1]) + 2 < span:
        return
    allowed = {}
    for i in range(n):
        for j in range(n):
            menu = distances[i][j]
            allowed[i,j] = {gap for gap in range(1, min(menu)+3)
                            if not any(dyadic(gap+2+length) for length in menu)}
    if span not in allowed[0,spine-1]:
        return
    amounts[0] -= 1
    amounts[spine-1] -= 1
    used = [(0,0), (span,spine-1)]

    def extend(position, holes):
        if position == span:
            if not any(amounts) and holes == 0:
                yield tuple(sorted(used))
            return
        if holes:
            yield from extend(position+1, holes-1)
        for vertex, remaining in enumerate(amounts):
            if remaining <= 0:
                continue
            if any(abs(position-other_pos) not in allowed[vertex,other]
                   for other_pos,other in used):
                continue
            amounts[vertex] -= 1
            used.append((position,vertex))
            yield from extend(position+1, holes)
            used.pop()
            amounts[vertex] += 1

    foot_count = n + int(excess_site is not None)
    yield from extend(1, span+1-foot_count)


def audit():
    counts = Counter()
    for n in range(3,29):
        for off in (1,2):
            spine = n-off
            if spine < 2:
                continue
            for join in range(off):
                # join=1 puts an edge between the two extra vertices.
                if join and off != 2:
                    continue
                candidates = [(i,j) for i in range(spine) for j in range(spine,n)]
                for contacts in combinations(candidates, off+1-join):
                    # A vertex outside a geodesic meets at most two consecutive sites.
                    neighbors = [[i for i,j in contacts if j == site]
                                 for site in range(spine,n)]
                    if any(len(sites) >= 3 or (sites and max(sites)-min(sites)>1)
                           for sites in neighbors):
                        continue
                    if not join and any(not sites for sites in neighbors):
                        continue
                    graph = [set() for _ in range(n)]
                    edges = [(i,i+1) for i in range(spine-1)] + list(contacts)
                    if join:
                        edges.append((spine,spine+1))
                    for i,j in edges:
                        graph[i].add(j)
                        graph[j].add(i)
                    if max(map(len,graph))>3:
                        continue
                    # Five consecutive interior spine sites with physical P feet
                    # already give C4 or C8 by the four-increment calculation.
                    if any(all(len(graph[index]) == 2 for index in range(first,first+5))
                           for first in range(1,spine-5)):
                        continue
                    counts['cubic_shapes'] += 1
                    excess_sites = [None]
                    if off == 1 and n <= 17:
                        excess_sites.extend(range(n))
                        counts['one_excess_shapes_with_site'] += n
                    for excess_site in excess_sites:
                        foot_count = n + int(excess_site is not None)
                        for span in range(foot_count-1,spine+2):
                            for feet in placements(graph,spine,span,excess_site):
                                counts['passing'] += 1
                                print('SURVIVOR',n,excess_site,edges,feet)
    print(dict(counts))


if __name__ == '__main__':
    audit()
