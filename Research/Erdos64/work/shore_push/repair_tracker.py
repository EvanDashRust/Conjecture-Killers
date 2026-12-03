"""Certify six private, mutually compatible power-minus-two routes on the existing tracker."""
from itertools import combinations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
old = json.loads((HERE.parent / "terminal_spectra" / "six_port_barrier.json").read_text())
edges = list(old["edges"])


def link(a, b, d):
    assert a != b and d > 0
    return dict(ends=[a,b], length=d, mate=False)


def order():
    return len({v for e in edges for v in e["ends"]}) + sum(e["length"] - 1 for e in edges)


def paths_of_length(a, b, target):
    graph = {}
    for e in edges:
        u, v = e["ends"]
        graph.setdefault(u, []).append((v, e["length"]))
        graph.setdefault(v, []).append((u, e["length"]))
    def seek(u, d, seen):
        if u == b:
            return int(d == target)
        return sum(seek(v, d + step, seen | {v}) for v, step in graph[u]
                   if v not in seen and d + step <= target)
    return seek(a, 0, {a})


# Six private stubs. The 4032-edge X0-X1 path supplies mutually disjoint prefixes at its ends.
pairs = [p for side in "XY" for p in combinations([side+str(i) for i in range(3)], 2)]
port_uses = {v: sorted(p for p in pairs if v in p) for p in pairs for v in p}
anchors = {}
for e in list(edges):
    a, b = e["ends"]
    if e["length"] < 2000:
        continue
    points = [(0, a), (e["length"], b)]
    for end, start, sign in [(a, 0, 1), (b, e["length"], -1)]:
        if end not in port_uses:
            continue
        for d, pair in enumerate(port_uses[end], 1):
            anchor = end + "-stub-" + str(d)
            anchors[pair, end] = anchor, d
            points.append((start + sign * d, anchor))
    if len(points) > 2:
        edges.remove(e)
        points.sort()
        edges.extend(link(u, v, hi - lo) for (lo,u),(hi,v) in zip(points, points[1:]))
assert order() == old["physical_order"]
assert len(anchors) == 12

if __name__ == "__main__":
    for pair in pairs:
        a, b = pair
        left, dl = anchors[pair,a]
        right, dr = anchors[pair,b]
        cost = 2 + dl + dr
        n = order()
        power = 1 << (n+cost).bit_length()
        new_length = power - cost
        assert power//2 < new_length and new_length + n - 1 < 2 * power
        assert paths_of_length(left, right, cost) == 0
        edges.append(link(left, right, new_length))
        assert dl + new_length + dr == power-2
        print(a,b,"prior",n,"offsets",dl,dr,"new ear",new_length,"target path",power-2)
    for port in port_uses:
        assert sum(port in e["ends"] and not e["mate"] for e in edges) == 2
    degrees = [sum(v in e["ends"] for e in edges) for v in {v for e in edges for v in e["ends"]}]
    assert max(degrees) == 3
    print("final physical order", order(), "compressed edge count", len(edges))
