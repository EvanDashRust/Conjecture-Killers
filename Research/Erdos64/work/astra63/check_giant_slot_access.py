"""Finite geometry controls for deep_stem_cut.md and giant_slot_access.md.
Requires NetworkX. No incidence, order-minimum or dyadic claims about test graphs.
"""
from itertools import combinations, product
from random import Random
import networkx as nx


def three(g):
    if len(g) < 4 or min(dict(g.degree()).values()) < 3:
        return False
    for a,b in combinations(g, 2):
        if not nx.is_connected(g.subgraph(set(g)-{a,b})):
            return False
    return True


def cut_completions():
    # A triangle between the three outer sites maximizes outside connectivity.
    tally = [0,0]
    for w in nx.graph_atlas_g():
        n = len(w)
        if n < 2 or n > 5 or not nx.is_connected(w):
            continue
        for mult in (1,2):
            for x_neighbors in combinations(w, mult):
                for y_tip,z_tip in combinations(w, 2):
                    x,y,z = n,n+1,n+2
                    f = w.copy()
                    f.add_edges_from([(x,y),(x,z),(y,z),(y,y_tip),(z,z_tip)])
                    f.add_edges_from((x,u) for u in x_neighbors)
                    if not three(f):
                        continue
                    c = w.copy()
                    if mult == 1:
                        assert len({x_neighbors[0],y_tip,z_tip})==3
                        c.add_edge(y,x_neighbors[0])
                    else:
                        c.add_edge(y,x)
                        c.add_edges_from((x,u) for u in x_neighbors)
                    c.add_edges_from([(y,y_tip),(y,z_tip)])
                    assert three(c)
                    tally[mult-1] += 1
    return tally


