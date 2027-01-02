"""Private entrances and labels for puncture_prices.md."""
from random import Random
from itertools import product
from collections import Counter
import networkx as nx

rng=Random(640047)
cnt=Counter()


def words():
    for seq in product(range(3),repeat=9):
        left=0
        used=set()
        spans=[]
        while left<len(seq):
            prev={}
            for i in range(left,len(seq)):
                y=seq[i]
                if y in used:
                    continue
                if y in prev:
                    spans.append((prev[y],i))
                    used.add(y)
                    left=i+1
                    break
                prev[y]=i
            else:
                break
        assert sum(x not in used for x in seq)<=(len(used)+1)*len(set(seq))
        assert all(p[1]<q[0] for p,q in zip(spans,spans[1:]))
        assert len(set(seq[a] for a,b in spans))==len(spans)
        cnt['label strings']+=1


def gates():
    # Verified inequality for every discrete time with an unpaid set.
    for c in (1,3,8,100):
        for m in range(40*c,200*c,c):
            d=m//(10*c)
            for x in range(0,4*m,c):
                y=max(m//2-x,(x+c-1)//c-d)
                assert 8*c*y>=m+x
                cnt['clock layers']+=1


def branch():
    for trial in range(150):
        G=nx.cycle_graph(8)
        for _ in range(3):
            G.add_edge(*rng.sample(range(8),2))
        # Keep the opening after deletion of three distinct actual contacts.
        for t,u in zip((-1,-2,-3),rng.sample(range(8),3)):
            G.add_edge(t,u)
        H=nx.contracted_nodes(G,-2,-3,self_loops=False)
        paths=list(nx.all_simple_paths(H,-1,-2))
        covered=set()
        for p in paths:
            covered.update(frozenset((x,y)) for x,y in zip(p,p[1:]))
        for a,b in H.edges:
            if min(a,b)<0:
                continue
            if all(any(nx.has_path(H.subgraph(set(H)-{v}),s,t)
                       for t in (-1,-2) if t!=v for s in (a,b) if s!=v) for v in H):
                assert frozenset((a,b)) in covered
                cnt['possible prescribed links']+=1


if __name__=="__main__":
    words()
    gates()
    branch()
    assert cnt['possible prescribed links']>1000
    for k,v in sorted(cnt.items()):
        print(k,v)
