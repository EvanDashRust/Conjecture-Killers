"""Run python -B shared_anchor_landing_check.py."""
from itertools import product


def pathstep(a, b):
    step = 1 if a <= b else -1
    return list(range(a + step, b + step, step))


def verify():
    layouts = alternatives = 0
    for same, left, forward, p, w, a, z in product(
            (False, True), (False, True), (False, True),
            (1, 2, 6), (1, 5), (0, 2), (0, 3)):
        L = ["h", "a1", "a2"] + (["y"] if same else [])
        U = ["b1", "b2"] + ([] if same else ["y"])
        if not forward:
            U.reverse()
        pieces = (L, U) if left else (U, L)
        pos = {}
        intervals = []
        m = a
        for i, piece in enumerate(pieces):
            if i:
                m += 100
            start = m
            for j, name in enumerate(piece):
                if j:
                    m += p if name == "a1" else 3
                pos[name] = m
            intervals.append(m - start)
        m += z
        links = [("a1", "b1"), ("a2", "b2"), ("h", "y")]
        use = [0, 1] if forward else ([0, 1, 2] if same else [0, 2])
        tips = sorted(pos[x] for i in use for x in links[i])
        row = [1, 3, 2, 4] if len(tips) == 4 else (
            [1, 4, 5, 3, 2, 6] if left else [1, 5, 4, 2, 3, 6])
        lengths = set()
        for changes in product((0, 1), repeat=len(set(use) & {0, 1})):
            costs = [3 + sum(changes[:1]), 4 + sum(changes[1:]), w]
            route = list(range(tips[0] + 1))
            used = []
            for i, t in enumerate(row[1:], 1):
                y = tips[t-1]
                if i % 2 == 0:
                    route.extend(pathstep(route[-1], y))
                    continue
                k, = [j for j in use if {route[-1], y} ==
                      {pos[t] for t in links[j]}]
                used.append(k)
                route.extend((k, r) for r in range(1, costs[k]))
                route.append(y)
            route.extend(pathstep(route[-1], m))
            assert sorted(used) == use
            assert route[0] == 0 and route[-1] == m
            assert len(route) == len(set(route))
            v = len(route) - 1
            assert m - sum(intervals) <= v <= m + 4 + 5 + w
            lengths.add(v)
            alternatives += 1
        assert len(lengths) == 1 + len(set(use) & {0, 1})
        assert max(lengths) - min(lengths) == len(lengths) - 1
        layouts += 1
    return layouts, alternatives


def ranks():
    tested = 0
    for l in range(1, 25):
        tips = {v: 2*v for v in range(1, l+1)}
        for x, y in product(range(1, 2*l+2), repeat=2):
            i, j = (sum(z < q for z in tips.values()) for q in (x, y))
            if i == j:
                continue
            chosen = list(range(min(i,j)+2, max(i,j)+1))
            if i > j:
                chosen.reverse()
            seq = [x, *(tips[t] for t in chosen), y]
            assert len(chosen) == abs(i-j)-1
            assert all((b - a)*(j - i) > 0 for a,b in zip(seq, seq[1:]))
            tested += 1
    return tested


def fixture():
    import networkx as nx
    graph = nx.path_graph(101)
    graph.add_edge(0, 100)
    for i in (1, 2):
        nx.add_path(graph, [i, 110+i, 100-i])
        nx.add_path(graph, [i, 120+i, 130+i, 100-i])
    values = sorted(len(q)-1 for q in nx.all_simple_paths(graph, 0, 100))
    assert values == [1, 4, 5, 6, 7, 100]
    return values


if __name__ == "__main__":
    print("Layouts and lifts", verify(), "strict ranks", ranks())
    print("Missing side condition, all prices", fixture())