def fan_approaches():
    attempts=0
    for k in (12,15,21):
        # Extended caterpillar uses w_i as the private 3-contact singleton.
        for thin in (True, False):
            f = nx.Graph()
            h,y,z,s,t = range(-5,0)
            f.add_edges_from(combinations((h,y,z,s,t),2))
            f.add_edges_from((i,i+1) for i in range(k-1))
            f.add_edges_from([(h,0),(h,k-1)])
            for i in range(k):
                f.add_edges_from([(i,k+i),(k+i,y),(k+i,z)])
            if not thin:
                f.add_edge(z,k//2)
            assert three(f)
            ext = f.subgraph(set(f)-set(range(k,2*k))-{y,h})
            assert nx.has_path(ext,s,0) == (not thin)
            for i,j in combinations(range(k),2):
                g = f.copy()
                g.remove_nodes_from((y,k+i,k+j))
                a,b = -6,-7
                g.add_edges_from([(a,s),(a,t),(b,i),(b,j)])
                paths = list(nx.node_disjoint_paths(g,a,b,cutoff=2))
                # In this fixture every pair is feasible, stronger than
                # existence on this particular example.
                assert len(paths)==2
                assert set(paths[0][1:-1]).isdisjoint(paths[1][1:-1])
                attempts+=1
    return attempts


def least_cut(g, a, b=None):
    # Tiny brute force vertex cuts allow deletion of terminal sites.
    # For b=None cut between every pair of distinct surviving A sites.
    relevant=set(g)
    for size in range(len(a)+1):
        for subset in combinations(relevant,size):
            ok=True
            for c in nx.connected_components(g.subgraph(relevant-set(subset))):
                if (len(c&a)>=2 if b is None else (c&a and c&b)):
                    ok=False
                    break
            if ok:
                return set(subset)
    raise AssertionError("should have found cut")


def deep_trial(rng):
    n=12
    graph=nx.path_graph(n)
    base=set(graph)
    stems=[]
    d=3
    m=6
    loose=rng.randint(1,3)
    for i,r in enumerate(rng.sample(range(n),m)):
        stem=[r]+list(range(n+12*i,n+12*i+rng.randint(6,11)))
        graph.add_edges_from(zip(stem,stem[1:]))
        if rng.random()<.5:
            graph.add_edge(*rng.sample(stem,2))
        stems.append(stem)
    # Contacts through several free vertices or directly between stems.
    for j in range(loose):
        a,b=rng.sample(range(m),2)
        aux=n+12*m+j
        graph.add_edge(aux,rng.choice(stems[a][1:]))
        graph.add_edge(aux,rng.choice(stems[b][1:]))
        if rng.random()<.35:
            graph.add_edge(aux,rng.choice(stems[a][1:]))
    for _ in range(rng.randint(0,2)):
        a,b=rng.sample(range(m),2)
        graph.add_edge(rng.choice(stems[a]),rng.choice(stems[b]))
    if rng.random()<.5:
        graph.add_edge(rng.choice(stems[0]),rng.randrange(n))
    # Enforce local shortestness of each individual stem.
    change=True
    while change:
        change=False
        for i,path in enumerate(stems):
            occupied=set().union(*(set(p) for j,p in enumerate(stems) if j!=i))
            f=graph.subgraph((set(graph)-base-occupied)|{path[0]})
            new=nx.shortest_path(f,path[0],path[-1])
            if len(new)<len(path):
                stems[i]=new
                change=True
    outside=set(graph)-base-set().union(*(set(p) for p in stems))
    deep={i:set(p[d:]) for i,p in enumerate(stems) if len(p)>d}
    shallow={i:set(p[:d]) for i,p in enumerate(stems)}
    outside_graph=graph.subgraph(outside).copy()
    aux=outside_graph.copy()
    sources={-1-i for i in deep}
    aux.add_nodes_from(sources)
    for i,di in deep.items():
        for u in di:
            for v in graph[u]:
                if v in outside:
                    aux.add_edge(-1-i,v)
                for j,dj in deep.items():
                    if i!=j and v in dj:
                        aux.add_edge(-1-i,-1-j)
    cut=least_cut(aux,sources)
    Z=cut-sources
    bad={-1-v for v in cut&sources}
    # Maximum matching on remaining source labels versus shallow labels.
    match=nx.Graph()
    for i,di in deep.items():
        if i in bad:
            continue
        for j,sj in shallow.items():
            if j==i or j in bad:
                continue
            # Test one connector, never use a further site of Q.
            if any((set(graph[u]) & sj) for u in di):
                match.add_edge(i,j)
            for comp in nx.connected_components(outside_graph.subgraph(outside-Z)):
                adj=set().union(*(set(graph[u]) for u in comp))
                if adj&di and adj&sj:
                    match.add_edge(i,j)
    for u,v in nx.maximal_matching(match):
        bad.update((u,v))
    # Remaining exceptional sinks.
    active=set(deep)-bad
    sinks=(base-{p[0] for i,p in enumerate(stems) if i not in bad})
    sinks.update(*(set(stems[i]) for i in bad))
    b=nx.Graph()
    b.add_nodes_from(sinks)
    s={-1-i for i in active}
    b.add_nodes_from(s)
    for i in active:
        for u in deep[i]:
            for v in graph[u]:
                if v in sinks or v in (outside-Z):
                    b.add_edge(-1-i,v)
    b.add_edges_from(outside_graph.subgraph(outside-Z).edges())
    for v in sinks:
        for u in graph[v]:
            if u in outside-Z:
                b.add_edge(v,u)
    # Source-to-sink cuts in the auxiliary graph, using split vertices.
    start,end=-100,-101
    b.add_nodes_from((start,end))
    b.add_edges_from((start,v) for v in s)
    b.add_edges_from((v,end) for v in sinks)
    cut=set(nx.minimum_node_cut(b,start,end))
    bad.update(-1-v for v in cut&s)
    Z.update(cut-s)
    surviving=set(range(m))-bad
    for i in surviving:
        assert not (Z&set(stems[i]))
        dist=nx.single_source_shortest_path_length(graph.subgraph(set(graph)-Z),stems[i][-1])
        assert min(dist[v] for v in base if v in dist)>=len(stems[i])-1-d
    return len(surviving),len(Z)


if __name__ == "__main__":
    print("three-contact completions (single, repeated):",cut_completions())
    print("two-arm access fixture pairs:",fan_approaches())
    rng=Random(24211)
    trials=[deep_trial(rng) for _ in range(300)]
    print("stem cut trials:",len(trials),"surviving indices:",sum(v for v,k in trials),
          "actual cut sites:",sum(k for v,k in trials))
    print("PASS: logical controls only")
