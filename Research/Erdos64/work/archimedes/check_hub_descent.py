"""Controls for proper-excursion packing, common-exterior forests and incidence roots."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng=Random(64875)
cnt=Counter()


def all_supports(g,inc):
    paths=set()
    for x,y in combinations(inc,2):
        for u in inc[x]:
            for v in inc[y]:
                for p in nx.all_simple_paths(g,u,v):
                    paths.add(sum(1<<z for z in p))
    return paths


def packing(supports,n):
    sums={0:0}
    for p in supports:
        for mask,cost in list(sums.items()):
            if mask&p==0:
                sums[p|mask]=max(sums.get(p|mask,0),cost+1)
    q=max(sums.values())
    y=min((v for v in range(1<<n) if all(v&p for p in supports)),key=int.bit_count)
    assert q<=y.bit_count()<=2*q
    return {v for v in range(n) if y&(1<<v)}


def rooted(g,marks):
    # Hub names are tracked separately from multiplicities.
    tree=nx.Graph()
    tree.add_nodes_from(g)
    for j,b in enumerate(nx.biconnected_components(g)):
        tree.add_edges_from((-j-1,x) for x in b)
    root=min(g)
    t=nx.bfs_tree(tree,root)
    order=list(t)
    desc={v:{w for w in nx.descendants(t,v)|{v} if w>=0} for v in order}
    score={v:sum(marks[u] for u in desc[v]) for v in order}
    if score[root]<3:
        return
    v=next(i for i in reversed(order) if score[i]>=3)
    C=desc[v].copy()
    p=v
    if v<0:
        p=next(t.predecessors(v))
        C.add(p)
        cnt['central block']+=1
    else:
        cnt['central site']+=1
    assert nx.is_connected(g.subgraph(C))
    assert all(u==p or set(g[u])<=C for u in C)
    for w in t.successors(v):
        assert score[w]<=2
        keep=desc[w]|{v if v>=0 else w}
        assert nx.is_connected(g.subgraph(keep))
        assert all(u==(v if v>=0 else w) or set(g[u])<=keep for u in keep)
        cnt['small branches']+=1


def tests():
    for _ in range(1200):
        n=rng.randint(2,9)
        g=nx.random_labeled_tree(n,seed=rng)
        for _ in range(rng.randrange(5)):
            g.add_edge(*rng.sample(range(n),2))
        l=rng.randrange(2,7)
        inc={i:set(rng.sample(range(n),rng.randint(1,3 if n>2 else n)))
             for i in range(l)}
        supp=all_supports(g,inc)
        s=packing(supp,n)
        cnt['cover tests']+=1
        D=min(map(int.bit_count,supp))+1
        vals=[]
        for x in inc:
            best=min(nx.shortest_path_length(g,v,u)+1 for v in inc[x] for u in s)
            vals.append(best)
        assert sum(2*v<D for v in vals)<=len(s)
        for c in nx.connected_components(g.subgraph(set(g)-s)):
            names=[x for x in inc if inc[x]&c]
            assert len(names)<=1
            rooted(g.subgraph(c),{v:len(s&set(g[v])) for v in c})
            cnt['one-name children']+=1
        rooted(g,{v:sum(v in h for h in inc.values()) for v in g})


def forest():
    # Recover a simple physical circuit from mixed projected offers.
    for _ in range(1200):
        t=rng.randint(1,14)
        labels=list(range(t+1,t+8))
        root=t
        projected=nx.MultiGraph()
        real=nx.Graph()
        bank=100000
        real.add_edges_from((x,bank) for x in labels)
        z=200
        for i in range(t+1):
            u,v=rng.sample(range(t+1),2)
            x=u if u!=root else rng.choice(labels)
            y=v if v!=root else rng.choice(labels)
            projected.add_edge(u,v,mid=z)
            real.add_edges_from([(x,z),(z,y)])
            z+=1
        p=nx.find_cycle(projected)
        edges=[]
        for a,b,j in p:
            m=projected[a][b][j]['mid']
            edges.extend((m,w) for w in real[m])
        h=nx.Graph(edges)
        odd=[v for v,d in h.degree if d==1]
        assert len(odd) in [0,2]
        if odd:
            assert set(odd)<=set(labels)
            h.add_edges_from((a,bank) for a in odd)
            cnt['one exterior used']+=1
        assert nx.is_connected(h) and all(d==2 for _,d in h.degree)
        assert all(real.has_edge(*e) for e in h.edges)
        cnt['actual circuit lifts']+=1


if __name__=='__main__':
    tests()
    forest()
    for k in sorted(cnt):
        print(k,cnt[k])
