"""Finite controls for universal returns, wave contacts and edge localization.

Run python -B expander_front_checks.py with NetworkX.
"""
from collections import Counter
from itertools import combinations, product
from random import Random

import networkx as nx


def fixed_starts():
    # After one vertex deletion the large central graph can miss whichever
    # pendant pair was unlucky. Separate target groups are essential.
    for n in range(7,26):
        J=nx.wheel_graph(n)
        full=J.copy()
        x,y=100,101
        full.add_edges_from([(x,102),(y,103)])
        paths=[]
        for i in range(n):
            a,b=200+2*i,201+2*i
            J.add_edges_from([(i,a),(i,b)])
            full.add_edges_from([(i,a),(i,b),(102,a),(103,b)])
            paths.append(([x,102,a],[y,103,b]))
        for j,pair in enumerate(paths):
            assert not set(pair[0])&set(pair[1])
            # A single such pair need not give the rank after a loss.
            cut=nx.restricted_view(J,[j],[])
            main=max(nx.connected_components(cut),key=len)
            assert not set(p[-1] for p in pair)&main
        network=J.copy()
        for pair in paths[:5]:
            for path in pair:
                nx.add_path(network,path)
        for lost in list(network):
            G0=nx.restricted_view(J,[lost],[])
            main=max(nx.connected_components(G0),key=len)
            assert len(set(J)-main)<=3
            assert any((lost not in route and route[-1] in main)
                       for pair in paths[:5] for route in pair)
        # Add two distinct unit gates and check the actual linkage.
        for j in range(2):
            for i in range(j,n,2):
                network.add_edge(i,400+j)
            network.add_edge(400+j,501)
        network.add_edges_from([(500,x),(500,y)])
        legs=list(nx.node_disjoint_paths(network,500,501,cutoff=2))
        assert len(legs)==2 and {p[1] for p in legs}=={x,y}
        assert {p[-2] for p in legs}=={400,401}
    print("Joint initial rank",19)


def extensions():
    # Grow a real block with disjoint private openings. Every two
    # different physical sites admit compatible legs to robust starts.
    out=Counter()
    wheel=nx.wheel_graph(9)
    wheel.remove_edges_from([(1,2),(5,6)])
    wheel.remove_node(0)
    assert sorted(map(len,nx.connected_components(wheel)))==[4,4]
    for n in (10,12,13):
        T=nx.wheel_graph(n-1)
        T.add_edges_from((n-1,v) for v in range(3,n-1))
        B=nx.Graph()
        origin={v:None for v in T}
        components={}
        nxt=n
        for i,(a,b) in enumerate(T.edges):
            piece=nx.Graph()
            if i%3==0:
                path=[a,nxt,b]
                nxt+=1
                nx.add_path(piece,path)
            elif i%3==1:
                nx.add_path(piece,[a,nxt,nxt+1,b])
                nx.add_path(piece,[a,nxt+2,nxt+3,b])
                nxt+=4
            else:
                nx.add_path(piece,[a,nxt,nxt+1,nxt+3,b])
                nx.add_path(piece,[nxt,nxt+2,nxt+3])
                nxt+=4
            for v in set(piece)-{a,b}:
                origin[v]=(a,b)
            components[(a,b)]=piece
            B=nx.compose(B,piece)
        assert nx.is_biconnected(B)
        feasible={}
        def orientations(hidden,starts):
            key=(frozenset(hidden),frozenset(starts))
            if key in feasible:
                return feasible[key]
            R=T.copy()
            R.remove_edges_from(hidden)
            if not nx.is_connected(R):
                feasible[key]=False
                return False
            # The mixed edge and vertex tests on the skeleton.
            tests=[(v,None) for v in T]+[(None,edge) for edge in R.edges]
            for v,edge in tests:
                H=R.copy()
                if v is not None:
                    H.remove_node(v)
                else:
                    H.remove_edge(*edge)
                if not any(2*len(c)>n and set(starts)&c
                           for c in nx.connected_components(H)):
                    feasible[key]=False
                    return False
            feasible[key]=True
            return True
        paths={}
        for v in B:
            e=origin[v]
            if e is None:
                paths[v]=[[v]]
            else:
                paths[v]=[p for dest in e for p in
                          nx.all_simple_paths(components[e],v,dest)
                          if not set(p[:-1])&set(T)]
        for a,b in combinations(B,2):
            hidden={e for e in (origin[a],origin[b]) if e}
            for left,right in product(paths[a],paths[b]):
                if not set(left).isdisjoint(right):
                    continue
                ends=(left[-1],right[-1])
                if not orientations(hidden,ends):
                    continue
                # Open alternatives have the same contacts on B.
                for lift in ([a,-5,b],[a,-3,-4,b]):
                    result=left[:0:-1]+lift+right[1:]
                    assert len(set(result))==len(result)
                    assert not set(result[1:-1])&set(T)
                out["pairs"]+=1
                out["same opening"]+=origin[a] is not None and origin[b]==origin[a]
                out["different openings"]+=len(hidden)==2
                break
            else:
                raise AssertionError((n,a,b))
    print("Physical anchor extensions",dict(out))


