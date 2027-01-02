"""Finite controls of simultaneous contact demands and strip isolation."""

from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def partition(H):
    components = list(nx.connected_components(H))
    return {x:i for i,U in enumerate(components) for x in U}, components


def rooted_forests(X, B, paths, count):
    H = X.subgraph(set(X)-B)
    owner, parts = partition(H)
    old = {frozenset(e) for P in paths for e in zip(P,P[1:])}
    selected = {owner[P[0]] for P in paths}
    total, classes, kept, extra = 0, 0, set(), set()
    for i in selected:
        U = parts[i]
        out, outside = partition(X.subgraph(set(X)-U))
        classes += len(outside)
        list_i = [P for P in paths if owner[P[0]] == i]
        anchors = {x for P in list_i for x in (P[0],P[-1])}
        G = nx.Graph()
        for P in list_i:
            assert P[0] in U and P[-1] in U
            # Record runs outside U as one exterior class. Between two
            # records store only the real inside portion and its two feet.
            R = []
            for j,x in enumerate(P):
                if x in anchors:
                    R.append((("terminal",x),j,j))
                elif x not in U:
                    c = ("outside",out[x])
                    if R and R[-1][0] == c and R[-1][2]+1 == j:
                        R[-1] = c,R[-1][1],j
                    else:
                        R.append((c,j,j))
            for (u,_,s),(v,t,_) in zip(R, R[1:]):
                if u == v:
                    count["suppressed"] += 1
                    continue
                Q = P[s+(u[0]=="outside"):t+(v[0]=="terminal")]
                assert Q and set(Q) <= U
                ends = {}
                if u[0] == "outside":
                    assert P[s] in B and X.has_edge(P[s],Q[0])
                    ends[u] = (Q[0],P[s])
                if v[0] == "outside":
                    assert P[t] in B and X.has_edge(P[t],Q[-1])
                    ends[v] = (Q[-1],P[t])
                G.add_edge(u,v,route=Q,ends=ends)
        T = nx.minimum_spanning_tree(G)
        J = nx.Graph()
        J.add_nodes_from(anchors)
        for u,v,d in T.edges(data=True):
            Q = d["route"]
            nx.add_path(J,Q)
            kept.update(frozenset(e) for e in zip(Q,Q[1:]))
        for w in T:
            if w[0] != "outside":
                continue
            feet = [T[w][v]["ends"][w] for v in T[w]]
            for (x,a),(y,b) in zip(feet,feet[1:]):
                assert a in B and b in B and out[a]==out[b]
                Q = nx.shortest_path(H,x,y)
                assert set(Q) <= U
                nx.add_path(J,Q)
                extra.update(frozenset(e) for e in zip(Q,Q[1:]))
                total += 1
        for P in list_i:
            assert nx.has_path(J,P[0],P[-1])
            count["served"] += 1
        count["outside"] += len(outside)
    h = len({x for P in paths for x in (P[0],P[-1])})
    assert classes <= len(B)+len(selected)-1
    assert total <= 4*h+2*len(B)
    assert kept <= old
    count["requests"] += total
    count["repaired edges"] += len(extra-kept)
    count["old visits"] += sum(len(B.intersection(P)) for P in paths)


def blocks(X, B, requests, count):
    tree = nx.Graph()
    pieces = list(nx.biconnected_components(X))
    for i,K in enumerate(pieces):
        tree.add_edges_from((("block",i),x) for x in K)
    retained = set(B)
    visits = {}
    after = X.subgraph(set(X)-B)
    for x,y in requests:
        route = nx.shortest_path(tree,x,y)
        retained.update((x,y))
        d0, d1 = 0,0
        for a,c,b in zip(route[::2],route[1::2],route[2::2]):
            K = pieces[c[1]]
            assert a in K-B and b in K-B
            H = X.subgraph(K)
            d0 += nx.shortest_path_length(H,a,b)
            d1 += nx.shortest_path_length(H.subgraph(K-B),a,b)
            if B.intersection(K):
                visits.setdefault(c,[]).append((a,b))
        assert d0 == nx.shortest_path_length(X,x,y)
        assert d1 == nx.shortest_path_length(after,x,y)
        count["blocks"] += (len(route)-1)//2
    for c,P in visits.items():
        H = X.subgraph(pieces[c[1]]-B)
        assert all(not nx.has_path(H,a,b) for (a,_),(b,_) in combinations(P,2))
    assert sum(map(len,visits.values())) <= 4*len(retained)
    count["visits"] += sum(map(len,visits.values()))


