"""Check ear saturation and circuit sampling independently on small graphs.
The path additions and lift checks do not use any menu conjecture.
"""
from collections import Counter
from itertools import combinations, product
from random import Random

import networkx as nx

from check_graphs import circuits, mask_edges, edge, bitlist, three_connected


def masks(g):
    es = mask_edges(g)
    labels = {e: 1<<i for i,e in enumerate(es)}
    rows = [sum(labels[edge(i,j)] for i,j in zip(c,c[1:]+c[:1]))
            for c in nx.cycle_basis(g)]
    result = [0]
    for c in rows:
        result.extend([x^c for x in result])
    return es,result


def indicator(stats):
    for g in nx.graph_atlas_g():
        if len(g)<3 or g.number_of_edges()>13 or not nx.is_connected(g) or nx.has_bridges(g):
            continue
        stats["supports"] += 1
        es,words = masks(g)
        simple = circuits(g,es)
        k = len(es)-len(g)+1
        assert len(words) == 1<<k and len(words)==len(set(words))
        stats["even_sets"] += len(words)
        table = [sum(1<<i for i,b in enumerate(words) if b>>j & 1)
                 for j in range(len(es))]
        assert all(x.bit_count()*2==len(words) for x in table)
        for i,j in combinations(range(len(es)),2):
            if table[i]==table[j]:
                stats["series"] += 1
                assert all(bool(c>>i&1)==bool(c>>j&1) for c in simple)
            else:
                stats["independent"] += 1
                assert (table[i]&~table[j]).bit_count()*4==len(words)
                assert (table[j]&~table[i]).bit_count()*4==len(words)
        assert sum(d for x,d in g.degree if d>2)<=6*(k-1)
        for word in words:
            state = word
            z = 0
            while state:
                part = next(c for c in simple if (c&state)==c)
                state ^= part
                z += 1
                seen = set()
                for a in bitlist(part):
                    for b in bitlist(word^state^part):
                        if table[a]==table[b]:
                            raise AssertionError("series split")
                    seen.update(es[a])
                assert len(seen)==part.bit_count()
                for a in seen:
                    if g.degree(a)==2:
                        assert all((part >> i & 1) for i,e in enumerate(es) if a in e)
            assert z<=k
            stats["circuits"]+=z
            stats["multicircuit"]+=bool(z>1)


def ears(G,L):
    # Oriented once only, including single edges.
    def extend(x,path):
        for y in G[path[-1]]:
            if y in path or L.has_edge(path[-1],y):
                continue
            if y in L:
                if x<y:
                    yield path+[y]
                continue
            yield from extend(x,path+[y])
    for x in sorted(L):
        yield from extend(x,[x])


def saturation(stats):
    rng=Random(807663)
    for g in nx.graph_atlas_g():
        if not three_connected(g):
            continue
        for marker in mask_edges(g):
            X=g.copy()
            X.remove_edge(*marker)
            C=min(nx.cycle_basis(X),key=len)
            missing=rng.sample(mask_edges(X),rng.randrange(3))
            U=X.copy()
            U.remove_edges_from(missing)
            for r in range(2,6):
                L=nx.Graph()
                nx.add_cycle(L,C)
                q=0
                while True:
                    avoid=[p for p in ears(U,L) if len(p)>r]
                    if not avoid:
                        break
                    q+=1
                    p=rng.choice(avoid)
                    nx.add_path(L,p)
                    assert nx.is_biconnected(L)
                stats["extensions"]+=q
                stats["instances"]+=1
                m=L.number_of_edges()
                assert m-r*q>=len(C)
                assert m-len(L)==q
                assert sum(max(0,d-2) for x,d in L.degree)==2*q
                H=U.copy()
                H.remove_edges_from(L.edges)
                actual={tuple(p) for p in ears(U,L)}
                reference=set()
                for x,y in combinations(sorted(L),2):
                    for p in nx.all_simple_paths(H,x,y):
                        if not set(p[1:-1]) & set(L):
                            reference.add(tuple(p))
                assert actual==reference and all(len(p)<=r for p in actual)
                stats['unused']+=len(actual)
                stats['old_exceptional']+=sum(L.has_edge(*e) for e in missing)
                by_site=Counter(v for p in actual for v in p[1:-1])
                stats['interior_conflicts']+=sum(v>1 for v in by_site.values())


def check_stems(stats):
    # Two rails, a shared final path at every common receiving coordinate.
    for y in product(range(4),repeat=4):
        a,b=sorted([0,1],key=y.__getitem__)
        c,d=sorted([2,3],key=y.__getitem__)
        if max(y[a],y[c])>=min(y[b],y[d]):
            continue
        pairs=((a,c),(b,d))
        for costs in product([2,3],repeat=4):
            G=nx.Graph()
            G.add_edges_from([(0,1),(2,3)])
            for i,w in enumerate(costs):
                nx.add_path(G,[i]+[(i,j) for j in range(1,w)]+[("y",y[i])])
            expect=2+sum(costs)
            for i,j in pairs:
                x,z=sorted((y[i],y[j]))
                if x==z:
                    stats['shared']+=1
                    continue
                for v in (x,z):
                    nx.add_path(G,[('y',v),('stem',v),('tip',v)])
                nx.add_path(G,[('tip',v) for v in range(x,z+1)])
                expect+=4+z-x
            assert len(G)==expect and nx.is_connected(G)
            assert all(d==2 for _,d in G.degree)
            stats['lifts']+=1

    # Small cycles with arbitrary disjoint spans, one fixed mate per label.
    for n in range(4,11):
        for i,j in combinations(range(n),2):
            for k in range(n):
                if k==i or k==j:
                    continue
                assert set(range(min(i,k),max(i,k)+1)) & set(range(min(j,k),max(j,k)+1))
                stats['same_mate']+=1
    # Identifying a repeated stem as two independent uses gives degree three.
    T=nx.Graph()
    nx.add_path(T,["x","a","y","stem","z"])
    nx.add_path(T,["w","b","y","stem","z"])
    T.add_edge("x","w")
    assert T.degree("y")==3 and T.degree("z")==1


if __name__=="__main__":
    assert __debug__
    for test in [indicator,saturation,check_stems]:
        s=Counter()
        test(s)
        assert all(s.values())
        print(test.__name__,dict(sorted(s.items())))
