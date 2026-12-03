"""Check every nontrivial symbol cut, without filtering by deficiency."""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'parity'))
from apex_transfer_profiles import build


def bipartite(adj):
    color = {}
    for vertex in adj:
        if vertex in color:
            continue
        color[vertex] = 0
        todo = deque([vertex])
        while todo:
            u = todo.popleft()
            for v in adj[u]:
                if v in color:
                    if color[v] == color[u]:
                        return False
                else:
                    color[v] = 1 - color[u]
                    todo.append(v)
    return True


if __name__ == '__main__':
    t, boundary, edges, triangles = build((5, 1))
    counts = Counter()
    for size in range(1, t + 1):
        for choice in combinations(range(1, t + 1), size):
            subset = set(choice)
            cross = {e for e in edges if len(subset.intersection(e)) == 1}
            adj = {e: set() for e in cross}
            for triangle in triangles:
                pair = cross.intersection(triangle)
                if pair:
                    a, b = pair
                    adj[a].add(b)
                    adj[b].add(a)
            counts[bipartite(adj)] += 1
    print(f'labels={len(edges)}, triangles={len(triangles)}, examined={sum(counts.values())}, bipartite={counts[True]}')
    assert counts == {False: 63}
