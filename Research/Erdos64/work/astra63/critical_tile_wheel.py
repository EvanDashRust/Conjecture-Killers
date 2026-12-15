"""Independently enumerate physical lifts on all critical-tile assignments of a four-rim wheel.

The center of the physical graph is a two-vertex uncovered component. The
surrogate center is a single degree-four vertex. Only Python builtins are used.
"""

from itertools import product
from critical_tile_doubling import make_graph


def add_edge(graph, a, b):
    assert a != b and b not in graph.setdefault(a, set())
    graph.setdefault(b, set())
    graph[a].add(b)
    graph[b].add(a)


def build(kinds):
    real, donor = {}, {}
    physical_ports, donor_ports = {}, {}
    rooms = {"hub": [(0, 0), (0, 1)]}
    add_edge(real, (0, 0), (0, 1))
    for i, large in enumerate(kinds, 1):
        n, mask = (7, 439472) if large else (3, 7)
        source = make_graph(n, mask)
        rooms[i] = [(i, j) for j in range(n)]
        physical_ports[i] = [(i, j) for j, neighbors in enumerate(source) if len(neighbors) == 2]
        for j, neighbors in enumerate(source):
            for k in neighbors:
                if j < k:
                    add_edge(real, (i, j), (i, k))
        if large:
            donor_ports[i] = [(i, j) for j in range(3)]
            for j in range(3):
                add_edge(donor, (i, j), (i, (j+1) % 3))
        else:
            donor_ports[i] = [(i, 0)] * 3
    real_seams = {}
    for i in range(1, 5):
        next_i = i % 4 + 1
        real_pairs = [(physical_ports[i][1], physical_ports[next_i][0]),
                      (physical_ports[i][2], (0, (i-1)//2))]
        donor_pairs = [(donor_ports[i][1], donor_ports[next_i][0]),
                       (donor_ports[i][2], (0, 0))]
        for (a, b), (x, y) in zip(real_pairs, donor_pairs):
            add_edge(real, a, b)
            add_edge(donor, x, y)
            real_seams[x, y] = a, b
            real_seams[y, x] = b, a
    return real, donor, rooms, real_seams


def simple_cycles(graph):
    # The initial site is the unique minimum; the second step fixes orientation.
    for first in sorted(graph):
        stack = [(first,)]
        while stack:
            path = stack.pop()
            v = path[-1]
            if len(path) >= 3 and first in graph[v] and path[1] < v:
                yield path
            stack.extend(path + (w,) for w in graph[v] if w > first and w not in path)


def local_paths(graph, region, s, t):
    stock = [(s,)]
    paths = {}
    while stock:
        path = stock.pop()
        if path[-1] == t:
            paths.setdefault(len(path)-1, path)
            continue
        stock.extend(path + (w,) for w in graph[path[-1]] if w in region and w not in path)
    return paths


def verify():
    cycles = 0
    for kinds in product((False, True), repeat=4):
        real, donor, rooms, correspondence = build(kinds)
        for cyc in simple_cycles(donor):
            length = len(cyc)
            if length < 4 or length & (length-1):
                continue
            edges = list(zip(cyc, cyc[1:] + cyc[:1]))
            seams = [correspondence[edge] for edge in edges if edge in correspondence]
            assert seams
            options = []
            for edge_a, edge_b in zip(seams, seams[1:] + seams[:1]):
                s, t = edge_a[1], edge_b[0]
                assert s[0] == t[0]
                region = rooms["hub" if s[0] == 0 else s[0]]
                options.append(local_paths(real, region, s, t))
            # The independent search allows every actual length in each region.
            # It does not assume the correction rule or the named price intervals.
            routes = {0: ()}
            for choices in options:
                routes = {total + count + 1: prefix + path
                          for total, prefix in routes.items() for count, path in choices.items()}
            witness = routes[2*length]
            assert len(witness) == len(set(witness)) == 2*length
            assert all(b in real[a] for a, b in zip(witness, witness[1:] + witness[:1]))
            cycles += 1
    print("wheel assignments: 16")
    print("independently lifted simple dyadic cycles:", cycles)


if __name__ == "__main__":
    verify()

