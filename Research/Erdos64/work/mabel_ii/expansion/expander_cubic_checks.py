"""Checks of the short marker propagation and the joint arm bill."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx


def pair(a,b):
    return tuple(sorted((a,b)))


def cycle_edges(row):
    return {pair(u,v) for u,v in zip(row,row[1:]+row[:1])}


def circle(es):
    current=nx.Graph()
    current.add_edges_from(sorted(es))
    assert len(es)>=3 and nx.is_connected(current)
    assert all(d==2 for _,d in current.degree)
    return current


def update(C,D,target,marker):
    old=circle(C)
    circle(D)
    assert C & D and target in D and marker in C
    if target in C:
        return C
    new=nx.Graph()
    new.add_edges_from(D)
    a,b=target
    new.remove_edge(a,b)
    trail=nx.shortest_path(new,a,b)
    i=next(i for i,v in enumerate(trail) if v in old)
    j=next(i for i,v in enumerate(trail[::-1]) if v in old)
    z=trail[i]
    w=trail[-1-j]
    assert z!=w
    extra={target}
    extra.update(pair(x,y) for x,y in zip(trail[:i],trail[1:i+1]))
    if j:
        extra.update(pair(x,y) for x,y in zip(trail[-1-j:-1],trail[-j:]))
    old.remove_edge(*marker)
    gone=nx.shortest_path(old,z,w)
    value=(C-{pair(x,y) for x,y in zip(gone,gone[1:])})|extra
    circle(value)
    assert {target,marker}<=value and len(value)<=len(C)+len(D)-2
    return value


def marker_check():
    out=Counter()
    for G in nx.graph_atlas_g():
        if not (3<=len(G)<=6 and nx.is_connected(G)):
            continue
        generators=[cycle_edges(row) for row in nx.cycle_basis(G,root=0)]
        for L in (2,3):
            for terminals in combinations(sorted(G),L):
                hub=-1
                all_core=set()
                for a,b in combinations(terminals,2):
                    for path in nx.all_simple_paths(G,a,b):
                        all_core.update(pair(x,y) for x,y in zip(path,path[1:]))
                gens=[D for D in generators if D<=all_core]
                first=terminals[0]
                tree=nx.bfs_tree(G,first)
                starts=set()
                for y in terminals[1:]:
                    path=nx.shortest_path(tree,first,y)
                    starts.update(pair(x,v) for x,v in zip(path,path[1:]))
                initial=starts|{(hub,y) for y in terminals}
                J=nx.Graph()
                J.add_edges_from(initial)
                assert nx.is_biconnected(J)
                marker=(hub,first)
                other=terminals[1]
                seed=cycle_edges([hub]+nx.shortest_path(tree,first,other))
                alternatives=[cycle_edges([hub]+nx.shortest_path(tree,first,y))
                              for y in terminals[1:]]
                witness={edge:next(C for C in alternatives if edge in C)
                         for edge in starts}
                used=set(starts)
                while used!=all_core:
                    vertices={v for e in used for v in e}
                    boundary={x for edge in all_core-used for x in edge if x in vertices}
                    new={}
                    for row in gens:
                        if not row & used:
                            continue
                        via=min(row & used)
                        for target in sorted(row-used):
                            new[target]=update(witness[via],row,target,marker)
                            out["short moves"]+=1
                    assert boundary and new and 2*len(new)>=len(boundary)
                    assert boundary<={x for edge in new for x in edge}
                    witness.update(new)
                    used.update(new)
                    out["layers"]+=1
                assert set(witness)==all_core
                out["rooted tests"]+=1
    print("Short markers",dict(out))


def simultaneous():
    out=Counter()
    rng=Random(8460124)
    # Contracted neighborhoods form distinguished sites of a tree.
    for n in range(10,41):
        for _ in range(25):
            tree=nx.random_labeled_tree(n,seed=rng)
            roots=set(rng.sample(sorted(tree),rng.randrange(2,n)))
            touched=0
            for v in roots:
                parts=nx.connected_components(nx.restricted_view(tree,[v],[]))
                touched+=sum(bool(c&roots) for c in parts)
            assert touched<=2*len(roots)-2
            out["tree charges"]+=1
            H=nx.MultiGraph()
            H.add_nodes_from(roots)
            for i in range(n,2*n):
                for _ in range(rng.randint(2,4)):
                    H.add_edge(i,rng.choice(sorted(roots)))
            bridge=list(nx.bridges(H))
            assert len(bridge)<=2*len(roots)
            out["component graphs"]+=1
            out["actual bridges"]+=len(bridge)
    print("Joint incidence payments",dict(out))


def scales():
    for j in range(1,401):
        delta=F(j,1600)
        e=(delta/4)**2/100000
        q=1+1/(1-delta)
        Q=1/(F(1,2)-e)
        middle=(q+Q)/2
        assert 2<Q<middle<q
        assert middle/q<1
        assert 1+Q>3+4*e
    print("Power margins",400)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    marker_check()
    simultaneous()
    scales()
