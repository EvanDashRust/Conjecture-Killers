"""Controls for shared_label_connectivity and its two formal endpoints.

The small graph tests concern the graph-theoretic implications, without
assuming that a synthetic component satisfies the dyadic comparison.
"""
from collections import Counter
from itertools import combinations, product
from random import Random

import networkx as nx

from shared_mark_checks import cycle_ear


counts = Counter()
rng = Random(8131205)


def subsets(values, a, b):
    order = sorted(values)
    for i in range(a, min(b, len(order))+1):
        for x in combinations(order, i):
            yield set(x)


def bd(g, v):
    return set().union(*(set(g[x]) for x in v))-set(v)


def pads(g, t, j):
    h = g.copy()
    pad = set()
    for i in range(j, 0, -1):
        select = set()

        def walk(tree, v):
            size = 1+sum(walk(tree,w) for w in tree.successors(v))
            if size*i >= t:
                select.add(v)
                return 0
            return size

        for part in nx.connected_components(h):
            root = min(part)
            tree = nx.dfs_tree(h, source=root)
            walk(tree,root)
        assert len(select)*t <= i*len(h)
        pad.update(select)
        h.remove_nodes_from(select)
    for part in nx.connected_components(h):
        if len(part)>=t:
            pad.add(min(part))
    assert t*len(pad) <= (1+j*(j+1)//2)*len(g)
    return pad


def pad_checks(g, order):
    # Every candidate shore is a component after deleting its boundary.
    targets = []
    for s in subsets(g,0,order):
        targets.extend(nx.connected_components(g.subgraph(set(g)-s)))
    for t in range(1,len(g)+1):
        pad = pads(g,t,order)
        for w in targets:
            if len(w)>=t:
                assert pad&w
                counts["padded_targets"] += 1
        counts["common_padding_rounds"] += 1


def torso_check(h, x, y, U, S, M, t):
    D = cycle_ear(h,x,y,S)
    # Enumerate the compressible sets directly by their two actual poles.
    avail = set(h) - S - set(h[x]) - set(h[y])
    sets = set()
    for pair in combinations(h, 2):
        for z in nx.connected_components(h.subgraph(set(h)-set(pair))):
            if z<=avail:
                assert bd(h,z)==set(pair)
                sets.add(frozenset(z))
    maximal = [p for p in sets if not any(p<q for q in sets)]
    B = max([0]+[len(p) for p in maximal])
    L = h.copy()
    for p in maximal:
        a,b = sorted(bd(h,p))
        L.remove_nodes_from(p)
        L.add_edge(a,b)
    counts["two_end_compressions"] += len(maximal)
    blocks = list(map(set,nx.biconnected_components(h.subgraph(U))))
    for block in blocks:
        for part in nx.connected_components(h.subgraph(block-D)):
            if len(part & set(L)) < 2:
                continue
            for cut in subsets(L,0,2):
                K = L.subgraph(set(L)-cut)
                together = part & set(K)
                if len(together)>=2:
                    assert together <= nx.node_connected_component(K,min(together))
                    counts["two_end_connectivity"] += 1
    for p in nx.simple_cycles(h):
        assert len(set(p)&M) <= 2*t
        counts["formal_cycle_bounds"] += 1
    f = h.subgraph(U-D)
    for a,b in combinations(f,2):
        for p in nx.all_simple_paths(f,a,b):
            assert len(set(p)&M) <= 2*(5*t+4*B+3)+2*t
            # Verify the middle extension directly by actual first-hit arcs.
            used=[]
            for i,(u,v) in enumerate(zip(p,p[1:])):
                j=next(index for index,bl in enumerate(blocks) if {u,v}<=bl)
                if not used or used[-1][0]!=j:
                    used.append((j,i))
            if len(used)<3:
                continue
            first = used[1][1]
            end = used[-1][1]
            c,d = p[first],p[end]
            arms=[]
            for joint,external in ((c,p[0]),(d,p[-1])):
                K = h.subgraph(U-{joint})
                side=nx.node_connected_component(K,external)
                assert side & bd(h,{x,y})
                assert not side&set(p[first:end+1])
                arms.append(side)
            assert arms[0].isdisjoint(arms[1])
            counts["two_end_middle_extensions"]+=1


def label_cut(g, W, red, blue):
    vertices = W | red | blue
    assert red and blue and not red & blue
    x,y=max(g)+1,max(g)+2
    h=g.subgraph(W).copy()
    h.add_edge(x,y)
    names={}
    for v in W:
        for z,lab in ((x,red),(y,blue)):
            used=set(g[v])&lab
            if used:
                h.add_edge(v,z)
                names[v,z]=used
                if len(used)>1:
                    counts["multiple_last_labels"]+=1
    real=set()
    for r,b in product(red,blue):
        real.update(tuple(p) for p in nx.all_simple_paths(g.subgraph(W|{r,b}),r,b)
                    if len(p)>=3)
    opened=set()
    for p in nx.all_simple_paths(h,x,y):
        if len(p)<3:
            continue
        for r,b in product(names[p[1],x],names[p[-2],y]):
            path=(r,*p[1:-1],b)
            assert nx.is_simple_path(g,path)
            opened.add(path)
    assert opened==real
    counts["opened_incidence_choices"]+=len(real)
    U=set().union(*(set(p[1:-1]) for p in real))
    assert U and nx.is_connected(g.subgraph(U))
    assert not (W-U)&bd(g,red|blue)
    for a in nx.connected_components(g.subgraph(W-U)):
        assert len(bd(g,a))==1 and bd(g,a)<=U
        counts["dropped_one_joint_branches"]+=1
    if nx.is_biconnected(g):
        assert U==W
    H=h.subgraph(U|{x,y}).copy()
    assert nx.is_biconnected(H)
    S={x,y}|{v for v in U if rng.randrange(7)==0}
    M={v for v in U-S if rng.getrandbits(1)}
    t=max(len(M&set(p)) for p in real)
    torso_check(H,x,y,U,S,M,t)
    counts["actual_bipartitions"]+=1


def test_groups(g):
    for _ in range(2):
        y=set(rng.sample(sorted(g),rng.randint(2,min(5,len(g)-1))))
        for W in nx.connected_components(g.subgraph(set(g)-y)):
            labels=bd(g,W)
            if len(labels)<2:
                continue
            order=sorted(labels)
            rng.shuffle(order)
            red=set(order[:rng.randint(1,len(order)-1)])
            label_cut(g,W,red,labels-red)


def synthetic():
    # Both terminal neighborhoods may be repeated. There can also be
    # bridges in the graph obtained after deleting both merged sites.
    for m in range(4,17):
        g=nx.path_graph(m)
        red={m,m+1}
        blue={m+2,m+3}
        g.add_edges_from((0,r) for r in red)
        g.add_edges_from((m-1,b) for b in blue)
        g.add_edge(1,m+2)
        label_cut(g,set(range(m)),red,blue)
        g.add_edges_from((i,i+2) for i in range(m-2))
        if m<=11:
            label_cut(g,set(range(m)),red,blue)
    for r in (5,6,7,8):
        g=nx.ladder_graph(r)
        red={2*r,2*r+1}
        blue={2*r+2,2*r+3}
        g.add_edges_from((0,v) for v in red)
        g.add_edges_from((r,v) for v in blue)
        label_cut(g,set(range(2*r)),red,blue)
    for n in (15,25,40):
        for _ in range(4):
            g=nx.gnp_random_graph(n,2/n,seed=rng)
            pad_checks(g,2)


if __name__=='__main__':
    assert __debug__
    for g in nx.graph_atlas_g():
        if len(g)<3:
            continue
        pad_checks(g,2)
        if nx.is_connected(g):
            test_groups(g)
    synthetic()
    for k in sorted(counts):
        print(k,counts[k])
    print("PASS. Physical incidences, common padding and two-terminal geometry only.")
