"""Cycle correction and one restored passage. No claim of full open degrees."""
from collections import Counter
from itertools import combinations, pairwise, product
import networkx as nx


def pow2(n):
    return n>=4 and n&(n-1)==0


def cycle_test(t,e,f,g,counts):
    data=[]
    for site in e:
        h=nx.node_connected_component(t,site)
        x,=h.intersection(f)
        y,=h.intersection(g)
        tree=nx.bfs_tree(t,site).subgraph(h).to_undirected()
        a=nx.shortest_path(tree,site,x)
        b=nx.shortest_path(tree,site,y)
        d=len(set(a)&set(b))-1
        assert a[:d+1]==b[:d+1]
        data.append((a,b,d))
    (a,b,i),(c,d,j)=data
    for v1,v2 in [(['v'],['g']),(['f'],['v']),(['f'],['g'])]:
        p=a+v1+c[::-1]
        q=b+v2+d[::-1]
        ring=a[i:]+v1+c[j:][::-1]+d[j+1:]+v2+b[i+1:][::-1]
        z=t.copy()
        nx.add_path(z,[a[-1]]+v1+[c[-1]])
        nx.add_path(z,[b[-1]]+v2+[d[-1]])
        assert nx.is_simple_path(z,p) and nx.is_simple_path(z,q)
        assert len(ring)==len(set(ring)) and all(z.has_edge(u,w) for u,w in pairwise(ring+[ring[0]]))
        assert len(ring)==len(p)+len(q)-2-2*(i+j)
        counts["cycles"]+=1
        counts["nonzero stems"]+=int(i+j>0)
    counts["cuts"]+=1


def masks(counts):
    # Complete classification of 4-level membership for prices from 2 to 6.
    # Codes 0,1,2 mean absent, restored only, measured (also restored).
    states=[(set(i+2 for i,x in enumerate(m) if x==2),
             set(i+2 for i,x in enumerate(m) if x))
            for m in product(range(3),repeat=5) if 2 in m]
    for (a,j),(c,k) in product(states,repeat=2):
        if any(pow2(x+y) for x in a for y in k) or any(pow2(x+y) for x in c for y in j):
            continue
        counts["pairs"]+=1
        if any(pow2(x+y) for x in j for y in k):
            counts["invalid double visits"]+=1
        for a1,j1,c1 in [(a,j,c),(c,k,a)]:
            bad={x for x in a1 if any(pow2(x+y) for y in j1)}
            assert bad <= (a1-c1)
            counts['reflected sites']+=len(bad)


def main():
    counts=Counter()
    for graph in nx.graph_atlas_g():
        if len(graph)<4 or min(dict(graph.degree()).values())<3 or nx.node_connectivity(graph)<3:
            continue
        for e in graph.edges():
            if any(graph.degree(x)!=3 for x in e):
                continue
            for f,g in combinations(sorted(set(graph.edges())-{e}),2):
                t=graph.copy()
                t.remove_edges_from([e,f,g])
                if not nx.is_connected(t):
                    cycle_test(t,e,f,g,counts)
    masks(counts)
    # All reference lengths 0,1,2 at eight transitions, all allowable stems.
    for u in product([0,1,2],repeat=8):
        if any(x==y==0 for x,y in pairwise(u)):
            continue
        for d in product(*(range(a+1) for a in u)):
            costs=[sum(u[:i]) for i in range(9)]
            coords=[costs[i]+b for i,b in enumerate(d)]
            assert coords==sorted(coords)
            assert max(Counter(coords).values())<=3
            counts["coordinate lists"]+=1
    print(sorted(counts.items()))


if __name__=="__main__":
    main()
