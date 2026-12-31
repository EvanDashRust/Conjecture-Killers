"""Independent finite checks. Standard Python plus NetworkX (graph atlas)."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx
rng=Random(646406)
cnt=Counter()

def entrances(G,Z,s,t):
    # Literal first hits, including a trivial approach.
    def paths(v):
        found=set()
        def rec(x,used):
            if x in Z:
                found.add((x,used));return
            for y in G[x]:
                if y not in used:rec(y,used|{y})
        rec(v,frozenset([v]))
        return found
    U,W=paths(s),paths(t)
    V={x for x,p in U|W}
    pairs={tuple(sorted([x,y])) for x,p in U for y,q in W if p.isdisjoint(q)}
    assert pairs
    for a,b in pairs:
        for x in V-{a,b}:
            assert any(x in e and (a in e or b in e) for e in pairs)
            cnt['pair exchanges']+=1
    return V,pairs

def heights(H,P,f,I,Z):
    # Direct disjoint path search. Compare to deleting sites and level nodes.
    paths={j:set() for j in I}
    for v in P:
        if f[v] not in I:continue
        def visit(w,used):
            if w in Z:
                paths[f[v]].add(used);return
            for x in H[w]:
                if x not in used:visit(x,used|{x})
        visit(v,frozenset([v]))
    occupied={frozenset():0}
    for branch in paths.values():
        for used,num in list(occupied.items()):
            for p in branch:
                if used.isdisjoint(p):
                    occupied[used|p]=max(occupied.get(used|p,0),num+1)
    r=max(occupied.values())
    best=len(I)
    for k in range(r+1):
        for S0 in combinations(H,k):
            S=set(S0)
            omit={j for j,L in paths.items() if any(p.isdisjoint(S) for p in L)}
            best=min(best,len(omit)+k)
            if len(omit)+k>r:continue
            S.update([P[0],P[-1]])
            starts={x for x in P if f[x] in I-omit}-S
            J=nx.Graph()
            keep=set()
            for A in nx.connected_components(H.subgraph(set(H)-S)):
                if starts&A:
                    assert not Z&A
                    keep.update(A)
                    for x in A:
                        for y in H[x]:J.add_edge(x,y,c=1)
            for a,b in zip(P,P[1:]):
                if not J.has_edge(a,b):J.add_edge(a,b,c=0)
            l=nx.shortest_path_length(J,P[0],P[-1],weight='c')
            assert l>=len(I-omit-{f[x] for x in S})
            cnt['cut reconstructions']+=1
            cnt['nontrivial retained lengths']+=int(l>0)
            for x in keep:assert set(J[x])==set(H[x])
    assert best==r
    cnt['cut versus exact packing']+=1

def test(R):
    s,t=rng.choice(sorted(R.edges))
    G=R.copy();G.remove_edge(s,t)
    H=G.copy()
    H.remove_edges_from([e for e in G.edges if rng.random()<.16])
    H.remove_nodes_from([i for i in G if rng.random()<.24])
    if not H:return
    H=H.subgraph(max(nx.connected_components(H),key=len)).copy()
    if len(H)<2:return
    V,pairs=entrances(G,set(H),s,t)
    Z={x for x in H if set(H[x])!=set(R[x])}
    assert V<=Z
    d=dict(nx.all_pairs_shortest_path_length(H))
    D=nx.diameter(G)
    def diam(A):return max((d[x][y] for x in A for y in A),default=0)
    q=len(Z-V)
    assert all(min(d[x][z] for z in Z)<=D for x in H)
    assert diam(H)<=diam(V)+(2*D+1)*(q+1)-1
    cnt['general']+=1
    cnt['all visible']+=int(q==0)
    a,b=max(sorted(pairs),key=lambda t:d[t[0]][t[1]])
    if d[a][b]>=2:
        P=rng.choice(list(nx.all_simple_paths(H,a,b)))
        heights(H,P,d[a],set(range(1,d[a][b])),Z)

for R in nx.graph_atlas_g():
    if len(R)>=4 and min(dict(R.degree()).values())>=3 and nx.node_connectivity(R)>=3:
        for _ in range(8):test(R)
# The cut argument alone works with arbitrary prescribed sink sets.
for _ in range(170):
    H=nx.path_graph(11)
    H.add_edges_from((i,i+2) for i in range(9) if rng.random()<.3)
    f=nx.single_source_shortest_path_length(H,0)
    I={j for j in range(1,f[10]) if rng.random()<.7}
    heights(H,list(range(11)),f,I,{v for v in H if rng.random()<.23})
print('networkx',nx.__version__)
for k,v in sorted(cnt.items()):print(k,v)
