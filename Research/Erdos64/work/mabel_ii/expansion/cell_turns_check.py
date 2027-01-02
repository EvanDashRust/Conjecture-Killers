"""Cell distances, physical joins, layer estimates and width transfers."""
from collections import Counter
from itertools import combinations,product
from fractions import Fraction
from random import Random
import networkx as nx

rng=Random(640115)
counts=Counter()


def all_cycles(G):
    seen=set()
    for u,v in G.edges:
        H=G.copy()
        H.remove_edge(u,v)
        for p in nx.all_simple_paths(H,u,v):
            E=frozenset(frozenset(e) for e in zip(p,p[1:]+[u]))
            if E not in seen:
                seen.add(E)
                yield p


def binary_threshold(G,cycles):
    basis={}
    edges={frozenset(e):i for i,e in enumerate(G.edges)}
    dim=G.number_of_edges()-len(G)+1
    if dim==0:return 1
    for p in sorted(cycles,key=len):
        w=sum(1<<edges[frozenset(e)] for e in zip(p,p[1:]+[p[0]]))
        while w and w.bit_length() in basis:
            w^=basis[w.bit_length()]
        if w:
            basis[w.bit_length()]=w
        if len(basis)==dim:return len(p)
    raise AssertionError(dim)


def port_distance(G,s):
    for size in range(2,len(G)):
        for V in combinations(G,size):
            K=G.subgraph(V)
            if not nx.is_connected(K):continue
            B={u for u in K if set(G[u])-set(K)}
            for part in nx.connected_components(G.subgraph(set(G)-set(K))):
                labels=set.union(*(set(G[u])&B for u in part))
                for a,b in combinations(labels,2):
                    d=nx.shortest_path_length(K,a,b)
                    assert d<=s*(len(B)-1)
                    counts['real port pairs']+=1
                    counts['distance above short span']+=d>s


def bags(G,L):
    tree=nx.dfs_tree(G,0)
    decomp={}
    for v in tree:
        chain=nx.shortest_path(tree,0,v)
        decomp[v]=set(chain[-L-1:])
    for a,b in G.edges:
        assert any({a,b}<=B for B in decomp.values())
    for v in tree:
        nodes=[u for u,B in decomp.items() if v in B]
        assert nx.is_connected(tree.subgraph(nodes).to_undirected())
    weights={v:rng.randrange(1,100) for v in G}
    z=sum(weights.values())
    for t in tree:
        rest=tree.to_undirected()
        rest.remove_node(t)
        if all(2*sum(weights[v] for v in X)<=z for X in nx.connected_components(rest)):
            break
    else:
        raise AssertionError('missing centroid')
    H=G.copy()
    H.remove_nodes_from(decomp[t])
    assert all(2*sum(weights[v] for v in X)<=z for X in nx.connected_components(H))
    counts['centroid decompositions']+=1

def lifted():
    for n in range(2,13):
        for coincident in product([False,True],repeat=n):
            if any(a and b for a,b in zip(coincident,coincident[1:]+coincident[:1])):
                continue
            assert 2*sum(coincident)<=n
            sizes=[1 if same else 5 for same in coincident]
            edges=[]
            visits=[]
            for i,t in enumerate(sizes):
                visits.append([(i,k) for k in range(t)])
                edges.extend(zip(visits[-1],visits[-1][1:]))
            edges.extend((visits[i][-1],visits[(i+1)%n][0]) for i in range(n))
            C=nx.Graph()
            C.add_edges_from(edges)
            assert nx.is_connected(C) and all(d==2 for _,d in C.degree())
            assert len(C)==sum(sizes)
            counts['physically lifted quotient cycles']+=1


def negative():
    F=nx.path_graph(30)
    assert binary_threshold(F,[])==1
    assert nx.shortest_path_length(F,1,28)>1
    assert len(list(nx.connected_components(F.subgraph([0,29]))))==2
    W=nx.path_graph(41)
    W.add_edges_from((41,i) for i in range(41))
    assert nx.shortest_path_length(W.subgraph(range(41)),0,40)>3
    assert binary_threshold(W,[[i,i+1,41] for i in range(40)])==3
    counts['missing-premise fixtures']+=2


def arithmetic():
    for k in range(1,9):
        a=Fraction(1,k)
        for j in range(8):
            z=a*j/24
            lam=(5+6*z/a)/7
            r=(1+lam)/2
            qp=(1+r)/2
            assert lam<r<qp<1
            y=a
            while y<1:
                high=min(1,y/qp)
                assert high*r<y<high
                y=high
                counts['common integer scale margins']+=1
    for v in range(4,121):
        p=30*v*v+5
        j=p//(2*v)
        assert j*v<p and 2*j-1>=Fraction(p,2*v)
        assert j*v-1<=p//2
        counts['donor chain bounds']+=1


if __name__=="__main__":
    if not __debug__:raise RuntimeError('Enable assertions')
    for G in nx.graph_atlas_g():
        if not 2<=len(G)<=6 or not nx.is_connected(G):continue
        cycles=list(all_cycles(G))
        port_distance(G,binary_threshold(G,cycles))
        bags(G,max([2]+list(map(len,cycles))))
    lifted()
    negative()
    arithmetic()
    for k in sorted(counts):
        print(k,counts[k])
