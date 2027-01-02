"""Tiny checks of the physical path/cycle selection and nested-rung warning."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from random import Random
import networkx as nx

C=Counter()
rng=Random(640912)


def heavy(G,edge):
    # State holds a maximum *simple* path with fixed start, end and exact set.
    best=cycle=0
    for s in G:
        dp={(1<<s,s):0}
        for size in range(1,len(G)+1):
            new={}
            for (mask,x),w in dp.items():
                best=max(best,w)
                for y in G[x]:
                    z=w+edge(x,y)
                    if y==s and size>=3:
                        cycle=max(cycle,z)
                    if (mask>>y)&1:
                        continue
                    key=mask|1<<y,y
                    new[key]=max(new.get(key,0),z)
            dp=new
    return best,cycle


def lifts():
    for T in nx.graph_atlas_g():
        if len(T)<4 or min(dict(T.degree()).values())<3 or nx.node_connectivity(T)<3:
            continue
        for j in range(3):
            w={frozenset(e):rng.randint(1,31) if j else 1 for e in T.edges}
            paths,p=heavy(T,lambda x,y:w[frozenset((x,y))])
            assert 2*paths<=5*p and p<=paths+max(w.values())
            C['weighted simple 3-connected path tests']+=1
        for root in T:
            tree=nx.dfs_tree(T,root)
            paths=nx.single_source_shortest_path(tree,root)
            hits=[]
            for d in range(3):
                for cut in combinations(T,d):
                    rem=set(T)-set(cut)
                    assert nx.is_connected(T.subgraph(rem))
                    top=min(rem,key=lambda x:len(paths[x]))
                    assert all(top in paths[x] for x in rem)
                    hits.append((top,rem))
            branch=set(paths[max((v for v,r in hits),key=lambda x:len(paths[x]))])
            assert all(branch&r for v,r in hits)
            C['rooted DFS majority intersections']+=1


def projections():
    # A clique with one terminal on each subdivided edge of its Hamilton cycle.
    for h in (24,40,61,82):
        K=nx.complete_graph(h)
        y=set(range(h,2*h))
        for x in range(h):
            z=(x+1)%h
            K.remove_edge(x,z)
            K.add_edges_from([(x,h+x),(h+x,z)])
        j=h//20
        sets=[]
        for d in range(j):
            cuts=combinations(K,d) if d<=1 else [list(range(d))]+[rng.sample(list(K),d) for _ in range(75)]
            for cut in cuts:
                comp=max(nx.connected_components(K.subgraph(set(K)-set(cut))),key=lambda a:len(a&y))
                assert len(comp&y)>=h-d
                proj=comp-y
                assert len(proj)>=h-d and all(proj&r for r in sets)
                sets.append(proj)
                C['subdivided clique projections']+=1
        top=max(map(min,sets))
        ends=set(range(top+1))
        assert len(ends)>=j and all(ends&r for r in sets)
        paths=[{x,h+x} for x in sorted(ends)[:j]]
        assert all(K.has_edge(*pair) for pair in paths) and len(set.union(*paths))==2*j
        cycle=[v for x in range(h) for v in (x,h+x)]
        assert len(cycle)==len(set(cycle)) and all(K.has_edge(v,cycle[i-1]) for i,v in enumerate(cycle))
        C['true cycle and terminal linkages']+=1


def rungs():
    for t in range(2,8):
        for right in permutations(range(t,2*t)):
            graph=nx.path_graph(2*t)
            pairs=set(zip(range(t),right))
            # Keep the rung parallel to the middle edge as a private path.
            for x,z in pairs:
                graph.add_edges_from([(x,x+2*t),(x+2*t,z)])
            def maximum(z):
                return max(sum(x>=2*t for x in path)
                           for path in nx.all_simple_paths(graph,0,z))
            assert maximum(t-1)>=2
            if list(right)==sorted(right,reverse=True):
                assert maximum(2*t-1)==1
                C['nested through failures']+=1
            C['two-rail first child checks']+=1


def scales():
    for i in range(1,100):
        b=1+F(i,300)
        k=(F(3,2)*b+2)/2
        a=(1-1/k+F(1,2))/2
        assert 1-F(2,3)/b < a < F(1,2) and k*(1-a)<1
        for j in range(1,40):
            rho=F(j,40)
            eps=min(rho,1-k*(1-a))/(3*k)
            assert k*(1-a+eps)<1 and (1-rho)+k*eps<1
            C['exact power comparisons']+=1


if __name__=="__main__":
    lifts()
    projections()
    rungs()
    scales()
    for k in sorted(C):
        print(k,C[k])
