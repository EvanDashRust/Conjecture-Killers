"""Deterministic structural controls on minors, cut charges and three-port transfers."""
import networkx as nx
from collections import Counter
from itertools import combinations,product
from random import Random

rng=Random(647884)
count=Counter()


def sample_decomposition(n):
    tree=nx.Graph()
    bags={0:set(range(4))}
    graph=nx.Graph()
    graph.add_nodes_from(range(4))
    order=4
    for i in range(1,n):
        # Includes a high-degree root. Keep some vertices through many levels.
        p=rng.randrange(i) if rng.randrange(3) else 0
        tree.add_edge(p,i)
        num=rng.randrange(1,min(5,len(bags[p]))+1)
        common=set(rng.sample(sorted(bags[p]),num))
        new=rng.randrange(1,6)
        bags[i]=common|set(range(order,order+new))
        order+=new
    for row in bags.values():
        graph.add_edges_from(combinations(sorted(row),2))
    return tree,bags,graph


def charges(bags,tree):
    return {i:len(b)+sum(len(b&bags[j]) for j in tree[i]) for i,b in bags.items()}


def model(graph):
    j=graph.copy()
    parts={v:{v} for v in graph}
    rounds=rng.randrange(len(graph)//2)
    for _ in range(rounds):
        u,v=rng.choice(sorted(j.edges))
        parts[u]|=parts.pop(v)
        j.add_edges_from((u,w) for w in list(j[v]) if w!=u)
        j.remove_node(v)
    for v in list(j):
        if len(j)>2 and rng.random()<.15:
            j.remove_node(v)
            parts.pop(v)
    return j,parts


def cut(tree,bags,j,k):
    locations={v:{i for i,s in bags.items() if v in s} for v in j}
    home={v:rng.choice(sorted(s)) for v,s in locations.items()}
    assert all(nx.is_connected(tree.subgraph(s)) for s in locations.values())
    assert all(locations[v]&locations[w] for v,w in j.edges)
    mass=Counter(home.values())
    chosen=set()
    order=nx.dfs_postorder_nodes(tree,0)
    parent=nx.dfs_predecessors(tree,0)
    for i in order:
        if mass[i]>k:
            chosen.add(i)
        elif i!=0:
            mass[parent[i]]+=mass[i]
    assert len(chosen)*(k+1)<=len(j)
    removed=set().union(*(bags[x] for x in chosen))
    replay=set()
    bill=len(removed)
    for cc in nx.connected_components(tree.subgraph(set(tree)-chosen)):
        part={v for v in set(j)-removed if home[v] in cc}
        assert len(part)<=k
        border=set().union(*(set(j[v]) for v in part))-part
        assert border<=removed
        physical=set().union(*(bags[u]&bags[v] for u in cc for v in tree[u] if v in chosen))
        assert border<=physical
        bill+=len(border)
        replay|=part
        count['pieces']+=bool(part)
        count['external occurrences']+=len(border)
    assert replay|removed==set(j)
    price=charges(bags,tree)
    assert bill<=sum(price[i] for i in chosen)
    assert bill**3*(k+1)**2<=len(j)**2*sum(v**3 for v in price.values())
    count['simultaneous scale tests']+=1


def projection():
    for _ in range(140):
        tree,bags,g=sample_decomposition(rng.randrange(6,37))
        j,parts=model(g)
        model_bags={i:{v for v,p in parts.items() if p&b} for i,b in bags.items()}
        assert all(len(model_bags[i])<=len(bags[i]) for i in tree)
        for i,k in tree.edges:
            assert all(parts[v]&bags[i]&bags[k] for v in model_bags[i]&model_bags[k])
            count['model edge intersections']+=1
        c=charges(bags,tree)
        m=charges(model_bags,tree)
        assert all(m[i]<=c[i] for i in tree)
        for k in [1,2,4,8,16,32,64]:
            cut(tree,model_bags,j,k)


def crossed():
    # Successive circuits merged at a cut cell that has two *disjoint*
    # tracks. Check every succession of swaps of the two outputs.
    for r in range(1,10):
        for options in product((0,1), repeat=r):
            g=nx.Graph()
            for i,o in enumerate(options):
                for z in (0,1):
                    seq=[(i,z)]
                    for h in range(rng.randrange(1,6)):
                        seq.append((i,z,h))
                    seq.append((i+1,z^o))
                    nx.add_path(g,seq)
            g.add_edge((0,0),(0,1))
            g.add_edge((r,0),(r,1))
            assert set(dict(g.degree()).values())=={2} and nx.is_connected(g)
            assert len(nx.cycle_basis(g))==1 and g.size()==len(g)
            count['joint four-port cycles']+=1


def private_forest():
    for g in nx.graph_atlas_g():
        if len(g)<4 or not nx.is_connected(g) or list(nx.bridges(g)):
            continue
        for z in g:
            f=g.subgraph(set(g)-{z})
            if max(dict(f.degree()).values())>3:
                continue
            r=f.copy()
            r.remove_edges_from(list(nx.bridges(r)))
            h=nx.quotient_graph(f,list(nx.connected_components(r)))
            assert nx.is_forest(h)
            for part in h:
                if len(part)>1:
                    assert nx.is_biconnected(r.subgraph(part))
                if h.degree(part)==1:
                    assert set(part)&set(g[z])
                count['bridge components']+=1
    for _ in range(200):
        r=rng.randint(3,17)
        m=rng.randint(2,r*2)
        graph=nx.MultiGraph()
        real=nx.Graph()
        for k in range(m):
            a,b=rng.sample(range(r),2)
            path=[a]+[(k,u) for u in range(rng.randint(4,8))]+[b]
            nx.add_path(real,path)
            graph.add_edge(a,b,key=k,cost=len(path)-1)
        if not nx.is_forest(graph):
            cyc=nx.find_cycle(graph)
            lifted=real.subgraph({v for e in cyc for v in e[:2]}|
                {v for v in real if isinstance(v,tuple) and v[0] in {e[2] for e in cyc}})
            assert nx.is_connected(lifted) and set(dict(lifted.degree()).values())=={2}
            assert lifted.size()==sum(graph[a][b][k]['cost'] for a,b,k in cyc)
            count['projected digons']+=len(cyc)==2
            count['lifted single circuits']+=1


if __name__=='__main__':
    assert __debug__
    projection()
    crossed()
    private_forest()
    for k,v in sorted(count.items()):
        print(k,v)
