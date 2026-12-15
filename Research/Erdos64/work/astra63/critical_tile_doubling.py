"""Check concrete terminal spectra for the exact doubling substitution."""
from itertools import combinations

CASES = ((3, 7), (7, 380208), (7, 439472), (8, 48641120), (8, 91311172))


def make_graph(n, mask):
    adj = [[] for _ in range(n)]
    for bit, (a, b) in enumerate(combinations(range(n), 2)):
        if mask & (1 << bit):
            adj[a].append(b)
            adj[b].append(a)
    return adj


def spectrum(adj, s, t):
    paths = [([s], {s})]
    lengths = set()
    while paths:
        path, visited = paths.pop()
        if path[-1] == t:
            lengths.add(len(path) - 1)
            continue
        for neighbor in adj[path[-1]]:
            if neighbor not in visited:
                paths.append(([*path, neighbor], visited | {neighbor}))
    return sorted(lengths)


if __name__ == "__main__":
    for n, mask in CASES:
        graph = make_graph(n, mask)
        ports = [v for v, nb in enumerate(graph) if len(nb) == 2]
        assert len(ports) == 3
        for s, t in combinations(ports, 2):
            actual = spectrum(graph, s, t)
            assert actual == list(range(actual[0], n))
            assert (1 in actual if n == 3 else {3, 5} <= set(actual))
            print(f"{n} {mask} ports {s},{t}: {actual}")

