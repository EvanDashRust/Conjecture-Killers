"""Read the physical T40 and check the local facts in its minimum-emulator proof."""

from collections import Counter
from pathlib import Path
import json


def main():
    base = Path(__file__).resolve().parents[1] / "physical_dichotomy" / "completion_results.json"
    edges = json.loads(base.read_text())[-1]["result"]["T"]
    adj = [set() for _ in range(40)]
    for u, v in edges:
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    ports = {v for v, star in enumerate(adj) if len(star) == 2}
    assert ports == set(range(20, 40))
    assert all(len(adj[v]) == 3 for v in range(20))
    for omitted in range(40):
        start = 1 if omitted == 0 else 0
        seen = {start}
        queue = [start]
        for v in queue:
            for w in adj[v] - seen - {omitted}:
                seen.add(w)
                queue.append(w)
        assert len(seen) == 39
    pairs = {l: set() for l in range(1, 5)}
    for p in ports:
        paths = [[p]]
        for l in range(1, 5):
            paths = [path + [w] for path in paths for w in adj[path[-1]] if w not in path]
            pairs[l].update((p, path[-1]) for path in paths if path[-1] in ports and p < path[-1])
    assert len(pairs[1]) == 6 and len({v for pair in pairs[1] for v in pair}) == 12
    assert Counter(v for pair in pairs[2] for v in pair) == Counter(ports)
    assert {(21, 22), (31, 32)} <= pairs[2]
    rows = {p: sorted(v for pair in pairs[3] if p in pair for v in pair if v != p)
            for p in (21, 22, 31, 32)}
    assert rows == {21: [23, 39], 22: [20, 25], 31: [29, 33], 32: [30, 35]}
    assert (21, 31) not in pairs[4]
    print("six possible direct port edges", sorted(pairs[1]))
    print("ten possible length-two pairs", sorted(pairs[2]))
    print("special length-three neighborhoods", rows)
    print("no length-four path between 21 and 31")
    print("all 40 single-vertex deletions from T40 are connected")


if __name__ == "__main__":
    main()