def waves():
    out=Counter()
    for G in nx.graph_atlas_g():
        if not (3<=len(G)<=6 and nx.is_biconnected(G)):
            continue
        cycles=[{tuple(sorted(edge)) for edge in zip(C,C[1:]+C[:1])}
                for C in nx.simple_cycles(G)]
        for seed in cycles[:2]:
            for cap in range(3,7):
                H=set(seed)
                for _ in range(len(G.edges)+1):
                    vertices={v for edge in H for v in edge}
                    future=H.copy()
                    for C in cycles:
                        if len(C)<=cap and C&H:
                            future.update(C)
                    out["layers"]+=1
                    for a in sorted(vertices):
                        for b in G[a]:
                            edge=tuple(sorted((a,b)))
                            if edge in H:
                                continue
                            # Every cheap contact pair with a short
                            # existing connection really adds the edge.
                            old=nx.Graph()
                            old.add_edges_from(H)
                            detours=[]
                            for q in sorted(vertices-{a}):
                                if b in vertices:
                                    if b==q:
                                        detours.append((q,1))
                                else:
                                    H0=G.subgraph((set(G)-vertices)|{q})
                                    if nx.has_path(H0,b,q):
                                        detours.append((q,1+nx.shortest_path_length(H0,b,q)))
                            if any(nx.shortest_path_length(old,a,q)+price<=cap
                                   for q,price in detours):
                                assert edge in future
                                out["required incidences"]+=1
                    if H==future:
                        break
                    H=future
    print("Real wave tests",dict(out))


def ownership():
    out=Counter()
    rng=Random(547174)
    for _ in range(200):
        size=rng.randint(12,50)
        T=nx.random_labeled_tree(size,seed=rng)
        bags={0:set(range(7))}
        nxt=7
        depth={0:0}
        for parent,j in nx.bfs_edges(T,0):
            depth[j]=depth[parent]+1
            bags[j]=set(rng.sample(sorted(bags[parent]),rng.randint(0,len(bags[parent]))))
            inc=rng.randint(1,6)
            bags[j].update(range(nxt,nxt+inc))
            nxt+=inc
        homes={}
        for j in T:
            for a,b in combinations(sorted(bags[j]),2):
                if rng.random()<.44:
                    homes[a,b]=j
        masses=Counter(homes.values())
        cap=rng.randint(8,40)
        desc=nx.bfs_tree(T,0)
        alive=set(T)
        picks=set()
        groups={j:nx.descendants(desc,j)|{j} for j in T}
        while True:
            cand=[j for j in alive if sum(masses[v] for v in groups[j]&alive)>cap]
            if not cand:
                break
            j=max(cand,key=lambda i:(depth[i],i))
            picks.add(j)
            alive-=groups[j]
        root=nx.restricted_view(T,picks,[])
        remaining=[]
        for part in nx.connected_components(root):
            group=[e for e,home in homes.items() if home in part]
            assert len(group)<=cap
            remaining.append({v for e in group for v in e})
        used={v for e in homes for v in e}
        repeated=max(0,sum(map(len,remaining))-len(used))
        lost=sum(home in picks for home in homes.values())
        moment=sum((len(bags[j])+sum(len(bags[j]&bags[k]) for k in T[j]))**3
                   for j in T)
        assert lost**3*(cap+1)<=moment**2*len(homes)
        assert repeated**3*(cap+1)**2<=moment*len(homes)**2
        out["bag trees"]+=1
        out["cut nodes"]+=len(picks)
    print("Home-edge controls",dict(out))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    fixed_starts()
    extensions()
    waves()
    ownership()
