"""Check the three-pole input independently by scanning the existing small cubic catalogs."""

from collections import Counter
from pathlib import Path


def graph6(line):
    n = ord(line[0]) - 63
    bits = "".join(f"{ord(c) - 63:06b}" for c in line[1:])
    adj = {v: set() for v in range(n)}
    for v in adj:
        for w in range(v):
            if bits[v * (v - 1) // 2 + w] == "1":
                adj[v].add(w)
                adj[w].add(v)
    return adj


def deletions(adj):
    # A surviving deletion meets each 4- and 8-cycle of the cap.
    possible = set(adj)
    for start in adj:
        def extend(path):
            if len(path) in (4, 8) and start in adj[path[-1]]:
                possible.intersection_update(path)
            if possible and len(path) < 8:
                for w in adj[path[-1]]:
                    if w > start and w not in path:
                        extend((*path, w))

        extend((start,))
        if not possible:
            return
    for deleted in possible:
        remaining = {v: ws - {deleted} for v, ws in adj.items() if v != deleted}
        reached = {next(iter(remaining))}
        queue = list(reached)
        for v in queue:
            for w in remaining[v] - reached:
                reached.add(w)
                queue.append(w)
        if len(reached) == len(remaining):
            yield remaining


def isomorphic(adj, other):
    def extend(assigned, rest):
        if not rest:
            return True
        domains = {
            v: [w for w in rest if len(adj[v]) == len(other[w])
                and all((a in adj[v]) == (b in other[w]) for a, b in assigned.items())]
            for v in adj if v not in assigned
        }
        v = min(domains, key=lambda x: len(domains[x]))
        return any(extend({**assigned, v: w}, rest - {w}) for w in domains[v])

    return len(adj) == len(other) and extend({}, set(other))


def main():
    catalog = Path(__file__).resolve().parents[2] / "reviewer"
    for n in range(4, 17, 2):
        if n == 4:
            expected = {"triangle": graph6("Bw")}
        elif n in (8, 16):
            lines = (catalog / f"three_poles_{n-1}.g6").read_text().splitlines()
            expected = {line: graph6(line) for line in lines}
        else:
            expected = {}
        hits = Counter()
        caps = (catalog / f"cub{n:02d}.g6").read_text().splitlines()
        assert len(caps) == [1, 2, 5, 19, 85, 509, 4060][(n - 4) // 2]
        for cap in caps:
            for piece in deletions(graph6(cap)):
                labels = [name for name, other in expected.items() if isomorphic(piece, other)]
                assert len(labels) == 1, (cap, piece, labels)
                hits[labels[0]] += 1
        assert set(hits) == set(expected)
        print(f"pole order {n - 1}: {len(caps)} cubic caps, "
              f"{sum(hits.values())} admissible vertex deletions, {len(hits)} types")


if __name__ == "__main__":
    main()
