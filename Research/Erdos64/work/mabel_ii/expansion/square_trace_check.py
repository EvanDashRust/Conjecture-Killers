"""Finite checks for square_trace.md and physical_squares.md. Run without -O."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, pairwise
from random import Random
import networkx as nx

rng = Random(8246482)
counts = Counter()


def curve(n):
    # Integer corners shifted 1/2 in both coordinates when tracing.
    if n == 0:
        return 16, [(0, 0), (16, 0)], [(8, 0)]
    a, path, centers = curve(n-1)
    b = a + 14
    s = a+b
    transforms = [lambda x,y: (y, x), lambda x,y: (x, b+y),
                  lambda x,y: (b+x, b+y), lambda x,y: (s-y, a-x)]
    def lift(seq):
        return [f(*xy) for f in transforms for xy in seq]
    return s, lift(path), lift(centers)


def events(seg, m):
    # Each point of seg is actually the indicated unit lattice cell center.
    # Crossing an integer lattice edge gives a separate event.
    edges = []
    occupied = set()
    for (x,y),(xx,yy) in pairwise(seg):
        assert (x == xx) != (y == yy)
        dx, dy = int(xx > x)-int(xx < x), int(yy > y)-int(yy < y)
        while (x,y) != (xx,yy):
            assert (x,y) not in occupied
            occupied.add((x,y))
            if dx:
                r = x+(dx>0)
                e = ((r,y),(r,y+1))
            else:
                r = y+(dy>0)
                e = ((x,r),(x+1,r))
            a, b = (x,y), (x+dx,y+dy)
            adj = [v for v in (a,b) if min(v) >= 0 and max(v) < m]
            assert adj
            edges.append((e,adj))
            x, y = b
    assert len(occupied) == len(edges)
    return edges


def trace(d):
    s, pts, mids = curve(d)
    m = s+41
    offset = lambda a: [(x+20,y+20) for x,y in a]
    curve_edges = events([(-1,20)]+offset(pts)+[(m,20)], m)
    incidences = defaultdict(list)
    for j,(edge,adj) in enumerate(curve_edges):
        for cell in adj:
            incidences[cell].append(j)
    graph = nx.Graph()
    for (x,y), ids in incidences.items():
        # Unit lattice faces fill the square by boundary parity. Disjoint
        # closed systems not meeting the trace create no further events.
        assert len(ids) == 2
        a,b = ids
        corners = [(x,y),(x+1,y),(x+1,y+1),(x,y+1)]
        graph.add_edge(a,b,arc=corners)
    counts['square events'] += len(curve_edges)
    assert {i for i,deg in graph.degree if deg%2} == {0,len(curve_edges)-1}
    route = nx.shortest_path(graph, 0, len(curve_edges)-1)
    for _ in range(6):
        ends = [rng.choice(entry[0]) for entry in curve_edges]
        walk = [ends[route[0]]]
        for a,b in pairwise(route):
            poly = graph[a][b]['arc']
            start, last = poly.index(ends[a]), poly.index(ends[b])
            step = rng.choice([1,-1])
            while start != last:
                start = (start+step)%4
                walk.append(poly[start])
        keep, index = [], {}
        for v in walk:
            if v in index:
                while keep[-1] != v:
                    del index[keep.pop()]
            else:
                index[v] = len(keep)
                keep.append(v)
        assert keep[0][0]==0 and keep[-1][0]==m
        assert len(keep)==len(set(keep))
        assert all(abs(x-a)+abs(y-b)==1 for (x,y),(a,b) in pairwise(keep))
        for x,y in offset(mids):
            # Integer test for distance to (x+1/2,y+1/2) in the projection.
            assert any(abs(2*i-2*x-1)<=3 and abs(2*j-2*y-1)<=3 for i,j in keep)
            counts['retained checkpoints'] += 1
        counts['simple physical traces'] += 1
        counts['erased walk steps'] += len(walk)-len(keep)


def test_layers():
    for g in nx.graph_atlas_g()+[nx.cycle_graph(q) for q in (9,14,25,38)]+[nx.grid_2d_graph(6,9)]:
        if len(g)<4 or not nx.is_connected(g):
            continue
        all_d = dict(nx.all_pairs_shortest_path_length(g))
        for o in g:
            dist = all_d[o]
            tree = nx.bfs_tree(g,o).to_undirected()
            for level in range(1,1+max(dist.values())):
                high = g.subgraph([v for v in g if dist[v]>=level])
                for cc in nx.connected_components(high):
                    tips = [v for v in cc if dist[v]==level]
                    for x,y in combinations(tips,2):
                        k = all_d[x][y]//3
                        if not k:
                            continue
                        below = nx.shortest_path(tree,x,y)
                        above = nx.shortest_path(high,x,y)
                        assert set(above)&set(below)=={x,y}
                        sets = [above,below[:k+1],below[k:-k],below[-k-1:]]
                        for a,b in zip(sets[:2],sets[2:]):
                            assert min(all_d[i][j] for i in a for j in b)>=k
                        counts['physical layer cycles'] += 1
                        u = lambda i: min(k,max(0,all_d[x][i]-k))
                        v = lambda i: min(k,max(0,dist[i]-level+k))
                        assert all(v(i)==k for i in above)
                        assert all(u(i)==0 for i in sets[1])
                        assert all(v(i)==0 for i in sets[2])
                        assert all(u(i)==k for i in sets[3])
                        for i,j in g.edges:
                            assert abs(u(i)-u(j))<=1 and abs(v(i)-v(j))<=1
                            if min(u(i),u(j))<k and max(u(i),u(j))>0:
                                assert max(all_d[x][i],all_d[x][j])<=2*k
                                counts['localized events']+=1


def powers():
    for j in range(4,404):
        delta = F(1,j)
        for beta in 1/(2-delta), F(1,2)+(delta/4)**2/100000:
            q = 1/(1-beta)
            e = q-2
            s = delta*e/4
            assert 0<e<=F(1,3)
            assert 2+s-q*(1-e/10)<0
            assert (2+s)/q+beta*e/10<1
            assert s-(delta/2)*e<0
            assert s*(1-delta)<delta/2
            assert 2-delta/2 > (2+s)*(1-delta)
            counts['exact exponent tests'] += 1


if __name__ == '__main__':
    assert __debug__
    for depth in range(1,5):
        trace(depth)
    test_layers()
    powers()
    for k,v in sorted(counts.items()):
        print(k, v)
