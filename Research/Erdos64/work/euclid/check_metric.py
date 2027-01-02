"""Finite checks of the remote block argument, independent of price constants."""
import itertools as it
import json
from collections import Counter
import networkx as nx


def first_block(g, y, a):
    blocks = list(nx.biconnected_components(g))
    tree = nx.Graph()
    for i, bl in enumerate(blocks):
        tree.add_edges_from((("B", i), ("V", x)) for x in bl)
    t = nx.shortest_path(tree, ("V",y), ("V",a))
    return blocks[t[1][1]], t[2][1]


def cut(G, interior, section, feet):
    for size in range(len(interior)+1):
        for t in it.combinations(sorted(interior),size):
            H = G.subgraph(interior-set(t))
            if all(not (c.intersection(section) and c.intersection(feet))
                   for c in nx.connected_components(H)):
                return set(t)
    assert False


def check_ear(g, p, interior, y, ear, counts, extras=()):
    # g has an ordinary DFS subtree and an ancestor path p. Optional extra
    # exterior sites simulate contacts on the second short exterior path.
    contact = set(p) | set(extras)
    assert set(nx.node_boundary(g, interior)) <= contact
    local = g.subgraph(interior | contact).copy()
    local.remove_edges_from(list(local.subgraph(contact).edges()))
    vals = nx.multi_source_dijkstra_path_length(local,contact,weight=None)
    d = vals[y]
    feet = set(nx.node_boundary(local, contact))
    pos = ear.index(y)
    for h in range(1, d):
        x = max(i for i in range(pos) if vals[ear[i]] == h)
        z = min(i for i in range(pos+1,len(ear)) if vals[ear[i]] == h)
        section = ear[x:z+1]
        assert all(vals[w]>=h for w in section)
        keep = set(section)
        sep = cut(g,interior,keep,feet)
        rem = local.subgraph(interior-sep)
        for comp in nx.connected_components(rem):
            if comp & keep:
                keep |= comp
        base = nx.node_connected_component(local.subgraph(keep|sep), y)
        def tails(x):
            return [q for u in sorted(contact) if nx.has_path(local,x,u)
                    for q in nx.all_shortest_paths(local,x,u) if len(q)-1 == h]
        for left,right in it.product(tails(section[0]), tails(section[-1])):
            a,b=left[-1],right[-1]
            if b in p and (a not in p or p.index(b)<p.index(a)):
                a,b=b,a
            sites = base | set(left[:-1]) | set(right[:-1])
            H = local.subgraph(sites).copy()
            H.add_edge(*left[-2:])
            H.add_edge(*right[-2:])
            assert nx.is_connected(H)
            for v in base - sep:
                assert set(g[v]) <= set(H[v])
            bl,w = first_block(H,y,a)
            for t in nx.all_simple_paths(H,y,a):
                if a in p:
                    test = t + p[:p.index(a)][::-1]
                    assert len(test)==len(set(test)) and nx.is_simple_path(g,test)
                else:
                    assert not contact.intersection(t[1:-1])
            counts["trials"] += 1
            counts["coincident"] += a==b
            counts["reconnected"] += bool(set(left[:-1]) & set(right[:-1]))
            counts["second_exterior"] += a in extras or b in extras
            u = nx.shortest_path_length(H,y,w)
            if u+h<d:
                counts["short_first_block"] += 1
                assert w != a and w != b
                T = H.copy()
                T.remove_node(w)
                assert a!=b and not nx.has_path(T,y,a)
                assert nx.has_path(T,y,b) and not nx.has_path(T,a,b)
                assert nx.shortest_path_length(H,a,b) >= d-u
                assert H.degree(a)==H.degree(b)==1
            else:
                counts["first_block_pays"] += 1
                assert nx.shortest_path_length(H.subgraph(bl),y,w)==u


def main():
    counts = Counter()
    for B in nx.graph_atlas_g():
        if len(B)<4 or not nx.is_biconnected(B):
            continue
        for root in B:
            t = nx.dfs_tree(B,root)
            for top in B:
                p=nx.shortest_path(t,root,top)[:-1]
                if len(p)<2:
                    continue
                ordinary = nx.descendants(t,top)|{top}
                assert set(nx.node_boundary(B,ordinary))<=set(p)
                t0 = set(nx.node_boundary(B,ordinary))
                for y in sorted(ordinary):
                    if t0.intersection(B[y]):
                        continue
                    # Use all true two-sided fan paths, retaining one only.
                    ear = next((p0 for a,b in it.combinations(sorted(t0),2)
                                for p0 in nx.all_simple_paths(B.subgraph(ordinary|{a,b}),a,b)
                                if y in p0), None)
                    assert ear
                    if counts["eligible"]%23==0:
                        check_ear(B,p,ordinary,y,ear,counts)
                    counts["eligible"] += 1
    # Two long rails and early reconnections. Include contacts to a second
    # exterior path that can be reached from either of the first two rails.
    for size in range(4,11):
        for x in range(1,3):
            g = nx.cycle_graph(2*size+1)
            root = [0,2*size]
            ear = list(range(2*size+1))
            S = set(ear[1:-1])
            check_ear(g,root,S,size,ear,counts)
            z,w = -1,-2
            g.add_edge(z,w)
            g.add_edges_from([(x,z),(2*size-x,z)])
            check_ear(g,root,S,size,ear,counts,{z,w})
            g.add_node(-3)
            g.add_edges_from([(x+1,-3),(2*size-x-1,-3),(-3,w)])
            check_ear(g,root,S|{-3},size,ear,counts,{z,w})
    for term in ("short_first_block","first_block_pays","coincident","reconnected","second_exterior"):
        assert counts[term]
    print("early reconnection",json.dumps(counts,sort_keys=True))


if __name__=="__main__":
    main()
