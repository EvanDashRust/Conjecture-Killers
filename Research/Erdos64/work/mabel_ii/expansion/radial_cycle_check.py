"""Atlas checks for radial_rank.md, including literal marker transitions.

Uses Python 3.12 and NetworkX. The general dictionaries use unordered edges
but every replacement is rechecked as a simple undirected physical circuit.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random
import networkx as nx


def key(a,b):
    return min(a,b),max(a,b)


def edges(c):
    return tuple(key(a,b) for a,b in zip(c,c[1:]+c[:1]))


def mask(c, E):
    return sum(1 << E[e] for e in c)


def algebra(rows):
    basis = {}
    for row in rows:
        while row:
            i = row.bit_length()-1
            if i not in basis:
                basis[i]=row
                break
            row ^= basis[i]
    return len(basis)


def segment(C, e, contacts):
    i = C.index(e[0])
    k = 1 if C[(i+1)%len(C)]==e[1] else -1
    while C[i] not in contacts:
        i=(i-k)%len(C)
    ans=[C[i]]
    while i!=C.index(e[0]):
        i=(i+k)%len(C)
        ans.append(C[i])
    while True:
        i=(i+k)%len(C)
        ans.append(C[i])
        if C[i] in contacts:
            break
    assert len(set(ans))==len(ans)
    return ans


def move(D,C,m,f):
    if f in edges(D):
        return D
    assert set(edges(C)) & set(edges(D))
    p=segment(C,f,set(D))
    a,b=p[0],p[-1]
    i=D.index(a)
    R=D[i:]+D[:i]
    j=R.index(b)
    if m in edges(R[:j+1])[:-1]:
        new=R[:j]+list(reversed(p[1:]))
    else:
        new=p[:-1]+R[j:]
    assert len(set(new))==len(new)
    assert m in edges(new) and f in edges(new)
    assert len(new)<=len(D)+len(C)-2
    return new


def marker(C, E, L, counts):
    m=min(E)
    witness={m:next(row for row in C if m in edges(row))}
    todo=[m]
    unused=set(range(len(C)))
    for e in todo:
        for i in sorted(tuple(unused)):
            if e not in edges(C[i]):
                continue
            unused.remove(i)
            for f in edges(C[i]):
                if f in witness:
                    continue
                actual=move(witness[e],C[i],m,f)
                assert set(edges(actual)) <= E and m in edges(actual)
                assert len(actual)<=len(witness[e])+L-2
                if len(actual)>len(witness[e]):
                    counts["up"]+=1
                if len(actual)<len(witness[e]):
                    counts["down"]+=1
                counts["moves"]+=1
                witness[f]=actual
                todo.append(f)
    assert set(witness)==E and not unused
    counts["markers"]+=1


def atlas():
    counts=Counter()
    R=Random(7022)
    for G in nx.graph_atlas_g():
        if len(G)<3 or not nx.is_biconnected(G):
            continue
        V=set(G)
        n=len(V)
        E={key(*e):i for i,e in enumerate(G.edges)}
        full=G.size()-n+1
        C=sorted(nx.simple_cycles(G))
        Csets=[edges(c) for c in C]
        root=R.choice(sorted(V))
        T=nx.bfs_tree(G,root)
        parent={v:u for u,v in T.edges}
        d=nx.single_source_shortest_path_length(G,root)
        dom={root:{root}}
        for u in sorted(V-{root},key=d.get):
            dom[u]={u}|set.intersection(*(dom[v] for v in G[u] if d[v]==d[u]-1))
        fundamental={}
        for u,v in E:
            if d[u]>d[v]:
                u,v=v,u
            if parent[v]==u:
                continue
            h=d[v]-max(d[t] for t in dom[u]&dom[v])
            if d[u]!=d[v]:
                h=d[v]-max(d[t] for t in dom[v]-{v})
                bound=2*h
            else:
                bound=2*h+1
            dist=nx.shortest_path_length(T.to_undirected(),u,v)
            assert dist+1<=bound
            fundamental[u,v]=dist+1
        for L in range(3,n+1):
            counts["cases"]+=1
            short=[i for i,c in enumerate(C) if len(c)<=L]
            tau=full-algebra(mask(Csets[i],E) for i in short)
            assert tau<=sum(d>L for d in fundamental.values())
            # Components of the graph on EDGE names.
            J=nx.Graph()
            J.add_nodes_from(E)
            for i in short:
                t=Csets[i]
                J.add_edges_from(zip(t,t[1:]))
            classes=list(nx.connected_components(J))
            I=nx.Graph()
            for i,S in enumerate(classes,1):
                members={v for e in S for v in e}
                I.add_edges_from((-i,v) for v in members)
                if len(S)>1:
                    assert nx.is_biconnected(nx.Graph(S))
                    small=[C[j] for j in short if Csets[j][0] in S]
                    marker(small,S,L,counts)
            assert nx.is_connected(I)
            g=I.size()-len(I)+1
            assert 0<=g<=tau
            counts["strict"]+=int(g<tau)
            if len(classes)<2:
                continue
            lows={v for v in V if G.degree(v)<3}
            shared={v for v in V if I.degree(v)>1}
            I.remove_nodes_from(V-shared)
            assert min(dict(I.degree()).values())>=2
            assert sum(I.degree(v) for v in I if I.degree(v)>2)<=6*g-6
            special={v for v in I if v<0 and (I.degree(v)>2 or
                     any(u in lows for e in classes[-1-v] for u in e))}
            assert sum(I.degree(v) for v in special)<=6*g+4*len(lows)
            F={x for x in shared if I.degree(x)>2 or special.intersection(I[x])}
            F.update(sorted(shared)[:2])
            # Open chains between retained sites. A pure cycle needs two.
            I.remove_nodes_from(special)
            projected=nx.MultiGraph()
            projected.add_nodes_from(F)
            for i in special:
                projected.add_edges_from(classes[-1-i])
            k=0
            for x in F:
                for y in list(I[x]):
                    a,b=x,y
                    while b not in F:
                        I.remove_edge(a,b)
                        assert I.degree(b)==1
                        a,b=b,next(iter(I[b]))
                    assert x!=b
                    I.remove_edge(a,b)
                    projected.add_edge(x,b)
                    k+=1
            assert not I.size() and k<=9*g+4*len(lows)+2
            assert not list(nx.bridges(projected))
            counts["chains"]+=k
    print("Atlas",dict(sorted(counts.items())))


def strip(b,k):
    G=nx.Graph()
    P,Q=0,1
    G.add_edge(P,Q)
    start=bmin=2
    for _ in range(k):
        u=[P]+list(range(start,start+b))+[Q]
        G.add_edges_from(zip(u,u[1:]))
        P,Q=u[b//2],u[b//2+1]
        start+=b
    chain=[0]+list(range(start,start+b-1))+[1]
    start+=b-1
    H=nx.Graph()
    H.add_edge(0,1)
    H.add_edges_from(zip(chain,chain[1:]))
    for j in range(b-2):
        H.add_edges_from([(chain[j],start+j),(start+j,chain[j+1])])
    assert min(v for v in H if v>1)>=bmin+b*k
    menu={len(p)-1 for p in nx.all_simple_paths(H,0,1)}
    assert menu=={1}|set(range(b,2*b-1))
    G.remove_edge(0,1)
    prices={len(p)-1 for p in nx.all_simple_paths(G,0,1)}
    assert prices=={1+j*b for j in range(1,k+1)}
    G=nx.compose(G,H)
    assert nx.is_biconnected(G)
    C=list(nx.simple_cycles(G))
    assert all(len(c)&(len(c)-1) for c in C)
    J=nx.Graph()
    J.add_nodes_from(key(*e) for e in G.edges)
    for c in C:
        if len(c)<=b+2:
            e=edges(c)
            J.add_edges_from(zip(e,e[1:]))
    assert nx.is_connected(J)
    return len(C),nx.diameter(G)


def schedules():
    # Recompute attainable sums from the actual integer sets.
    choices=[(d,) + tuple(d+u for u in range(1,6) if bits>>(u-1)&1)
             for d in (1,3) for bits in range(32)]
    R=Random(1225)
    count=0
    for _ in range(300):
        m=R.randrange(3,7)
        w=R.randrange(1,4)
        sets=[R.choice(choices) for _ in range(m)]
        sums=set(range(w+1))
        for S in sets:
            sums={x+y for x,y in product(sums,S)}
        a=sum(S[0] for S in sets)
        for order in permutations(sets):
            h=w
            for S in order:
                h0=h
                for x,y in zip(S,S[1:]):
                    if y-x>h0+1:
                        break
                    h+=y-x
            assert set(range(a,a+h+1))<=sums
            count+=1
    exact={x+y+z for x,y,z in product([0,1],[0,2,6],[0,4])}
    assert exact==set(range(12))-{8,9}
    print("First-visit interval schedules",count,"unsafe revisit missing",sorted(set(range(12))-exact))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    atlas()
    for b in (4,8):
        for k in (1,4,11):
            c,d=strip(b,k)
            print("Sharp family L",b+2,"blocks",k,"all cycles",c,"diameter",d)
    schedules()
