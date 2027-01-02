"""Finite controls of the two-cut reduction for arbitrary individual incidence partners."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng=Random(641113)
counts=Counter()


def key(x,y):
    return tuple(sorted((x,y)))


def metric(g):
    vertices=list(g)
    result={(v,v):0 for v in vertices}
    # DFS visits each possible simple prefix, so this is a true maximum metric.
    for x in vertices:
        visited={x}
        def rec(y):
            for z in g[y]:
                if z in visited:
                    continue
                result[key(x,z)]=max(result.get(key(x,z),0),len(visited))
                visited.add(z)
                rec(z)
                visited.remove(z)
        rec(x)
    return result


def separations(g):
    if len(g)<4:
        return
    for i,j in combinations(g,2):
        d=list(nx.connected_components(g.subgraph(set(g)-{i,j})))
        if len(d)>1:
            for c in d:
                yield (i,j),set(c)


def run(g,batches):
    distances=metric(g)
    sep=list(separations(g))
    for _ in range(batches):
        root=rng.choice(list(g))
        eligible=sorted(set(g)-{root})
        n=rng.randint(2,len(eligible))
        marks=rng.sample(eligible,n)
        partner={x:rng.choice(sorted((set(marks)-{x})|{root})) for x in marks}
        if all(y==root for y in partner.values()):
            partner[marks[0]]=marks[1]
        t=max(distances[key(x,y)] for x,y in partner.items())
        candidates=[(p,c) for p,c in sep if root not in c and
                    any(x in c and y in c for x,y in partner.items())]
        if candidates:
            poles,u=min(candidates,key=lambda pair:len(pair[1]))
            boundary=set(poles)
            j0=g.subgraph(u|boundary).copy()
            j=j0.copy()
            j.add_edge(*poles)
            counts["proper sides"]+=1
        else:
            u=set(g)
            boundary={root}
            j0=g.copy()
            j=j0.copy()
        assert nx.is_biconnected(j)
        marks=set(marks)&u
        assert any(x in marks and y in marks for x,y in partner.items())
        h=metric(j0)
        for a,b in combinations(marks,2):
            assert h[key(a,b)] <= 11*t
            counts["marked pair tests"]+=1
        a,b=rng.sample(sorted(marks),2)
        reduced=j.copy()
        while True:
            changed=False
            for (s,t0),side in list(separations(reduced)):
                if side&boundary:
                    continue
                orig=nx.node_connected_component(g.subgraph(set(g)-{s,t0}),min(side))
                assert orig<u and not orig&boundary
                assert set(reduced)&orig==side
                assert all(partner[x] not in orig for x in orig&marks)
                for w in {a,b}&side:
                    for x in [s,t0]:
                        # True single-pole approaches to that gate must be cheap.
                        for p in nx.all_simple_paths(g.subgraph(orig|{x}),w,x):
                            assert len(p)-1<=t
                            counts["forced arm caps"]+=1
                if not side&{a,b}:
                    reduced.remove_nodes_from(side)
                    reduced.add_edge(s,t0)
                    assert nx.is_biconnected(reduced)
                    changed=True
                    counts["two-cuts compressed"]+=1
                    break
            if not changed:
                break
        counts["retained pieces"]+=1


def ladders():
    # All rungs cost L. Longest paths can zigzag. Adjacent end pairs
    # can use no more than two rungs. Check small actual instances.
    for n in range(4,10):
        l=n
        g=nx.Graph()
        for i in range(n-1):
            g.add_edge(i,i+1)
            g.add_edge(i+n,i+n+1)
        for i in range(n):
            nx.add_path(g,[i]+[2*n+i*l+j for j in range(l-1)]+[i+n])
        assert nx.is_biconnected(g)
        for i in range(n):
            assert max(len(p)-1 for p in nx.all_simple_paths(g,i,n+i))<=l+2*n
        a=0
        b=(n-1)+(n if n%2 else 0)
        assert max(len(p)-1 for p in nx.all_simple_paths(g,a,b))>=n*l+n-1
        counts["long ladder witnesses"]+=1


def arbitrary_marks():
    for g in nx.graph_atlas_g():
        if 3<=len(g)<=7 and nx.is_biconnected(g):
            run(g,4)
    for _ in range(36):
        g=nx.cycle_graph(11)
        for j in range(rng.randrange(6)):
            g.add_edge(*rng.sample(range(11),2))
        run(g,8)
    ladders()


if __name__=="__main__":
    arbitrary_marks()
    for k in sorted(counts):
        print(k,counts[k])
