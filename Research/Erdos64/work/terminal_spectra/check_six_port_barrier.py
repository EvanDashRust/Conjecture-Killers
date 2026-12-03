"""Independent exact verification of the compressed six-terminal graph."""

from collections import Counter, defaultdict
from pathlib import Path
import json


def main():
    data = json.loads(Path(__file__).with_name("six_port_barrier.json").read_text())
    edges = data["edges"]
    vertices = sorted({v for e in edges for v in e["ends"]})
    adj = {v: [] for v in vertices}
    weights = defaultdict(int)
    for i, e in enumerate(edges):
        u, v = e["ends"]
        assert u != v and e["length"] > 0
        assert not any(x == v for x, _ in adj[u])
        adj[u].append((v, i))
        adj[v].append((u, i))
        weights[e["length"]] |= 1 << i
    assert all(len(star) <= 3 for star in adj.values())
    assert len(vertices) + sum(e["length"] - 1 for e in edges) == data["physical_order"]
    ports = data["ports"]
    mates = [e["ends"] for e in edges if e["mate"]]
    assert mates == [["X1", "X2"], ["Y1", "Y2"]]
    for v in ports:
        assert sum(not edges[i]["mate"] for _, i in adj[v]) == 2

    # Crossing parity, and connectivity after deleting every compressed vertex.
    for omitted in [None] + vertices:
        root = next(v for v in vertices if v != omitted)
        color = {root: 0}
        queue = [root]
        for v in queue:
            for u, i in adj[v]:
                if u == omitted or edges[i]["mate"]:
                    continue
                val = color[v] ^ (edges[i]["length"] % 2)
                if u not in color:
                    color[u] = val
                    queue.append(u)
                assert color[u] == val
        assert len(color) == len(vertices) - int(omitted is not None)
        if omitted is None:
            assert all(color[u] == color[v] for u, v in mates)
            assert all(color[x] == color["X0"] for x in ports[:3])
            assert all(color[y] != color["X0"] for y in ports[3:])

    # Each nontree edge and its tree path give the binary cycle-space basis.
    root = vertices[0]
    trace = {root: 0}
    queue = [root]
    tree = set()
    for v in queue:
        for u, i in adj[v]:
            if u not in trace:
                tree.add(i)
                trace[u] = trace[v] ^ (1 << i)
                queue.append(u)
    basis = []
    for i, e in enumerate(edges):
        if i not in tree:
            u, v = e["ends"]
            basis.append(trace[u] ^ trace[v] ^ (1 << i))
    assert len(trace) == len(vertices)
    assert len(basis) == len(edges) - len(vertices) + 1
    mask = 0
    dyadic_even_sets = Counter()
    dyadic_cycles = []
    for n in range(1, 1 << len(basis)):
        mask ^= basis[(n & -n).bit_length() - 1]
        length = sum(w * (mask & family).bit_count() for w, family in weights.items())
        if length & (length - 1):
            continue
        dyadic_even_sets[length] += 1
        first_edge = (mask & -mask).bit_length() - 1
        queue = [edges[first_edge]["ends"][0]]
        seen = set(queue)
        used = 0
        for v in queue:
            for u, i in adj[v]:
                if mask & (1 << i):
                    used |= 1 << i
                    if u not in seen:
                        seen.add(u)
                        queue.append(u)
        if used == mask:
            dyadic_cycles.append((length, mask))
    assert not dyadic_cycles
    print("physical vertices", data["physical_order"], "compressed graph", len(vertices), len(edges))
    print("cycle-space rank", len(basis), "nonempty edge sets", (1 << len(basis)) - 1)
    print("even subgraphs of dyadic total length (including disconnected)", sorted(dyadic_even_sets.items()))
    print("simple dyadic cycles", len(dyadic_cycles))
    print("crossing graph is bipartite after expansion and vertex-biconnected")


if __name__ == "__main__":
    main()
