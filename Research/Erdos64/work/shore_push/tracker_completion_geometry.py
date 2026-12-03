"""Check the fingerprint needed for a high-girth all-crossing tracker fill.

Only the compressed crossing graph is used. The shortest-cycle weight
counts currently unfilled interior degree-two sites once each.
"""
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import combinations
import repair_tracker as repaired


def repaired_edges():
    edges = list(repaired.edges)
    order = repaired.order()
    for pair in repaired.pairs:
        (a, da), (b, db) = [repaired.anchors[pair, u] for u in pair]
        cost = 2 + da + db
        power = 1 << (order + cost).bit_length()
        edges.append(repaired.link(a, b, power - cost))
        order += power - cost - 1
    return edges


def check(edges):
    crossing = [e for e in edges if not e['mate']]
    ports = set(repaired.old['ports'])
    adj = defaultdict(list)
    for i, edge in enumerate(crossing):
        a, b = edge['ends']
        length = edge['length']
        adj[a].append((b, length, i))
        adj[b].append((a, length, i))
    deg2 = {u for u in adj if len(adj[u]) == 2 and u not in ports}
    assert all(len(adj[u]) == 2 for u in ports)
    assert all(len(adj[u]) in (2, 3) for u in adj)
    colors = {'X0': 0}
    todo = ['X0']
    while todo:
        a = todo.pop()
        for b, d, _ in adj[a]:
            color = (colors[a] + d) % 2
            if b in colors:
                assert colors[b] == color
            else:
                colors[b] = color
                todo.append(b)
    assert len(colors) == len(adj)
    missing = Counter(colors[u] for u in deg2)
    for edge in crossing:
        a, _ = edge['ends']
        n = edge['length'] - 1
        missing[colors[a]] += n // 2
        missing[1 - colors[a]] += (n + 1) // 2

    def shortest(a, b, omit=None):
        heap = [(0, a)]
        best = {a: 0}
        while heap:
            cost, u = heappop(heap)
            if cost != best[u]:
                continue
            if u == b:
                return cost
            for v, d, i in adj[u]:
                if i == omit:
                    continue
                step = d if omit is None else d - 1 + int(v in deg2)
                nxt = cost + step
                if nxt < best.get(v, float('inf')):
                    best[v] = nxt
                    heappush(heap, (nxt, v))
        return float('inf')

    girth = min(e['length'] - 1 + int(e['ends'][0] in deg2)
                + shortest(*e['ends'], omit=i) for i, e in enumerate(crossing))
    dist = min(shortest(a, b) for a, b in combinations(sorted(ports), 2))
    assert girth > 5 and dist >= 6
    assert (missing[0] - missing[1]) % 3 == 0
    return dict(sorted(missing.items())), girth, dist


if __name__ == '__main__':
    print('old tracker, deficits by color, minimum cycle cost, port distance:',
          check(repaired.old['edges']))
    print('repaired tracker, same statistics:', check(repaired_edges()))
