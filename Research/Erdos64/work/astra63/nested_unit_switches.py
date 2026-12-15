"""Finite certificates for nested_unit_switches.md; standard Python only."""

from itertools import combinations


MODULUS = 2047
MASK = frozenset({64, 182, 484, 536, 584, 621, 661, 883,
                  929, 988, 1172, 1435, 1963})


def switch_graph():
    graph = [[] for _ in range(4)]
    sockets = []
    for a, b in combinations(range(4), 2):
        length = 5 if (a, b) == (0, 1) else 3
        interior = list(range(len(graph), len(graph) + length - 1))
        graph.extend([] for _ in interior)
        if (a, b) in {(0, 1), (0, 2)}:
            sockets.append(interior[0])
        path = [a, *interior, b]
        for u, v in zip(path, path[1:]):
            graph[u].append(v)
            graph[v].append(u)
    return graph, sockets


def physical_spectra(graph, sockets):
    paths, cycles = set(), set()
    for start in range(len(graph)):
        def dfs(current, seen):
            if start == sockets[0] and current == sockets[1]:
                paths.add(len(seen) - 1)
            for neighbor in graph[current]:
                if neighbor == start and len(seen) >= 3:
                    cycles.add(len(seen))
                elif neighbor not in seen:
                    dfs(neighbor, seen | {neighbor})
        dfs(start, {start})
    return paths, cycles


def main():
    graph, sockets = switch_graph()
    passages, cycles = physical_spectra(graph, sockets)
    assert len(graph) == 18 and [len(graph[s]) for s in sockets] == [2, 2]
    assert passages == {2, 9, 11, 12, 14}
    assert cycles == {9, 11, 12, 14}
    print(f"Switch order, sockets, path and cycle lengths: "
          f"{len(graph)}, {sockets}, {sorted(passages)}, {sorted(cycles)}")

    m = MODULUS
    powers = set()
    value = 1
    while value not in powers:
        powers.add(value)
        value = 2 * value % m
    assert (value, len(powers)) == (1, 11)
    assert not (MASK & {(s - t) % m for s in passages for t in powers})
    sums = {s + v for s in passages for v in passages}
    forbidden = {(a + t - z) % m for a in MASK for t in powers for z in sums}
    forbidden |= {(t - s - 2) % m for t in powers for s in passages}
    right = set(range(m)) - forbidden
    assert len(right) == 945
    assert {(a + b) % m for a in MASK for b in right} == set(range(m))
    print(f"Dyadic residue count, left and right sizes, sumset size: "
          f"{len(powers)}, {len(MASK)}, {len(right)}, {m}")

    # A separate check operates directly on the chosen physical stem prices.
    # Compute the entire set of (right- and left-facing) selected costs over
    # all residue columns; then verify every distinct formula for a cycle.
    stems = []
    for i in range(m):
        x = min(a for a in MASK if (4 * i - a) % m in right)
        stems.append(2 + (2 * i - x - 2) % m)
    left = {(stems[i] + price - 2 * i) % m
            for i in range(m) for price in passages}
    rightward = {(stems[i] + price + 2 * i) % m
                 for i in range(m) for price in passages}
    assert not powers.intersection(left)
    assert not powers.intersection((value + 2) % m for value in rightward)
    assert all((a + b) % m not in powers for a in left for b in rightward)
    assert min(stems) >= 2 and max(stems) <= 2048
    print(f"Selected stem extrema, one- and two-sided cost footprint sizes: "
          f"{min(stems)}, {max(stems)}, {len(left)}, {len(rightward)}")
    print("All transfer residue checks passed.")

    d = 21 * m
    extras = []
    for i in range((d + 1) // 2):
        x = min(a for a in MASK if (4 * i - a) % m in right)
        u = 1 + (4 * i - x - 1) % m
        cost = d - 2 * i + u
        assert cost >= 2 and cost + min(passages) >= d - 2 * i
        assert (cost - 2 * i) % m == (-x) % m
        assert (cost + 2 * i) % m in right
        extras.append(u + max(passages))
    longest = d + max(extras)
    last_max = max(i for i, excess in enumerate(extras) if d + excess == longest)
    assert d - 2 * last_max <= 2 * m
    for power in (20, 25, 30):
        count = (2**power) // (d + 1) + 1
        lo, hi = count * (d + 1) + 1, count * (longest + 1) + 1
        assert 2**power < lo <= hi < 2**(power + 1)
        print(f"Geodesic chunk d={d}, b={longest}; {count} chunks; "
              f"external cycle length range [{lo},{hi}] inside a dyadic gap.")


if __name__ == "__main__":
    main()
