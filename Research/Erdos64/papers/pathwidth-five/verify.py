"""Check the upper bound with Python 3.10+ and no external dependencies.
The generator need not be trusted. Input records are cycles or permutations.
See README.md for the byte format. No assertion is needed for correctness.
"""
from pathlib import Path
import sys


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def extensions(b, adj, read, stats):
    """Yield relabelled children. The first b vertices form the boundary."""
    n = len(adj)
    for x in [*range(b), n]:  # n is a new vertex
        old = set(range(b)) - {x}
        # A forbidden cycle at x need only be checked once for all choices
        # containing the same new edges of that cycle.
        blocked = []
        for mask in range(2**b):
            if x < b and (mask >> x) & 1:
                continue
            chosen = {v for v in old if (mask >> v) & 1}
            degree = len(chosen) + (adj[x].bit_count() if x < n else 0)
            for k in range(max(0, 3 - degree), 6 - len(old)):
                stats[0] += 1
                if any(needed <= chosen for needed in blocked):
                    continue
                N = n + int(x == n) + k
                new = set(range(N - k, N))
                # Attach x to the chosen old vertices and k new leaves.
                # A new leaf cannot occur on a cycle.
                tag = read(1)[0]
                if tag:
                    require(tag in (4, 8, 16), "bad cycle length")
                    cycle = list(read(tag))
                    require(cycle[0] == x and len(set(cycle)) == tag, "bad cycle")
                    require(all(v < n for v in cycle[1:]), "nonexistent vertex")
                    for u, v in zip(cycle[1:], cycle[2:]):
                        require(adj[u] & (1 << v), "missing internal edge")
                    needed = set()
                    for v in (cycle[1], cycle[-1]):
                        if x == n or not (adj[x] & (1 << v)):
                            needed.add(v)
                    require(needed <= chosen, "missing edge at root")
                    blocked.append(needed)
                    stats[2] += 1
                    continue

                # Zero requests insertion. Verify a complete bijection and
                # reconstruct the graph directly, without isomorphism tests.
                boundary = old | new
                h = len(boundary)
                require(h >= 3, "nonempty prefix with boundary below three")
                order = list(read(N))
                require(sorted(order) == list(range(N)), "bad permutation")
                require(set(order[:h]) == boundary, "boundary not preserved")
                out = list(adj) + [0] * (N - n)
                for v in chosen | new:
                    out[x] |= 1 << v
                    out[v] |= 1 << x
                where = {v: 1 << i for i, v in enumerate(order)}
                rows = []
                for v in order:
                    bits = out[v]
                    row = 0
                    while bits:
                        j = bits.bit_length() - 1
                        row |= where[j]
                        bits ^= 1 << j
                    rows.append(row)
                stats[1] += 1
                yield h, tuple(rows)


def verify(path):
    with path.open("rb") as f:
        def read(k):
            data = f.read(k)
            require(len(data) == k, "incomplete certificate")
            return data

        layer = {(0, ())}
        stats = [0, 0, 0]
        print("processed n0 n1 n2 n3 n4 n5 candidates rejected retained")
        last = {}
        for t in range(31):
            before, kept, _ = stats
            count = [0] * 6
            children = set()
            for b, adj in sorted(layer):
                require(len(adj) == t + b, "wrong layer")
                count[b] += 1
                last[b] = t
                children.update(extensions(b, adj, read, stats))
            tries, passed = stats[0] - before, stats[1] - kept
            print(t, *count, tries, tries - passed, passed, flush=True)
            layer = children
        require(not layer, "unresolved states at depth 31")
        require(last == {0: 0, 3: 15, 4: 23, 5: 30}, "wrong last layers")
        require(not f.read(1), "unused certificate data")
        print(f"Verified {stats[0]} extensions using {stats[2]} explicit cycles "
              f"and {stats[1]} permutations.", file=sys.stderr)


if __name__ == "__main__":
    verify(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("proof.bin"))
