"""Finite tests with mixed old and new physical through parts.

The old 3-connected graph has two extra common contacts. Removing these
and losing selected cheap transits leaves a genuinely different system of
physical link minima. No dyadic or minimum-order test is needed in the
projection and privacy assertions being checked.
"""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def key(a,b):
    return frozenset((a,b))


def build_trial(base,rng,counts):
    old=nx.Graph()
    regions={}
    for i,(a,b) in enumerate(base.edges):
        m=rng.randrange(2,5)
        centers=[(i,j) for j in range(m)]
        local=nx.Graph()
        nx.add_path(local,[a,*centers,b])
        if i%2:
            nx.add_path(local,[a,(i,-1),centers[-1]])
        if i%3==0:
            local.add_edge(centers[0],b)
        for j,w in enumerate(centers):
            if rng.getrandbits(1):
                nx.add_path(local,[w,(i,j,1),(i,j,2)])
        old=nx.compose(old,local)
        regions[key(a,b)]=local
    common=('hub',0)
    second=('hub',1)
    for z in (common,second):
        old.add_edges_from((v,z) for v in list(old))
    assert nx.node_connectivity(old)>=3
    original=set(old)-{common,second}
    assert nx.is_connected(old.subgraph(original))
    # Each old edge is represented by two true alternatives; open sets
    # are private at every execution. A whole new link can retain only
    # the dearer option in some of the old expansions.
    passages={}
    keep={}
    omitted=set()
    for i,(x,y) in enumerate(old.edges):
        d=rng.randrange(1,4)
        options=[[x,*[('private',i,k,j) for j in range(n-1)],y]
                 for k,n in enumerate((d,d+3))]
        passages[key(x,y)]=options
        keep[key(x,y)]=int(d>1 and rng.random()<0.6)
        if keep[key(x,y)]:
            omitted.update(options[0][1:-1])
    old_routes={}
    new_routes={}
    old_sites={}
    new_sites={}
    def realize(route,after):
        path=[route[0]]
        for x,y in zip(route,route[1:]):
            e=key(x,y)
            segment=passages[e][keep[e] if after else 0]
            if segment[0]!=x:
                segment=segment[::-1]
            assert segment[0]==x and segment[-1]==y
            path.extend(segment[1:])
        return path
    for e,local in regions.items():
        a,b=tuple(e)
        old_graph=nx.Graph()
        new_graph=nx.Graph()
        for x,y in local.edges:
            k=key(x,y)
            for i,option in enumerate(passages[k]):
                nx.add_path(old_graph,option)
                if not (i==0 and keep[k]):
                    nx.add_path(new_graph,option)
        assert set(new_graph)<=set(old_graph)
        assert not set(new_graph)&omitted
        # Independent choice among projected anchor routes.
        simple=list(nx.all_simple_paths(local,a,b))
        old_projection=min(simple,key=lambda r:len(realize(r,False)))
        current_projection=min(simple,key=lambda r:len(realize(r,True)))
        old_routes[e]=realize(old_projection,False)
        new_routes[e]=realize(current_projection,True)
        dnew=nx.shortest_path_length(new_graph,a,b)
        assert len(new_routes[e])-1==dnew
        assert len(old_routes[e])-1==nx.shortest_path_length(old_graph,a,b)<=dnew
        counts["new minimum dearer"]+=len(old_routes[e])<len(new_routes[e])
        counts["route changes"]+=old_projection!=current_projection
        old_sites[e]=set(old_graph)
        new_sites[e]=set(new_graph)
        # A contact at any internal old anchor can be entered from an
        # internal station of some old projected through path.
        for x in set(local)-{a,b}:
            valid=False
            for r in simple:
                if x in r[1:-1]:
                    valid=True
                    break
                for j in r[1:-1]:
                    part=local.subgraph((set(local)-set(r))|{j})
                    if x in part and nx.has_path(part,x,j):
                        valid=True
                        break
                if valid:
                    break
            assert valid
            counts["covered old anchors"]+=1
    for e,f in combinations(regions,2):
        assert old_sites[e]&new_sites[f]==e&f
        assert old_sites[f]&new_sites[e]==e&f
        counts["mixed pairs"]+=2
    # Each original whole circuit keeps simplicity under every red-vs-blue
    # pattern along it. Verify by actual expansion, including all open sites.
    for circle in nx.simple_cycles(base):
        edges=list(zip(circle,circle[1:]+circle[:1]))
        for mask in range(1<<len(circle)):
            path=[circle[0]]
            all_sites=set()
            for j,(x,y) in enumerate(edges):
                e=key(x,y)
                use_new=bool(mask & (1<<j))
                part=(new_routes if use_new else old_routes)[e]
                if part[0]!=x:
                    part=part[::-1]
                assert part[0]==path[-1] and part[-1]==y
                interior=(new_sites if use_new else old_sites)[e]-e
                assert not (interior & all_sites)
                all_sites.update(interior)
                path.extend(part[1:])
            assert path[0]==path[-1] and len(set(path))==len(path)-1
            counts["full circuit lifts"]+=1
    counts["fixtures"]+=1


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng=Random(2638166)
    counts=Counter()
    for i in range(30):
        build_trial(nx.wheel_graph(4+i%3),rng,counts)
    print("Old and new transits",dict(counts))
