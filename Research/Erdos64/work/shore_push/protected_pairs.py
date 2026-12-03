"""Read the existing private-path tracker; enumerate every protected crossing pair."""
from itertools import combinations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
source = HERE.parent / "terminal_spectra" / "six_port_barrier.json"
edges = json.loads(source.read_text())["edges"]


def spectrum(a, b, forbidden):
    graph = {}
    for edge in edges:
        u, v = edge["ends"]
        if edge["mate"] or forbidden in (u, v):
            continue
        graph.setdefault(u, []).append((v, edge["length"]))
        graph.setdefault(v, []).append((u, edge["length"]))
    lengths = set()
    count = 0
    seen = {a}
    def dfs(u, distance):
        nonlocal count
        if u == b:
            lengths.add(distance)
            count += 1
            return
        for v, length in graph[u]:
            if v in seen:
                continue
            seen.add(v)
            dfs(v, distance + length)
            seen.remove(v)
    dfs(a, 0)
    return sorted(lengths), count


def powers_after_shift(lengths, shift):
    return [n for n in lengths if n + shift >= 4 and not ((n + shift) & (n + shift - 1))]


if __name__ == "__main__":
    for side in "XY":
        ports = [side + str(i) for i in range(3)]
        for a, b in combinations(ports, 2):
            blocked, = set(ports) - {a, b}
            lengths, count = spectrum(a, b, blocked)
            print(a, b, "avoiding", blocked, "simple compressed paths", count,
                  "distinct lengths", len(lengths), "powers", powers_after_shift(lengths, 0),
                  "powers minus two", powers_after_shift(lengths, 2))
