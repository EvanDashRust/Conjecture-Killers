"""Direct route checks for ZeroChains.md. No external packages are required.

The block is a tree. A path through six edges of the tree gives length
eight after adjoining two distinct free contacts. A coincident contact
would already give a physical octagon. A dual mark is relaxed to an
owner-only mark, which can only remove available free pairs.
"""
from collections import deque
from itertools import combinations


def build(order, extra):
    adj = {}

    def edge(a, b):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)

    sites = []
    for i in range(1, order + 1):
        if i > 1:
            edge(f"z{i-1}", f"z{i}")
        edge(f"z{i}", f"s{i}")
        edge(f"s{i}", f"b{i}")
        sites.extend([f"s{i}", f"b{i}"])
    if extra:
        for i in (1, order):
            edge(f"z{i}", f"l{i}")
            edge(f"l{i}", f"m{i}")
            edge(f"m{i}", f"x{i}")
            sites.append(f"x{i}")

    def dist(v):
        d = {v: 0}
        queue = deque([v])
        while queue:
            q = queue.popleft()
            for j in adj[q] - d.keys():
                d[j] = d[q] + 1
                queue.append(j)
        return d

    return sites, {v: dist(v) for v in sites}


def check(order, pairs):
    sites, distance = build(order, order < 5)
    if any(distance[a][b] != 6 for a, b in pairs):
        raise ValueError("an alleged six-edge path has the wrong length")
    tested = 0
    for k in range(len(sites) + 1 if order == 7 else 3):
        for marks in combinations(sites, k):
            owner = set(marks)
            if order == 7 and any({a, b} <= owner for a, b in pairs):
                continue
            if not any({a, b}.isdisjoint(owner) for a, b in pairs):
                raise ValueError(order, owner)
            tested += 1
    print(order, "zeros,", len(pairs), "routes,", tested, "owner subsets checked")


if __name__ == "__main__":
    check(7, [("b1", "b3"), ("b3", "b5"), ("b5", "b7"),
              ("b7", "s4"), ("s4", "b1")])
    check(5, [("b1", "b3"), ("b2", "b4"), ("s1", "s5")])
    check(3, [("b1", "b3"), ("b2", "x1"), ("s1", "x3")])
    check(4, [("b1", "b3"), ("b2", "b4"), ("s3", "x1")])
