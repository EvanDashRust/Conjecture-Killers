"""Verify the six-star lock by enumerating physical simple cycles, without T-joins."""
from collections import Counter, defaultdict


TREES = [
    [(0,-3),(1,-1),(2,-2),(-1,-2),(3,-2),(-1,-4),(4,-3),(-3,-4),(5,-4)],
    [(0,-4),(1,-1),(2,-3),(-1,-2),(3,-2),(-1,-3),(4,-3),(-2,-4),(5,-4)],
    [(0,-2),(1,-1),(2,-1),(-1,-3),(3,-2),(-2,-3),(4,-4),(-3,-4),(5,-4)],
]
OLD_MASK = (46, 51, 29)


def main():
    adj = defaultdict(dict)
    for color, edges in enumerate(TREES):
        for x, y in edges:
            u = (x if x >= 0 else (color + 1) * 10 - x)
            v = (y if y >= 0 else (color + 1) * 10 - y)
            assert u != v and v not in adj[u]
            adj[u][v] = adj[v][u] = color
    assert len(adj) == 18 and all(len(ns) == 3 for ns in adj.values())
    old = tuple(next(k for k, bits in enumerate(OLD_MASK) if not bits >> x & 1)
                for x in range(6))
    routes = {}

    def walk(path, seen):
        v = path[-1]
        for w in adj[v]:
            if w == 0 and len(path) >= 3 and path[1] < v and all(i in seen for i in range(6)):
                colors = []
                for star in range(6):
                    j = path.index(star)
                    a, b = adj[star][path[j-1]], adj[star][path[(j+1) % len(path)]]
                    colors.append(3-a-b)
                assert tuple(colors) not in routes
                routes[tuple(colors)] = path
            elif w not in seen:
                walk(path+[w], seen | {w})

    walk([0], {0})
    assert old in routes
    print("graph order, size", len(adj), sum(map(len, adj.values()))//2)
    print("baseline omissions",old,"physical circuit",routes[old])
    print("star-spanning circles",len(routes))
    for root in range(3):
        hist = Counter(sum(a != b for a, b in zip(old[1:], state[1:]))
                       for state in routes if state[0] == root)
        assert hist and (root == old[0] or min(hist) >= 2)
        print("root omission",root,"histogram of changes at 5 child stars",dict(sorted(hist.items())))


if __name__ == "__main__":
    main()
