"""Check all eligible individual switches on small simple labeled graphs."""
from collections import Counter, deque
from itertools import combinations
import json


def reachable(adj, start, allowed):
    reached = {start}
    queue = deque([start])
    while queue:
        for w in adj[queue.popleft()] & allowed - reached:
            reached.add(w)
            queue.append(w)
    return reached


def geodesics(adj, s, t, allowed):
    dist = {s: 0}
    queue = deque([s])
    while queue:
        v = queue.popleft()
        for w in adj[v] & allowed:
            if w not in dist:
                dist[w] = dist[v] + 1
                queue.append(w)
    if t in dist:
        def previous(v):
            if v == s:
                yield (s,)
            else:
                for w in adj[v]:
                    if dist.get(w) == dist[v]-1:
                        for p in previous(w):
                            yield p + (v,)
        yield from previous(t)


def pieces(adj, path):
    exterior = set(range(len(adj))) - set(path)
    result = []
    while exterior:
        c = reachable(adj, min(exterior), exterior)
        exterior -= c
        feet = tuple(i for i, v in enumerate(path) if adj[v] & c)
        result.append((c, feet, (min(feet), max(feet))))
    return result


def histogram(family):
    return sorted((j-i for _, _, (i,j) in family), reverse=True)


def check(adj, stats):
    vertices = set(range(len(adj)))
    if any(len(row) < 2 for row in adj):
        return
    for v in vertices:
        rest = vertices - {v}
        if reachable(adj, min(rest), rest) != rest:
            return
    stats["two_connected"] += 1
    for path in geodesics(adj, 0, len(adj)-1, vertices):
        original = pieces(adj, path)
        for c, ft, (i,j) in original:
            if (i,j) == (0, len(path)-1):
                stats["full_span_components"] += 1
                continue
            if any(lo <= i and j <= hi and (lo,hi) != (i,j)
                   for _,_,(lo,hi) in original):
                continue
            for replacement in geodesics(adj, path[i], path[j], c | {path[i],path[j]}):
                if len(replacement) != j-i+1 or len(replacement) < 3:
                    continue
                updated = pieces(adj, path[:i] + replacement + path[j+1:])
                assert histogram(updated) > histogram(original)
                old_open = set(path[i+1:j])
                combined, _, (new_lo,new_hi) = next(
                    item for item in updated if old_open <= item[0])
                assert new_lo <= i and j <= new_hi and new_hi-new_lo > j-i
                for other, feet, span in original:
                    if other == c:
                        continue
                    if any(i < f < j for f in feet):
                        assert other <= combined and span[1]-span[0] < new_hi-new_lo
                    else:
                        assert (other, feet, span) in updated
                stats["switches"] += 1
                stats["old_component_had_extra_feet"] += int(len(ft) > 2)


def multibridge_control():
    # First spine has nine sites; move its terminal to the last label below.
    adj = [set() for _ in range(9)]
    def edge(x, y):
        adj[x].add(y)
        adj[y].add(x)
    def ear(a, b, length):
        inside = list(range(len(adj), len(adj) + length-1))
        adj.extend(set() for _ in inside)
        for x,y in zip([a]+inside, inside+[b]):
            edge(x,y)
        return inside
    for i in range(8):
        edge(i,i+1)
    middle = ear(2,5,3)
    edge(middle[0],3)
    left = ear(0,3,3)
    right = ear(4,8,4)
    untouched = ear(0,1,2)
    duplicate = ear(2,5,4)
    old = tuple(range(9))
    new = old[:3] + tuple(middle) + old[5:]
    assert old in geodesics(adj,0,8,set(range(len(adj))))
    before, after = pieces(adj,old), pieces(adj,new)
    assert histogram(before) == [4,3,3,3,1]
    assert histogram(after) == [8,3,1]
    assert (set(untouched),(0,1),(0,1)) in after
    assert (set(duplicate),(2,5),(2,5)) in after
    biggest = next(c for c,_,span in after if span == (0,8))
    assert set(left+right+[3,4]) == biggest
    return dict(multibridge_before=histogram(before), multibridge_after=histogram(after))


if __name__ == "__main__":
    for n in range(3, 7):
        edges = list(combinations(range(n), 2))
        stats = Counter()
        for mask in range(1 << len(edges)):
            adj = [set() for _ in range(n)]
            for bit,(v,w) in enumerate(edges):
                if mask & (1 << bit):
                    adj[v].add(w)
                    adj[w].add(v)
            check(adj, stats)
        print(json.dumps(dict(order=n, **stats)), flush=True)
    print(json.dumps(multibridge_control()))