def atlas():
    rng, C = Random(68886), Counter()
    for X in nx.graph_atlas_g():
        if len(X)<4 or not nx.is_connected(X):
            continue
        for _ in range(2):
            B = set(rng.sample(sorted(X),rng.randint(1,len(X)-2)))
            groups = list(nx.connected_components(X.subgraph(set(X)-B)))
            requests = []
            paths = []
            for U in groups:
                if len(U)<2:
                    continue
                pairs = list(combinations(sorted(U),2))
                requests.append(rng.choice(pairs))
                for x,y in rng.sample(pairs,min(5,len(pairs))):
                    # Give some preference to routes making different visits
                    # to deleted sites. The support claim allows any old F.
                    P = max(nx.all_simple_paths(X,x,y), key=lambda P:len(B.intersection(P)))
                    paths.append(P)
            if not requests:
                continue
            blocks(X,B,requests,C)
            if nx.is_biconnected(X):
                rooted_forests(X,B,paths,C)
    assert C["suppressed"] and C["repaired edges"]
    print("Actual block paths", C["blocks"], "visits", C["visits"], "with deletions")
    print("Shared incidence repair", C["served"], "pairs", C["old visits"], "old label visits",
          C["requests"], "demands", C["suppressed"], "omitted loops")


def strips():
    C = Counter()
    for width in (120,144,192,240):
        for count in (3,4,6,8):
            r = width//8
            n = (width+1)*count
            X = nx.path_graph(n)
            pairs = []
            base = [i*(width+1) for i in range(count)]
            for i,a in enumerate(base):
                x, y = a+width//3, a+2*width//3
                pairs.append((x,y))
                if i:
                    nx.add_path(X,[x,("hub",i),y])
            # One old geodesic through two other strips, joining two
            # different retained middles after we restore the geodesic.
            x,y = pairs[0]
            u,v = base[1]+width-r,base[2]+r
            nx.add_path(X,[x,("left",0),u])
            nx.add_path(X,[v,("right",0),y])
            nx.add_path(X,[0,("end",0),n-1])
            assert nx.is_biconnected(X)
            B = set(X)-set(range(n))
            H = X.subgraph(B | {a+j for a in base for j in range(r,width-r+1)}).copy()
            all_sites = set()
            for x,y in pairs:
                Q = nx.shortest_path(X,x,y)
                nx.add_path(H,Q)
                all_sites.update(Q)
                assert len(Q)-1 < y-x
            assert nx.has_path(H.subgraph(set(H)-B),u,v)
            Z = set()
            for a in base:
                for I in (range(a,a+r),range(a+width-r+1,a+width+1)):
                    j = min(I,key=lambda x:int(x in all_sites))
                    if j in all_sites:
                        Z.add(j)
            assert Z and len(Z)*r <= len(all_sites)
            repaired = H.subgraph(set(H)-(B|Z))
            for x,y in pairs:
                assert nx.shortest_path_length(repaired,x,y) == y-x
                C["distances"] += 1
            for P,Q in combinations(pairs,2):
                assert not nx.has_path(repaired,P[0],Q[0])
                C["separated"] += 1
            C["interference"] += 1
    print("Extra cuts", C["interference"], "overlaps", C["distances"],
          "retained distances", C["separated"], "separated pairs")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    atlas()
    strips()
