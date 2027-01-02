"""Finite geometry behind the equal-cost rank exit proof.

Run python -B expander_rank_exits_check.py with NetworkX. The graphs test a
metric assertion. They are not required to pass any dyadic comparison.
"""
from random import Random

import networkx as nx


def exact_thin(g, dist):
    # An alternative path avoiding all vertices of distance < k from p
    # exists iff the endpoints remain connected after excluding that ball.
    thin = 0
    for p in g:
        for k in range(1,max(dist[p].values())+1):
            rem = [u for u in g if dist[p][u] >= k]
            for part in nx.connected_components(g.subgraph(rem)):
                if any(dist[u][v] == dist[u][p]+dist[p][v]
                       for u in part for v in part if u != v):
                    thin = max(thin,k)
    return thin


def projection(g, dist, root):
    level = dist[root]
    image = {}
    for j in range(max(level.values())+1):
        rem = [u for u in g if level[u] >= j]
        for part in nx.connected_components(g.subgraph(rem)):
            members = [v for v in part if level[v]==j]
            for v in members:
                image[v] = min(members)
    tree = nx.Graph()
    tree.add_nodes_from(image.values())
    tree.add_edges_from((image[u],image[v]) for u,v in g.edges
                        if image[u]!=image[v])
    assert nx.is_tree(tree)
    return tree,image


def trees():
    rng = Random(7301)
    roots = central = direct = excursions = 0
    for g in nx.graph_atlas_g():
        if len(g) < 2 or not nx.is_connected(g):
            continue
        dist = dict(nx.all_pairs_shortest_path_length(g))
        T = exact_thin(g,dist)
        for o in g:
            tree,pi = projection(g,dist,o)
            roots += 1
            assert all(dist[x][y]<=4*T+2 for x in g for y in g if pi[x]==pi[y])
            u,v = rng.sample(list(g),2)
            other = nx.shortest_path(g,u,v)
            ret = {pi[x] for x in other}
            # Test the image of a walk via another site. Repetition is
            # permitted here since only tree membership is used.
            mid = rng.choice(list(g))
            walk = (nx.shortest_path(g,u,mid)[:-1]
                    + nx.shortest_path(g,mid,v))

            for i,x in enumerate(walk):
                central += 1
                if pi[x] in ret:
                    direct += 1
                    assert min(dist[x][y] for y in other) <= 4*T+2
                    continue
                excursions += 1
                left = next(y for y in reversed(walk[:i]) if pi[y] in ret)
                right = next(y for y in walk[i+1:] if pi[y] in ret)
                assert pi[left] == pi[right]
                assert dist[left][right] <= 4*T+2
    return roots, central, direct, excursions


def prices():
    full = extensions = subruns = 0
    for T in range(1,22):
        S = 4*T+2
        b = 8*(S+1)
        for D,L in ((2*S,16*(S+1)),(2*S+1,16*(S+1)+1),
                    (1000*(T+1),100000*(T+1))):
            assert 6*S < b and 6*S+3 < L
            assert b+3*S < L
            for e in {1,2,D//2,D-1,D}:
                for x in range(e+1):
                    extra = min(x,e-x)
                    for on_rail in (0,1):
                        assert S+extra <= D
                        if e==D and x*2==e and S==D//2:
                            assert S+extra==D
                            full += 1
                        if on_rail:
                            assert 6*S+3 < L
                        extensions += 1
            for H in range(1,26):
                for M in (100*(H+1)*L,100*(H+1)*L+2*L,
                          100*(H+1)*L+2*L+1,500*(H+1)*L):
                    q = (M//(2*L+1)+1)//2
                    k = (q+H-1)//H
                    assert 10*H*L*k >= M
                    assert 10*H*(k-1)*(2*L+2) >= M
                    subruns += 1
    return full, extensions, subruns


def crossing():
    # A high number of ranks with every spoke touching just the middle
    # of a D-edge crossing. The exit may need to follow half the crossing.
    # The two endpoints correspond to outer and inner positions of P.
    n = parts = 0
    for D in range(12,66):
        S = D//2
        l = 32*(S+1)+20
        rails = [[(r,i) for i in range(l)] for r in range(2)]
        outer,inner = (2,0),(2,D)
        P = [outer] + rails[0] + [inner] + rails[1][::-1]
        E = [(2,i) for i in range(D+1)]
        for side in (0,1):
            g = nx.Graph()
            nx.add_path(g,P)
            nx.add_path(g,E)
            g.add_edges_from(zip(*rails))
            hit = E[(D+side)//2]
            g.add_edges_from((x,hit) for x in rails[0])
            # Remove rail visits other than the selected start. All
            # surviving routes to the exterior have a half-price charge.
            for r in (l//2-3,l//2,l//2+3):
                start = rails[0][r]
                h = g.subgraph(set(E)|{start})
                p = min(nx.shortest_path_length(h,start,y)
                        for y in (outer,inner))
                assert p == 1+D//2 <= D
                parts += 1
            n += 1
    return n,parts


if __name__ == "__main__":
    print("tree roots, positions, direct, excursions",trees())
    print("tight price, extensions, subruns",prices())
    print("full-price fixtures and probes",crossing())
