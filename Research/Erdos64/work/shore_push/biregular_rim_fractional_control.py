"""Physical 5/7-rim expansion defeating the uniform degree-four LP."""

from six_rim_transition_control import adjacency, cycle_edges, cycles_of_length, edge


def main():
    edges = set()
    for i, step in enumerate((1, 2, 1, 2, 3)):
        for j in range(7):
            edges.add(edge(f"r{i}{j}", f"r{i}{(j+step)%7}"))
            edges.add(edge(f"c{i}{j}", f"c{(i+1)%5}{j}"))
            edges.add(edge(f"r{i}{j}", f"c{i}{j}"))
    graph = adjacency(edges)
    assert len(graph) == 70 and len(edges) == 105
    assert all(len(neighbors) == 3 for neighbors in graph.values())
    assert not any(cycles_of_length(graph, 4))
    assert not any(cycles_of_length(graph, 8))
    print("70 vertices, 105 edges, cubic; no C4 or C8")
    first = None
    for cycle in cycles_of_length(graph, 16):
        if first is None:
            first = cycle
        elif cycle_edges(first).isdisjoint(cycle_edges(cycle)):
            print("edge-disjoint C16:", " ".join(first), "|", " ".join(cycle))
            return
    raise AssertionError("expected two edge-disjoint physical C16")


if __name__ == "__main__":
    main()
