"""Independent finite controls for two-price grouping and prescribed visits.

Run python -B expander_two_prices_checks.py with NetworkX.
"""
from fractions import Fraction as Q
from random import Random
from collections import Counter
from itertools import combinations
import networkx as nx


def passage_checks():
    rng = Random(433118)
    stats = Counter()
    for g in nx.graph_atlas_g():
        if not (3 <= len(g) <= 5 and nx.is_biconnected(g)):
            continue
        for v,w in g.edges:
            g[v][w]["cost"]=rng.randint(1,45)
            g[v][w]["charge"]=rng.randrange(20)
        cycles=list(nx.simple_cycles(g))
        def price(p):
            return nx.path_weight(g,p,"cost")
        def value(p):
            return nx.path_weight(g,p,"charge")
        circ=max(price(c+[c[0]]) for c in cycles)
        for x,y in combinations(g,2):
            paths=list(nx.all_simple_paths(g,x,y))
            for cycle in cycles:
                D=set(cycle)
                def approaches(root):
                    if root in D:
                        return [[root]]
                    return [path for dest in D for path in nx.all_simple_paths(g,root,dest)
                            if set(path[:-1]).isdisjoint(D)]
                pairs=[(P,R) for P in approaches(x) for R in approaches(y)
                       if set(P).isdisjoint(R)]
                P,R=min(pairs,key=lambda pair: price(pair[0])+price(pair[1]))
                assert 2*max(price(P),price(R))<=3*circ
                i=cycle.index(P[-1])
                row=cycle[i:]+cycle[:i]
                j=row.index(R[-1])
                arcs=[row[:j+1],[row[0]]+row[j:][::-1]]
                best=max(arcs,key=value)
                path=P[:-1]+best+R[-2::-1]
                assert path in paths and price(path)<=4*circ
                assert 2*value(path)>=value(cycle+[cycle[0]])
                stats["prescriptions"]+=1
                stats["both nontrivial"]+=(len(P)>1 and len(R)>1)
                stats["asymmetric"]+=(value(arcs[0])!=value(arcs[1]))
    print("Actual charged visits",dict(stats))


def capacity_bounds():
    checks=0
    for j in range(1,120):
        rho=Q(1,6)+(Q(1,5)-Q(1,6))*j/120
        theta=(rho+Q(1,5))/2
        gamma=(theta+Q(1,5))/2
        lam=(rho+1-5*rho)/2
        mu=(rho+max(lam,1-4*rho-lam))/2
        nu=(rho+mu)/2
        for i in range(41):
            y=2*rho+(Q(1,2)*(1-rho)-2*rho)*i/40
            x=y-rho
            assert 0<lam<mu<nu<rho<theta<gamma
            assert lam+mu>1-2*y
            assert theta+y<1+gamma
            assert 1-mu-y<y+lam
            assert x+max(lam,nu)<y
            assert 2*x+max(nu,2*lam)<2*y
            assert 1-y < 1+gamma+y-2*x-max(nu,2*lam)-theta
            checks+=1
    print("Rational shelf and bin tests",checks)


def incidence_tests():
    rng=Random(556831)
    out=Counter()
    for _ in range(100):
        base=nx.random_labeled_tree(50,seed=rng)
        graph=nx.Graph()
        for j,(x,y) in enumerate(base.edges):
            graph.add_edge(x,50+j)
            graph.add_edge(50+j,y)
        # Add extra leaves at class nodes to permit distinct simultaneous visits.
        for i in base:
            for _ in range(rng.randrange(1,7)):
                graph.add_edge(i,graph.order())
        sites=set(graph)-set(base)
        trials=[]
        used=set()
        for turn in range(140):
            x,y=rng.sample(sorted(sites),2)
            p=nx.shortest_path(graph,x,y)
            if (set(p)&sites).isdisjoint(used):
                trials.append(p)
                used|=set(p)&sites
        external=set(rng.sample(sorted(sites),rng.randrange(1,8)))
        terminals=external|{p[i] for p in trials for i in (0,-1)}
        root=next(iter(terminals))
        hull=graph.subgraph(set().union(*(set(nx.shortest_path(graph,root,v))
                                       for v in terminals)))
        special={v for v in hull if hull.degree(v)>2 or v in terminals}
        flagged=(special|(set().union(*(set(hull[v]) for v in special&sites))))&set(base)
        visits=Counter(v for p in trials for v in p if v in base)
        assert all(a==1 or v in flagged for v,a in visits.items())
        assert sum(visits[v] for v in flagged) <= 10*(len(trials)+len(external))
        for v in set(visits)-flagged:
            assert hull.degree(v)==2
            assert not (set(hull[v])&external)
        out["families"]+=1
        out["runs"]+=len(trials)
        out["repeated class centers"]+=sum(a>=2 for a in visits.values())
    print("Tree contact tests",dict(out))


def weighted_steps():
    rng=Random(71549)
    total=0
    for h in range(1,10):
        for _ in range(8):
            # Geometry supplied separately. Each synthetic offer has
            # two real offsets and the optional all-internal setting.
            A,B,btop=4096,131072,1000000
            width=100*h*h*B
            charges=0
            pending=[[] for _ in range(6)]
            baseline=0
            while width<100*h*h*btop:
                key=rng.choice([0,1,2,3,4,5])
                p=rng.randint(A*(1<<key),B)
                a=rng.randint(-B,B)
                cost=1<<key
                bucket=pending[key]
                bucket.append((a,p))
                charges+=cost
                if len(bucket)<h*h:
                    continue
                pos={(0,0):0}
                aa=pp=0
                for j,(f,v) in enumerate(bucket,1):
                    aa,pp=(aa+f)%h,(pp+v)%h
                    if (aa,pp) in pos:
                        i=pos[aa,pp]
                        break
                    pos[aa,pp]=j
                gain=sum(v for f,v in bucket[i:j])
                baseline+=sum(f for f,v in bucket[i:j])
                assert gain%h==0 and gain<=width and baseline%h==0
                width+=gain
                del bucket[i:j]
            assert charges <= width/A + 64*h*h
            total+=1
    print("Adaptive weighted steps",total)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    passage_checks()
    capacity_bounds()
    incidence_tests()
    weighted_steps()
