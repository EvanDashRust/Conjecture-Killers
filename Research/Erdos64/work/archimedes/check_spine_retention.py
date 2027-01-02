"""Test the layer deletion and excess-charge accounting, including large connector degrees."""
from collections import Counter
from fractions import Fraction
from random import Random
import networkx as nx

rng=Random(648903)
count=Counter()


def cut_tree():
    # Nodes >= 0 are ordinary joints. Negative nodes are (multi-gate) connector blocks.
    for _ in range(400):
        root=0
        tree=nx.DiGraph()
        tree.add_node(root)
        nodes=[root]
        tags={}
        cut=set()
        for j in range(1,rng.randrange(10,90)):
            block=-j
            vertex=rng.choice(nodes)
            tree.add_edge(vertex,block)
            tags[block]=set(rng.choices(range(300),k=rng.randrange(8)))
            for _ in range(rng.choice([1,1,1,1,1,2,3,10,40])):
                son=len(nodes)
                nodes.append(son)
                tree.add_edge(block,son)
            if rng.randrange(2):
                cut.add(block)
        special={v for v in nodes if tree.out_degree(v)!=1 or v==0 or rng.randrange(7)==0}
        cut.update(b for b in tree if b<0 and
                   (tree.out_degree(b)>1 or (set(tree.predecessors(b))|set(tree[b]))&special))
        depth={}
        for v in nx.topological_sort(tree):
            depth[v]=(depth[next(tree.predecessors(v))] if v else 0)+(v in cut)
        # A deleted block leaves all its gates, with no connection between them.
        w={b:1+tree.degree(b)+len(tags[b]) for b in cut}
        width=rng.randrange(2,15)
        bills=[sum(a for b,a in w.items() if depth[b]%width==i) for i in range(width)]
        r=bills.index(min(bills))
        assert bills[r]*width<=sum(w.values())
        omitted={b for b in cut if depth[b]%width==r}
        undirected=tree.to_undirected()
        retained=undirected.subgraph(set(tree)-omitted)
        losses=set().union(*(set(undirected[b]) for b in omitted))
        assert all(v>=0 for v in losses)
        assert len(losses)+len(set().union(*(tags[b] for b in omitted)))<=bills[r]
        for b in omitted:
            assert len({min(nx.node_connected_component(retained,v))
                        for v in undirected[b]})==len(undirected[b])
        levels={}
        marks={}
        for v in nx.topological_sort(tree):
            if v in omitted:
                continue
            p=next(tree.predecessors(v),None)
            levels[v]=(levels.get(p,0))+(v in cut)
            marks[v]=(marks.get(p,0))+(v in cut or v in special)
            assert levels[v]<width and marks[v]<=2*width+1
        count["residue decompositions"]+=1
        count["removed blocks"]+=len(omitted)
        count["retained deep sites"]+=sum(1 for v,h in levels.items() if h>=3)


def accounting():
    for _ in range(20000):
        n=rng.randrange(2,90)
        charges=[rng.randrange(30) for _ in range(n)]
        base=rng.randrange(9)
        parent=sum(charges)+rng.randrange(7)
        children=[a+1 for a in charges]
        assert sum(max(0,x-base-1) for x in children)<=max(0,parent-base)
        d=rng.randrange(50,5000)
        z=sum(charges)
        bad=sum(1 for w in charges if w>d/100)
        assert bad*d<=100*z
        # Each discarded subtree and each retained piece cost at most one payment.
        r=rng.randrange(n//10+1)
        assert 9*n*d<=10*max(n-bad-r,0)*d+1000*z
        count["loss allocations"]+=1
    for h in range(2,61):
        # Fixed thresholds are chosen independently of branch order.
        c=Fraction(1,h)
        eps=c/32
        for n in range(10000,18000,43):
            assert c*n/8+2*eps*(n+1)+4+c*n/2<c*n
            count["exposure slacks"]+=1


if __name__=='__main__':
    cut_tree()
    accounting()
    for k in sorted(count):
        print(k,count[k])
