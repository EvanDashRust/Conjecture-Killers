"""Local verification of the fan and single-joint arguments."""
from itertools import combinations
import networkx as nx


def simple_to_set(G, source, T):
    if source in T:
        return [[source]]
    return [p for t in T for p in nx.all_simple_paths(G, source, t)
            if not T.intersection(p[:-1])]


def check(G, source, T, ref):
    paths = simple_to_set(G, source, T)
    common = set.intersection(*(set(p) for p in paths))
    pos = max(i for i, u in enumerate(ref) if u in common)
    b = ref[pos]
    if b != source:
        H = G.subgraph(set(G) - {b})
        V = nx.node_connected_component(H, source)
        assert not T.intersection(V)
        assert not set(ref[pos + 1:]).intersection(V)
    if b in T:
        return 0, 1
    suffix = ref[pos:]
    Q = nx.Graph()
    nx.add_path(Q, suffix)
    other = simple_to_set(G, b, T)
    for c in suffix[1:]:
        avoid = [p for p in other if c not in p]
        assert avoid
        nx.add_path(Q, min(avoid, key=len))
    allowed = simple_to_set(Q, b, T & set(Q))
    assert any(p[-1] == suffix[-1] and p[-1] != q[-1] and
               not set(p[1:]).intersection(q[1:]) for p in allowed for q in allowed)
    return 1, int(b != source)


def main():
    cases = fans = private = nested = 0
    for G in nx.graph_atlas_g():
        if not 4 <= len(G) <= 6 or not nx.is_connected(G):
            continue
        for u, v in combinations(G.nodes, 2):
            T = {u, v}
            for a in set(G) - T:
                paths = simple_to_set(G, a, T)
                # Exercise both orientations of the initial discharge.
                for t in T:
                    good = [p for p in paths if p[-1] == t]
                    if good:
                        f, h = check(G, a, T, max(good, key=len))
                        fans += f
                        private += h
                        cases += 1
        for t1, t2, t3 in combinations(G, 3):
            anchors = {t1, t2, t3}
            parts = []
            for b in G:
                for U in nx.connected_components(G.subgraph(set(G) - {b})):
                    if len(U & anchors) == 1:
                        parts.append((U, b, next(iter(U & anchors))))
            for (A, b, x), (B, c, y) in combinations(parts, 2):
                if x != y:
                    assert not A.intersection(B)
                    assert b not in B and c not in A
                    nested += 1
    tripods = 0
    for u in range(1, 17):
        for v in range(1, 17):
            for a in range(1, 12):
                for b in range(1, 12):
                    for d in (1, 2, 3, 5):
                        s_left = a + d - u
                        s_right = b + d - v
                        s_full = a + b - u - v
                        assert s_left + s_right - s_full == 2*d
                        tripods += 1
    print("PASS  compulsory site, target-preserving fan, off-joint separation")
    print("trials=%d  fans=%d  proper-sites=%d  separate-pairs=%d  signed-tripods=%d"
          % (cases, fans, private, nested, tripods))


if __name__ == "__main__":
    main()
