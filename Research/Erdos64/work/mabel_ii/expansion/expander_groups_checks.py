"""Order-free checks for the light incidence groups and the three-rail example.

Use python -B expander_groups_checks.py with NetworkX from this folder.
All incidence tests and weighted cycle tests actually use the displayed graphs.
"""
from collections import Counter
from fractions import Fraction as Q
from random import Random
import networkx as nx


def snake(m):
    g=nx.Graph()
    left,right=(0,0),(2*m+1,0)
    active={frozenset(e) for e in [
        (left,(2,1)),((2*m-1,1),right),
        *[((2*j-1,0),(2*j,0)) for j in range(1,m+1)],
        *[((2*j-1,1),(2*j+2,1)) for j in range(1,m)]
    ]}
    rails=[[left] for i in range(3)]
    for i in range(1,2*m+1):
        alt=((i-1)//2)%2
        lane=1+(alt if i%2==0 else 1-alt)
        rails[0].append((i,0))
        rails[lane].append((i,1))
        g.add_edge((i,1),(i,0),cost=3,kind='rung')
    K=6
    A=13*K*m
    B=1001*A*A
    modulus=3*B
    def phi(x):
        if x==left:
            return 0
        return m if x==right or x[0]%2==0 else 0
    for rail in rails:
        rail.append(right)
        for a,b in zip(rail,rail[1:]):
            cheap=frozenset((a,b)) in active
            cost=3*(phi(b)-phi(a)+(0 if cheap else modulus))
            if cheap:
                assert cost==3*m
            else:
                assert cost>=3*(modulus-m)
            g.add_edge(a,b,cost=cost,kind='cheap' if cheap else 'high')
    assert nx.node_connectivity(g)==3
    assert set(dict(g.degree).values())=={3}
    light=nx.Graph([(a,b) for a,b,data in g.edges(data=True) if 2*data['cost']<A])
    assert nx.is_tree(light) and max(dict(light.degree).values())==2
    d=3*((2*m+1)*m+2*m)
    assert nx.shortest_path_length(g,left,right,'cost')==d
    assert d>m*m and d<A*A
    for i in range(2*m+1):
        assert nx.cut_size(g,[v for v in g if v[0]<=i])==3
    count=0
    if m<=6:
        for p in nx.simple_cycles(g):
            count+=1
            low=min(p,key=lambda x:x[0])
            high=max(p,key=lambda x:x[0])
            fields=[g[a][b] for a,b in zip(p,p[1:]+p[:1])]
            price=sum(row['cost'] for row in fields)
            mass=sum(row['kind']=='high' for row in fields)
            rungs=sum(row['kind']=='rung' for row in fields)
            residue=6*(phi(high)-phi(low))+3*rungs
            assert price==3*mass*modulus+residue
            assert price%3==0 and abs(residue)<=12*m
        assert K*12*m<A<B<3*modulus-K*12*m
    return count


def incidence():
    # Bipartite graphs with clusters of chosen centers. Cover the
    # incidences including every contact participating in a tested union.
    rng=Random(1139667)
    count=Counter()
    for trial in range(80):
        length=rng.randrange(27,80)
        r=rng.randrange(1,5)
        g=nx.cycle_graph(2*length)
        for i in range(20):
            base=rng.randrange(g.order())
            name=g.order()
            for step in range(rng.randrange(2,18)):
                g.add_edge(base,name)
                base,name=name,name+1
        colors=nx.bipartite.color(g)
        classes={v for v in g if colors[v]==0}
        remaining=g.copy()
        groups=[]
        while remaining:
            root=max(remaining,key=remaining.degree)
            block=set(nx.single_source_shortest_path_length(remaining,root,r))
            h=remaining.subgraph(block)
            assert nx.is_tree(h)
            if block&classes:
                groups.append(block&classes)
            remaining.remove_nodes_from(block)
        shared=[]
        for group in groups:
            used={w for v in group for w in g[v]}
            adjacency=g.subgraph(group|used)
            assert nx.is_tree(adjacency) and nx.diameter(adjacency)<=2*r+2
            shared.append(used)
        for _ in range(10):
            take={i for i in range(len(groups)) if rng.randrange(4)}
            W=nx.Graph()
            for i in take:
                W.add_edges_from([(('group',i),('site',v)) for v in shared[i]])
            for cycle in nx.cycle_basis(W):
                count["cycles"]+=1
                a=sum(v[0]=='group' for v in cycle)
                assert a*(2*r+2)>=2*length
            count["families"]+=1
        count["original groups"]+=len(groups)
    return dict(count)


def scales():
    tested=0
    for i in range(1,500):
        gamma=Q(1,5)+Q(i,10000)
        theta=(gamma+Q(1,5))/2
        rho=(theta+Q(1,5))/2
        # A fixed grid avoids a test-count explosion near the endpoint.
        for j in range(100):
            y=theta+Q(j,100)*(1-theta)
            x=y-rho
            assert 0<x<y
            if y<=Q(2,5):
                assert 2*x<y
                assert 3*x < 1+gamma
            elif y<=Q(1,2):
                lo=1-2*y
                nu=(lo+(y-x))/2
                zeta=(nu-lo)/2
                assert lo+zeta<nu<y-x
                assert 2*x+nu<2*y<=1
                upper=1+gamma+y-2*x-nu-theta
                b=(1-y+upper)/2
                assert x<1-y<b<upper
                assert x<3*y-1
            else:
                assert 1-y<y
            tested+=1
    return tested


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Cubic examples",8,"enumerated simple cycles",
          sum(snake(n) for n in (3,4,5,6,10,20,50,100)))
    print("Incidence overlap",incidence())
    print("Exact scale checks",scales())
