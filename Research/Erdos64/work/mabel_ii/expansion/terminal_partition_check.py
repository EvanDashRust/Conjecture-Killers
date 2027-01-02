"""Test physical marking after cut replication and the critical-scale powers."""
from collections import Counter
from fractions import Fraction as F
import networkx as nx
from random import Random

rng=Random(8316426)
results=Counter()


def split(g, names, keep, marks, k, all_marks, families, leaves, j=0):
    terminals=(names&keep)-marks
    if len(terminals)<=k:
        leaves.append((keep-marks,marks))
        return
    f=g.subgraph(keep).copy()
    f.remove_edges_from([(x,y) for x,y in f.edges if x in marks and y in marks])
    assert f.subgraph(marks).size()==0
    for v in keep-marks:
        assert set(f[v])==set(g[v])
    _,tree=nx.approximation.treewidth_min_fill_in(f)
    owners=Counter()
    for x in terminals:
        owners[next(b for b in tree if x in b)]+=1
    candidates=[]
    for b in tree:
        if all(2*sum(owners[q] for q in comp)<=len(terminals)
               for comp in nx.connected_components(tree.subgraph(set(tree)-{b}))):
            candidates.append(b)
    assert candidates
    sep=set(min(candidates,key=lambda b:(len(b),tuple(sorted(b)))))
    groups=[set(),set()]
    for comp in nx.connected_components(f.subgraph(keep-sep)):
        assert 2*len(terminals&comp)<=len(terminals)
        group=0 if 4*len(terminals&groups[0])<len(terminals) else 1
        groups[group].update(comp)
    assert len(keep)==len(groups[0])+len(groups[1])+len(sep)
    assert sum(len((a&marks)|sep) for a in groups)<=len(marks)+2*len(sep)
    results['binary nodes']+=1
    results['old edges omitted']+=g.subgraph(marks).size()
    results['repeated marked sites']+=len(marks&sep)
    families.setdefault((j,(len(terminals)//k).bit_length()),[]).append((keep-marks,len(terminals)))
    all_marks.update(sep)
    for group in groups:
        assert 4*len(terminals&group)<=3*len(terminals)
        split(g,names,group|sep,marks&group|sep,k,all_marks,families,leaves,j+1)


def audit():
    for _ in range(140):
        m=rng.randint(8,32)
        q=nx.cycle_graph(m)
        for v in range(2,m):
            q.add_edge(0,v)
        for _ in range(m//3):
            q.add_edge(*rng.sample(range(m),2))
        parts={i:set() for i in q}
        n=0
        g=nx.Graph()
        homes=set()
        for i in q:
            v=rng.randint(1,5)
            g.add_nodes_from(range(n,n+v))
            g.add_edges_from((j,j+1) for j in range(n,n+v-1))
            parts[i].update(range(n,n+v))
            homes.add(rng.randrange(n,n+v))
            n+=v
        for x,y in q.edges:
            g.add_edge(rng.choice(sorted(parts[x])),rng.choice(sorted(parts[y])))
        marks={i for i in g if rng.random()<.055}
        cut=set(marks)
        groups=[]
        k=rng.randint(2,6)
        families={}
        split(g,homes,set(g),marks,k,cut,families,groups)
        for fam in families.values():
            used=set()
            for a,num in fam:
                assert not used & a
                used|=a
        gone={i for i in q if parts[i]&cut}
        survived=set()
        for group,labels in groups:
            assert not group&cut
            loc={i for i in q if parts[i]<=group}
            assert len(loc)<=k
            border=set().union(*(set(q[x]) for x in loc))-loc
            assert border<=gone
            assert all(parts[x]&labels for x in border)
            assert not loc&survived
            survived|=loc
            results['minor boundary hits']+=len(border)
        assert survived==set(q)-gone
        results['models']+=1


if __name__=='__main__':
    assert __debug__
    audit()
    for i in range(1,1001):
        delta=F(1,i+3)
        e=(delta/4)**2/10**5
        eta=e/8
        beta=1/(2+eta)
        q=1/(F(1,2)-e)
        assert beta*q>1+eta
        assert (2+eta)*(1-beta)==1+eta
        assert 0<F(1,4)<1-beta<beta*q
        results['rational endpoints']+=1
    for k,v in sorted(results.items()):
        print(k,v)
