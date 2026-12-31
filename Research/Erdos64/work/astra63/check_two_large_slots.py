"""Small controls for the missing-edge transfer. Needs NetworkX."""
from itertools import combinations
import networkx as nx


def pairs(z):
    return combinations(sorted(z), 2)


def edges(path):
    return frozenset(tuple(sorted(p)) for p in zip(path, path[1:]))


def marked(H, e):
    F = H.copy()
    F.remove_edge(*e)
    blocks = [set(b) for b in nx.biconnected_components(F) if len(b) >= 3]
    if not blocks or nx.is_biconnected(F):
        return 0
    seen = 0
    for x, y in pairs(H):
        paths = list(nx.all_simple_paths(H, x, y))
        totals = {len(p)-1-(e in edges(p)) for p in paths}
        for block in blocks:
            for p in paths:
                idx = [j for j,v in enumerate(p) if v in block]
                if len(idx) >= 2 and idx[-1]-idx[0] == len(idx)-1:
                    i, j = idx[0], idx[-1]
                    if e in edges(p[i:j+1]):
                        continue
                    turn = F.subgraph(block)
                    if not all(turn.has_edge(u, v)
                               for u,v in zip(p[i:j], p[i+1:j+1])):
                        continue
                    # Do not reuse a site on the exterior; replace between first and last hit.
                    old = len(p)-1-(e in edges(p))-(j-i)
                    assert all(old+len(t)-1 in totals
                               for t in nx.all_simple_paths(turn, p[i], p[j]))
                    seen += 1
                    break
            else:
                raise AssertionError((list(H.edges), e, x, y, block))
    return seen


def cut_checks(H):
    circuits = []
    for p in nx.simple_cycles(H):
        if len(p) >= 3:
            circuits.append(edges(p+[p[0]]))
    count = 0
    for trio in combinations(sorted(tuple(sorted(e)) for e in H.edges), 3):
        G = H.copy()
        G.remove_edges_from(trio)
        if nx.is_connected(G):
            at = set.intersection(*map(set, trio))
            assert at or any(set(trio) <= c for c in circuits)
            continue
        shores = list(nx.connected_components(G))
        assert len(shores) == 2
        for u in shores:
            assert all(len(set(e) & u) == 1 for e in trio)
            if len(u) > 1:
                assert len(set.union(*(set(e) & u for e in trio))) == 3
                assert nx.is_biconnected(G.subgraph(u))
        count += 1
    return count


def arith():
    checks = 0
    for T in range(200, 5001):
        # sigma*T = h; allow s<=T+h/4.
        h = T//25
        for s in sorted({0, T, T+h//4} | {t for j in range(4, 15)
                    for t in [2**j-h-1, 2**j-h, 2**j-h+1, 2**j-T]
                    if 0 <= t <= T+h//4}):
            p = 1 << (s+h-1).bit_length()
            if p-s <= T:
                assert 0 <= p-s-h//2 <= p-s <= T
            elif p//2-s >= h/2:
                assert 0 <= p//2-s-h//4 <= p//2-s <= T
            else:
                assert 0 <= p-s-4*h <= p-s-1.5*h <= T
            checks += 1
    return checks


def main():
    tests = cuts = graphs = 0
    for H in nx.graph_atlas_g():
        if not 3 <= len(H) <= 6 or not nx.is_biconnected(H):
            continue
        for e in H.edges():
            tests += marked(H, tuple(sorted(e)))
        if len(H) >= 4 and nx.node_connectivity(H) >= 3:
            graphs += 1
            cuts += cut_checks(H)
    print("endpoint-block extensions", tests)
    print("three-connected graphs", graphs, "three-edge cuts", cuts)
    print("dyadic windows", arith())


if __name__ == "__main__":
    main()
