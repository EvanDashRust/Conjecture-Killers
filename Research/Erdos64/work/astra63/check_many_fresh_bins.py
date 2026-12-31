"""Local tests of the many-fresh-bins reduction. NetworkX."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

R=Random(71633)
C=Counter()


def targets(G,v,ignored,feet,blocked):
    if blocked in (v,):return set()
    S=set(G)
    S.discard(blocked)
    D=nx.node_connected_component(G.subgraph(S),v)
    return {x for x,roots in enumerate(feet) if x!=ignored and roots&D}


def fans(G,p,ignored,feet):
    out=[]
    for i,U in enumerate(feet):
        if i==ignored:
            continue
        for v in U:
            if p==v:
                out.append((i,{p}))
            else:
                out.extend((i,set(w)) for w in nx.all_simple_paths(G,p,v))
    return {(min(i,j),max(i,j)) for (i,U),(j,V) in combinations(out,2)
            if i!=j and U&V=={p}}


def branches(G,feet,cols):
    parts={}
    joins=set()
    for x,roots in enumerate(feet):
        v=R.choice(sorted(roots))
        candidates=[a for a in G if a!=v and not targets(G,v,x,feet,a)]
        if candidates:
            p=max(candidates,key=lambda a:nx.shortest_path_length(G,v,a))
            D=set(nx.node_connected_component(G.subgraph(set(G)-{p}),v))
            assert all(y==x or not D&U for y,U in enumerate(feet))
            assert not D.intersection(joins)
            assert all(not A&D for A in parts.values())
            assert not any(p in A for A in parts.values())
            parts[x]=D
            C["bottlenecks"]+=1
        else:
            p=v
            D=set()
            C["initial fans"]+=1
        joins.add(p)
        assert all(p not in U for U in parts.values())
        arms=fans(G.subgraph(set(G)-D),p,x,feet)
        assert arms
        if any(len({cols[x],cols[y],cols[z]})==3 for y,z in arms):
            C["three distinct"]+=1
        else:
            same=[i for i,a in enumerate(cols) if i!=x and a==cols[x]]
            assert len(same)==1
            y=same[0]
            other={cols[i] for a,b in arms if y in (a,b) for i in (a,b) if i!=y}
            assert other==set(cols)-{cols[x]}
            C["paired site"]+=1


def power(n):
    return n>=2 and n&(n-1)==0


def haspower(G,x,y):
    return any(power(len(w)-1) for w in nx.all_simple_paths(G,x,y))


def compare(G):
    # Attach one ordinary branch behind a cut vertex p and check every
    # alternative by actual paths, allowing p inside a label opening.
    x,p=len(G),len(G)+1
    B=G.copy()
    B.add_nodes_from([x,p])
    h=R.randint(1,4)
    Y=set(range(p+1,p+1+h))
    B.add_nodes_from(Y)
    for v in G:
        choices=[x,p,*sorted(Y)]
        R.shuffle(choices)
        for z in choices[:max(0,3-G.degree(v))]:
            B.add_edge(v,z)
    if min(B.degree(x),B.degree(p))==0:return
    if any(power(len(w)) for w in nx.simple_cycles(B,length_bound=16)):return
    assert all(B.degree(v)>=3 for v in G)
    a,b,c=B.degree(x),B.degree(p),sum(B.degree(z) for z in Y)
    ip=B.subgraph(set(G)|{x,p})
    xp={len(w)-1 for w in nx.all_simple_paths(ip,x,p)}
    if a==b==c==1:
        C["three leaves"]+=1
        assert any(power(k) for k in xp) or any(k+1 in xp for k in xp) or any(
            set(B[x]) & set(B[z]) for z in Y)
    C["full branches"]+=1
    plain=any(haspower(B.subgraph(set(G)|{x,y}),x,y) for y in Y)
    if plain or any(power(k) for k in xp):
        C["immediate"]+=1
        return
    assert c>0
    assert any(haspower(B.subgraph(set(G)|{s,t}),s,t) for s,t in combinations(sorted(Y|{p}),2))
    C["extra projection"]+=1
    if a+c>=3:
        U=set(G)|({p} if b>=2 else set())
        assert any(haspower(B.subgraph(U|{s,t}),s,t) for s,t in combinations(sorted(Y|{x}),2))


for z in range(1500):
    n=R.randint(1,9)
    G=nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from((i,R.randrange(i)) for i in range(1,n))
    for _ in range(2):
        compare(G)
    if n>2 and z%3==0:
        G.add_edge(*R.sample(range(n),2))
    cols=[0,1,2]+R.sample(range(3),R.randint(0,3))
    feet=[set(R.sample(range(n),R.randint(1,min(n,2)))) for _ in cols]
    if z%4==0 and n>=3:
        cols=[0,0,1,2]
        G=nx.path_graph(n)
        feet=[{0},{0},{n-1},{n-1}]
    branches(G,feet,cols)
    compare(G)
assert C["paired site"] and C["bottlenecks"] and C["three leaves"]
for k,v in sorted(C.items()):
    print(k,v)
