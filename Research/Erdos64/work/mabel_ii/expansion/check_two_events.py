"""Check the two-event count on real rooted blocks and actual cuts.
NetworkX fixtures are controls, with no comparison-order hypothesis.
"""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

T=Counter()


def geometry(G,o):
    d=nx.single_source_shortest_path_length(G,o)
    stars={x:[y for y in G[x] if d[y]<d[x]] for x in G}
    dom={}
    for x in sorted(G,key=d.get):
        dom[x]={x}
        if x!=o:
            dom[x]|=set.intersection(*(dom[y] for y in stars[x]))
    up={x:max(dom[x]-{x},key=d.get) for x in G if x!=o}
    jump={x:d[x]-d[a] for x,a in up.items()}
    E={frozenset((x,y)) for x,y in G.edges
       if d[x]==d[y] and d[x]-max(d[w] for w in dom[x]&dom[y])>2}
    X={x for x,h in jump.items() if h>=5}
    assert not ({2,4}&set(jump.values()))
    return d,stars,dom,up,jump,E,X


def clean(P,o,cache):
    key=(o,tuple(sorted(P.nodes)),frozenset(frozenset(e) for e in P.edges))
    if key in cache:return
    cache.add(key)
    assert nx.is_biconnected(P)
    d,p,dom,up,jump,E,X=geometry(P,o)
    assert not X and not E
    q={a:{v for v in P[a] if p[v]==[a]} for a in P}
    kids={x:{y for y,a in up.items() if a==x} for x in P}
    low={x for x in P if P.degree(x)==2}
    z=len(low)
    assert not (z==2 and o in low)
    assert all(min(P.degree(x),P.degree(y))<=3 for x,y in P.edges)
    for x in P:
        if len(p[x])>=2:
            assert not kids[x]
            assert set(p[x])==set(P[x])
        if len(q[x])==1:
            assert not kids[next(iter(q[x]))]
    main={x for x in P if len(q[x])==2 and any(q[u] for u in q[x])}
    for x in main:
        both=all(any(u in dom[t] for t in low) for u in q[x])
        near=any(x in dom[t] and 1<=d[t]-d[x]<=4 for t in low)
        assert both or near
    assert len(main)<=5*z
    high={x for x in P if P.degree(x)>=4 and len(q[x])>=3}
    totalW=0
    largeMarks=0
    for a in high:
        U=q[a]
        W=set().union(*(q[u] for u in U))
        totalW+=len(W)
        assert all(len(q[u])<=2 for u in U)
        first={w for w in W if w in low or q[w]}
        marks=first|{w for w in W if any(len(p[j])>=2 and w in p[j] for j in P[w])}
        largeMarks+=len(marks)
        A=P.subgraph(W)
        for K in nx.connected_components(A):
            B=A.subgraph(K)
            assert all(len(c)==3 for c in nx.simple_cycles(B))
            assert len(nx.cycle_basis(B))<=1
            if K&marks:assert len(K)<=8*len(K&marks)
            else:assert len(K)==3
    H=sum(len(N) for N in q.values() if len(N)>=3)
    Q=sum(len(N) for N in q.values() if len(N)>=2)
    assert largeMarks<=35*z
    assert totalW<=289*z+18 and H<=876*z+75
    assert Q<=227+2658*z
    assert len(P)*3<=3*(1+z)+8*Q
    assert len(P)<=1000+7100*z
    T["certified_blocks"]+=1
    T["large_splits"]+=len(high)
    T["continuing_binary"]+=len(main)
    T["mergers"]+=sum(len(a)>=2 for a in p.values())
    T["rooted_3_low"]+=z==3
    T["branches_with_triangles"]+=any(nx.triangles(P).values())


