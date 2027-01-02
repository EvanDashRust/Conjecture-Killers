"""Exact margin checks and a small-scale physical control on separated exit samples."""
from collections import Counter
from itertools import combinations
import networkx as nx

counts = Counter()


def margins(k, K, extra, amp):
    L = (10**40 if amp else 10**18)*K + extra
    b = L//10**7
    M = (10**8 if amp else 1)*L
    cap = 2*10**7*(10**8 if amp else 1)
    assert (M+b-1)//b+1 <= cap
    assert b >= 2*cap*k and b > 20*(k+1)
    assert L//300 > 2*(L//1000 + k + 2)
    # l >= L/1000, including a partial last advance.
    assert 200000*(4*b+5*k+6+2*cap*k) < L
    assert 200000*(5*b+k+2) < L
    assert 1000*50*(30*b+7*k+12) <= L
    assert 1000*100*128*K <= L
    assert 7*79 >= 500  # H <= 7z after absorbing .20+.01
    assert 100*M > 2*(6*M+k)+1
    if amp:
        r = M//1000
        assert r % 4 == 0
        assert M//200-2*r-k-3 >= M//400
        assert (M//400-1)//2 >= M//1000
        assert r//4 - 3*L - k >= 20000*L
        assert r//4-200*L-k > k
        assert 2*20000 < L
    counts["scale_checks"] += 1


for k in [*range(101), 10**6, 10**50]:
    for K in ((k+1)**2, k+1):
        for extra in (0, 1, 9999999, 10**43):
            for amp in (False, True):
                margins(k, K, extra, amp)


# Parallel true rails with simultaneous exits. All arms of one rail
# finish at its one common gate. Subdivision costs are unit lengths.
D, gate, j = 400, 270, 266
S, T = "s", "t"
g, short = nx.Graph(), nx.Graph()
rails, arms = [], []
serial = 0


def strand(a, b, length):
    global serial
    name = serial
    serial += 1
    interior = [("edge", name, v) for v in range(1, length)]
    nx.add_path(g, [a, *interior, b])
    if length == 1:
        short.add_edge(a, b, weight=1)
    else:
        short.add_edge(a, interior[0], weight=1)
        short.add_edge(interior[0], b, weight=length-1)
    return [a, *interior, b]


for rail in range(3):
    starts = list(range(175, 202))
    marked = [0, 155, *starts, gate, D]
    nodes = [S, *[("rail", rail, x) for x in marked[1:-1]], T]
    p = [S]
    for i, x in enumerate(marked[:-1]):
        p += strand(nodes[i], nodes[i+1], marked[i+1]-x)[1:]
    rails.append(p)
    for x in starts:
        arms.append((rail, x, strand(p[x], p[gate], gate-x+(x+rail)%3)))

for cycle in nx.simple_cycles(short):
    size = sum(short[a][b]["weight"] for a, b in zip(cycle, cycle[1:]+cycle[:1]))
    assert size & (size-1)
    counts["dyadic_free_cycles"] += 1

h = nx.single_source_shortest_path_length(g, S)
f = {a:D-b for a, b in nx.single_source_shortest_path_length(g, T).items()}
assert h[T] == D and all(0 <= h[a]-f[a] <= 2 for a in g)
visited = set()
for walk in nx.all_simple_paths(g, S, T):
    assert D <= len(walk)-1 <= D+2
    visited.update(walk)
    counts["low_references"] += 1
assert visited == set(g)

points = []
ends = set()
dist = [nx.multi_source_dijkstra_path_length(g, p, weight=None) for p in rails]
for rail, x, arm in arms:
    p = rails[rail]
    q = next(i for i, v in enumerate(arm) if f[v] == j)
    assert q <= j-x+4
    assert arm[q] not in ends
    ends.add(arm[q])
    extension = p[:x]+arm[:q]+nx.shortest_path(g, arm[q], T)
    assert nx.is_simple_path(g, extension) and p[155] in extension
    assert len(extension)-1 <= D+2
    pts = [next(v for v in arm if f[v] == j-t) for t in (21, 7)]
    assert all(dist[rail][v] > 7 for v in pts)
    points.append((rail, x, pts))
    counts["disjoint_exits"] += 1
for (i, x, p), (l, y, q) in combinations(points, 2):
    for a in p:
        for b in q:
            assert nx.shortest_path_length(g, a, b) > 7
            counts["across_rails" if i != l else "same_rail"] += 1

# Cover-to-connected conversion, keeping repeated physical sites only once.
labels = {q[0] for _, _, q in points} | {S,T}
for radius in (7, 21, 60, 100):
    net = {}
    for v in g:
        if v in net:
            continue
        for u in nx.single_source_shortest_path_length(g, v, cutoff=radius):
            net.setdefault(u, v)
    tree = nx.Graph()
    tree.add_nodes_from(net.values())
    tree.add_edges_from((net[a], net[b]) for a, b in g.edges if net[a] != net[b])
    assert nx.is_connected(tree)
    region = nx.Graph()
    region.add_nodes_from(tree)
    for a, b in nx.minimum_spanning_edges(tree, data=False):
        path = nx.shortest_path(g, a, b)
        assert len(path)-1 <= 2*radius+1
        nx.add_path(region, path)
    for a in labels:
        nx.add_path(region, nx.shortest_path(g, a, net[a]))
    assert nx.is_connected(region) and set(region) >= labels
    assert region.size() <= (len(tree)-1)*(2*radius+1)+len(labels)*radius
    counts["cover_to_tree"] += 1
print(dict(sorted(counts.items())))
