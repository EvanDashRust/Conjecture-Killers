"""Check all local paths and cycles used by the uniform doubling descent."""

from itertools import combinations


ENCODINGS = {
    "triangle": "Bw",
    "seven_a": "FANTO",
    "seven_b": "FCS~?",
    "fifteen": "N???GgIcAOEAIA`OGS?",
}


def parse_graph6(encoded):
    order = ord(encoded[0]) - 63
    assert 0 < order < 63
    bits = "".join(f"{ord(char) - 63:06b}" for char in encoded[1:])
    assert len(bits) == 6 * ((order * (order - 1) // 2 + 5) // 6)
    edges = [set() for _ in range(order)]
    at = 0
    for right in range(order):
        for left in range(right):
            if bits[at] == "1":
                edges[left].add(right)
                edges[right].add(left)
            at += 1
    assert "1" not in bits[at:]
    return edges


def path_lengths(edges, start, end):
    found = set()
    stack = [(start, frozenset({start}))]
    while stack:
        vertex, visited = stack.pop()
        if vertex == end:
            found.add(len(visited) - 1)
            continue
        for other in edges[vertex] - visited:
            stack.append((other, visited | {other}))
    return found


def cycle_lengths(edges):
    found = set()
    for start in range(len(edges)):
        stack = [(start, frozenset({start}))]
        while stack:
            vertex, visited = stack.pop()
            if len(visited) >= 3 and start in edges[vertex]:
                found.add(len(visited))
            for other in edges[vertex] - visited:
                if other > start:
                    stack.append((other, visited | {other}))
    return found


def main():
    menus = {"bare": [{0}] * 3}
    for name, code in ENCODINGS.items():
        edges = parse_graph6(code)
        ports = [v for v, neighbors in enumerate(edges) if len(neighbors) == 2]
        assert len(ports) == 3 and all(len(neighbors) in {2, 3} for neighbors in edges)
        cycles = sorted(cycle_lengths(edges))
        assert all(length & (length - 1) for length in cycles)
        menus[name] = [path_lengths(edges, a, b) for a, b in combinations(ports, 2)]
        print(name, "ports", ports, "cycles", cycles,
              "paths", [sorted(menu) for menu in menus[name]])
    for original, surrogate in (
        ("triangle", "bare"), ("seven_a", "triangle"),
        ("seven_b", "triangle"), ("fifteen", "seven_b"),
    ):
        required = {2 * length + 1 for menu in menus[surrogate] for length in menu}
        assert all(required <= menu for menu in menus[original])
        print(original, "covers the doubled", surrogate, "transits", sorted(required))


if __name__ == "__main__":
    main()