def clipped(G,o,rng,cache):
    d,p,dom,up,jump,E,X=geometry(G,o)
    parent={v:rng.choice(row) for v,row in p.items() if row}
    S={v for v in G if G.degree(v)>=3 and rng.randrange(4)>0}
    if not S:return
    B=S.union(*(set(G[x]) for x in S))-S
    omitted=[]
    Y=nx.Graph()
    tree=nx.Graph()
    Y.add_nodes_from(S|B)
    tree.add_nodes_from(S|B)
    def step(v):
        tree.add_edge(v,parent[v])
        Y.add_edge(v,parent[v])
    for x,y in G.edges:
        if x not in S and y not in S:continue
        if d[x]>d[y]:x,y=y,x
        if parent.get(y)==x:
            step(y)
        elif frozenset((x,y)) in E or (d[y]>d[x] and y in X):
            omitted.append((x,y))
        else:Y.add_edge(x,y)
    for v in B:
        for _ in range(3):
            if v==o:break
            step(v);v=parent[v]
    assert nx.is_forest(tree)
    damaged={x for pair in omitted for x in pair}
    tops={min(K,key=d.get) for K in nx.connected_components(Y)}
    assert len(tops)==nx.number_connected_components(tree)
    assert len(tops)<=len(B)+len(damaged)+1
    assert len(set(Y)-S)<=4*len(B)
    marked=set(Y)-S|damaged|tops
    assert all(set(Y[v])==set(G[v]) for v in set(Y)-marked)
    arts=set(nx.articulation_points(Y))
    for K in nx.biconnected_components(Y):
        if len(K)==2:continue
        P=Y.subgraph(K)
        r=min(K,key=d.get)
        assert r in marked|arts
        assert nx.is_tree(tree.subgraph(K))
        assert all(d[r]+t==d[v] for v,t in nx.single_source_shortest_path_length(P,r).items())
        for v in K:
            assert P.degree(v)>=3 or v in marked|arts
        clean(P,r,cache)
        T["block_occurrences"]+=1
    T["cuts"]+=1
    T["padding_sites"]+=len(set(Y)-S-B)
    T["nonempty_omissions"]+=bool(omitted)


def satisfies(g):
    return (all(min(g.degree(u),g.degree(v))<=3 for u,v in g.edges)
            and not any(len(c) in (4,8) for c in nx.simple_cycles(g,length_bound=8)))


def grow(n,rng):
    g=nx.cycle_graph(n)
    pairs=[p for p in combinations(g,2) if not g.has_edge(*p)]
    rng.shuffle(pairs)
    for u,v in pairs:
        if g.degree(u)>2 and g.degree(v)>2:continue
        g.add_edge(u,v)
        if not satisfies_new(g,u,v):
            g.remove_edge(u,v)
    return g


def satisfies_new(g,u,v):
    for t in (u,v):
        if g.degree(t)>3 and any(g.degree(k)>3 for k in g[t]):return False
    for P in nx.all_simple_paths(g,u,v,cutoff=7):
        if len(P) in (4,8):return False
    return True


def main():
    rng=Random(791748)
    for g in nx.graph_atlas_g():
        if len(g)<3 or not nx.is_connected(g) or not satisfies(g):continue
        T["atlas"]+=1
        c=set()
        for o in g:
            if nx.is_biconnected(g) and not any(geometry(g,o)[-2:]):
                clean(g,o,c)
            clipped(g,o,rng,c)
    for i in range(420):
        n=rng.randrange(9,38)
        g=grow(n,rng)
        assert satisfies(g)
        c=set()
        for o in rng.sample(list(g),5):
            clipped(g,o,rng,c)
    for i in range(4,64):
        # Many length-three arms between two high vertices. Each
        # pair makes C6. Some of their rooted blocks are shallow.
        g=nx.Graph()
        for a in range(i):
            x=2+2*a; y=x+1
            g.add_edges_from([(0,x),(x,y),(y,1)])
        assert satisfies(g)
        clean(g,0,set())
    for k in sorted(T):
        print(k,T[k])


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    main()
