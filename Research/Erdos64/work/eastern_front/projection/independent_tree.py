"""Independent replay for TreeCover.md by DFS on the actual interior graph.

A six-edge simple path gains the two outer contact edges in the physical
graph. All vertices are numbered from zero. The owner has index -1.
"""
from itertools import combinations


def edges_at_six(n, owner, free):
    adj = {v: set() for v in range(-1, n)}
    for v in range(n):
        for u in ([v - 1] if v else []) + ([-1] if v in owner else []):
            adj[u].add(v)
            adj[v].add(u)
    pairs = set()
    for start in free:
        stack = [(start, {start})]
        while stack:
            v, seen = stack.pop()
            if len(seen) == 7:
                if v in free:
                    pairs.add(tuple(sorted([start, v])))
            else:
                stack.extend((u, seen | {u}) for u in adj[v] - seen)
    return pairs


def disjoint(starts, count):
    return any(all(y-x >= 3 for x, y in zip(c, c[1:]))
               for c in combinations(starts, count))


def replay(n):
    indices = set(range(n))
    count = 0
    triad_counts = []
    for deleted in [{1, 2}, {2, 3}]:
        for code in range(1, 1 << n, 2):
            owner = {i for i in indices if (code >> i) & 1}
            if owner & deleted or any(abs(i-j) in (2, 6)
                                      for i, j in combinations(owner, 2)):
                continue
            free = (indices - deleted - owner) | {0}
            rail = [(i, {i, i + 2}) for i in range(n-2)]
            aa = [i for i, ends in rail if ends <= free]
            legs = [i for i, ends in rail if not (ends & deleted) and (ends & owner)]
            if disjoint(aa, n//3-2) or disjoint(legs, 3):
                continue
            pairs = edges_at_six(n, owner, free)
            triangles = [c for c in combinations(sorted(free), 3)
                         if set(combinations(c, 2)) <= pairs]
            if not triangles:
                raise ValueError((n, owner, deleted, pairs))
            count += 1
            triad_counts.append(len(triangles))
    print(n, count, "triangle counts", sorted(triad_counts))
    return count


if __name__ == "__main__":
    if [replay(n) for n in (11, 14)] != [5, 9]:
        raise ValueError("unexpected number of cases")
