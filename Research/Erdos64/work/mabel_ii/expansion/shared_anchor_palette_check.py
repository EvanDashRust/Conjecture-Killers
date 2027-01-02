"""Run python -B shared_anchor_palette_check.py with NetworkX."""
from itertools import combinations, product
from random import Random
import networkx as nx

rng = Random(247037)


def samples():
    for _ in range(650):
        G = nx.Graph()
        G.add_nodes_from(range(11))
        for e in combinations(range(11), 2):
            if rng.randrange(5) == 0:
                G.add_edge(*e)
        U = set(range(7))
        Y = set(range(7,11))
        G.add_edges_from([(0,1),(1,2),(0,7),(2,10)])
        yield G,U,Y


def cover():
    covers = starts = fans = checked = 0
    for ix,(G,U,Y) in enumerate(samples()):
        I = {0,1,2}
        Z = {6}
        H = nx.Graph()
        H.add_nodes_from(G)
        H.add_edges_from((x,y) for x in U for y in G[x] if y in Y)
        match = nx.bipartite.maximum_matching(H, top_nodes=U)
        B,C = U & set(match), Y & set(match)
        assert len(B) == len(C)
        assert all(p in B|C or q in B|C for p,q in H.edges)
        r = rng.randint(2, 6)
        if ix % 2:
            approaches = [set(p) for x,y in product(I,Y)
                          for p in nx.all_simple_paths(G,x,y,cutoff=r)
                          if set(p[1:-1]) <= U-I]
            cover = next(set(A) for l in range(len(I)+1)
                         for A in combinations(G,l)
                         if all(set(A)&p for p in approaches))
            assert len(cover) <= len(B)+len(C)
            B,C = U & cover,Y & cover
        covers += 1
        # Use all prefixes to form a common portal. Each portal must
        # either block one source or admit a fan within the prefix union.
        blocked = I & B
        Q = set()
        for q in B-I-Z:
            paths = [p for x in I for p in nx.all_simple_paths(G, x, q, cutoff=r)
                     if set(p[1:]) <= U-I-Z]
            if not paths:
                continue
            ref = paths[0]
            kept = [ref]
            for v in ref:
                bypass = next((p for p in paths if v not in p), None)
                if bypass:
                    kept.append(bypass)
            c = next(v for v in ref if all(v in p for p in kept))
            assert all(c in p for p in paths)
            if c in I:
                blocked.add(c)
                starts += 1
                continue
            Q.add(c)
            F = nx.Graph()
            for p in kept:
                nx.add_path(F,p)
            F.add_edges_from((-1,i) for i in I)
            a,b,*_ = nx.node_disjoint_paths(F, c, -1)
            assert (set(a)&set(b)) == {-1,c}
            assert len(a)+len(b)-4 <= r*(r+1)
            fans += 1
        assert len(blocked) <= 2*len(B) and len(Q)<=len(B)
        for x,y in product(I-blocked,Y):
            for p in nx.all_simple_paths(G,x,y,cutoff=r):
                if set(p[1:-1]) <= U-I-Z-Q:
                    assert y in C
                    checked += 1
    print("Crossing or approach covers",covers,"blocked starts",starts,
          "two-fans",fans,"actual label endings",checked)


def lifting():
    paths = choices = 0
    for G,U,Y in samples():
        A = {7,8}
        B = Y-A
        F = G.subgraph(U).copy()
        F.add_nodes_from(["L","R"])
        for s,T in (("L",A),("R",B)):
            F.add_edges_from((s,v) for v in U if set(G[v]) & T)
        for p in nx.all_simple_paths(F,"L","R"):
            for x,y in product(set(G[p[1]])&A,set(G[p[-2]])&B):
                q = [x]+p[1:-1]+[y]
                assert nx.is_simple_path(G,q)
                assert len(q)==len(p) and len(q)>=3
                assert x!=y and set(q[1:-1])<=U
                choices += 1
            paths += 1
    print("Formal paths",paths,"true lifted endpoint pairs",choices)


def reserves():
    # The primary and backup have distinct actual left labels. A switch
    # with both B tips used begins at the backup's label. The lift with
    # omitted B tips instead keeps the primary and the first label.
    count = 0
    for initial, alternate, end in product([0,1],[0,1],[40,41]):
        for a,b in product([0,1],repeat=2):
            ribs = [[3,70,71,30],[5,80,81,28]]
            if a:
                ribs[0].insert(2,72)
            if b:
                ribs[1].insert(2,82)
            old = [initial,2,*range(3,31),end]
            G = nx.Graph()
            nx.add_path(G,old)
            G.add_edge(alternate,7)
            for rib in ribs:
                nx.add_path(G,rib)
            used = [alternate,*range(7,28),*ribs[1][::-1],4,*ribs[0],end]
            G.add_edge(9,end)
            absent = [initial,2,*ribs[0],29,*ribs[1][::-1],6,7,8,9,end]
            for route,e in ((used,alternate),(absent,initial)):
                assert nx.is_simple_path(G,route)
                assert route[0] == e and route[-1] == end
                assert all(2<=x<=30 or x>=70 for x in route[1:-1])
                count += 1
    print("Two-label reserved switches",count)


if __name__ == "__main__":
    cover()
    lifting()
    reserves()
