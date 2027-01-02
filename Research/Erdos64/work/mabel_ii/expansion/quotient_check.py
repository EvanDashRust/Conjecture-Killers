"""Cut and branching controls for quotient_core.md."""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(64835)
counts = Counter()


def prune(g, a, r, deg):
    assert nx.girth(g)>2*r
    items={}
    masses={}
    for v in a:
        for u in g[v]:
            path={u:[v,u]}
            queue=deque([u])
            forest=set()
            while queue:
                w=queue.popleft()
                if len(path[w])<=r+1:
                    forest.add(w)
                if len(path[w])>2*r:
                    continue
                for z in g[w]:
                    if z!=v and z not in path:
                        path[z]=path[w]+[z]
                        queue.append(z)
            items[v,u]=path
            masses[v,u]=forest

    left=set(a)
    paid=set()
    trees=set()
    treebill=low=lost=0
    while left:
        def useful(x,y):
            return bool(set(items[x,y])&left)
        cand=[x for x in sorted(left) if sum(useful(x,y) for y in g[x])<deg]
        if not cand:
            break
        v=rng.choice(cand)
        for u in g[v]:
            if useful(v,u):
                continue
            cut=masses[v,u]&a
            if cut:
                w=min(cut,key=lambda t:(len(items[v,u][t]),t))
                assert w not in left and w not in paid
                assert not(set(items[v,u][w][1:-1])&a)
                paid.add(w)
                counts['earlier center charges']+=1
            else:
                t=masses[v,u]
                assert not t&trees
                trees|=t
                if len(t)<2**(r-1):
                    assert any(g.degree(w)<3 for w in t)
                    low+=1
                else:
                    treebill+=1
                counts['disjoint tree charges']+=1
        left.remove(v)
        lost+=g.degree(v)
    assert lost<=deg*len(a-left)+treebill+low
    assert treebill*2**(r-1)<=len(g)
    assert low<=sum(g.degree(v)<3 for v in g)
    if left:
        assert deg>=3
        counts['retained systems']+=1
        def paths(seq,steps):
            if not steps:
                yield seq
                return
            u=seq[-1]
            for v in g[u]:
                if len(seq)>1 and seq[-2]==v:
                    continue
                targets=set(items[u,v])&left
                if targets:
                    w=min(targets,key=lambda t:(len(items[u,v][t]),t))
                    yield from paths(seq+items[u,v][w][1:],steps-1)
        l=2 if nx.girth(g)>8*r else 1
        if nx.girth(g)>4*r*l:
            routes=list(paths([min(left)],l))
            assert len(routes)>=(deg-1)**l
            assert len(routes)==len({p[-1] for p in routes})
            assert all(len(p)==len(set(p)) for p in routes)
            counts['distinct endpoints']+=len(routes)
    else:
        assert sum(g.degree(x) for x in a)<=deg*len(a)+len(g)/2**(r-1)+low
    counts['prunings']+=1


def stress():
    fixtures=[nx.petersen_graph(),nx.heawood_graph(),nx.desargues_graph()]
    for rep in range(14):
        g=nx.balanced_tree(2,5)
        for j in range(12):
            x,y=rng.sample(sorted(g),2)
            if not nx.has_path(g,x,y) or nx.shortest_path_length(g,x,y)>=9:
                g.add_edge(x,y)
        fixtures.append(g)
    for g in fixtures:
        girth=nx.girth(g)
        for r in [1,2,3,4]:
            if 2*r>=girth:
                continue
            for i in range(16):
                a=set(rng.sample(sorted(g),rng.randint(1,len(g))))
                prune(g,a,r,rng.randint(3,6))
        if girth>4 and min(dict(g.degree()).values())>=3:
            prune(g,set(g),1,3)


def scales():
    for i in range(4,504):
        delta=F(1,i)
        e=(delta/4)**2/10**5
        beta=F(1,2)+e
        eta=e/8
        q=1/(1-beta)
        c=i
        b=(1+1/(1+eta))/2
        d=(b*q-1)/4
        l=int(2*(c+1)/d)+1
        gamma=min((1-(1+1/b)/(2+eta))/2, d/(2*c),b/(8*c*l))
        rho=1-gamma
        assert b*((2+eta)*rho-1)>1
        assert b*rho*q-1-c*gamma>2*d
        assert 8*c*gamma*l<2*b
        assert d*l>c
        assert 2/(1+eta)<2*(1-eta/4)
        counts['strict rational parameters']+=1


def lift():
    for i in range(140):
        j=nx.random_regular_graph(3,12,seed=rng)
        g=nx.Graph()
        for t in j.nodes:
            g.add_edges_from(combinations([(t,z) for z in range(rng.randint(4,15))],2))
        for u,v in j.edges:
            for _ in range(rng.randrange(1,5)):
                g.add_edge((u,rng.randrange(3)),(v,rng.randrange(3)))
        for q in range(20):
            chosen=set(rng.sample(sorted(j),rng.randint(1,len(j))))
            inside={v for v in chosen if set(j[v])-chosen}
            names={v for v in g if v[0] in chosen}
            bad={v for v in names if set(g[v])-names}
            assert len(bad)<=3*len(inside) and {v[0] for v in bad}==inside
            counts['internal exposure tests']+=1


if __name__=='__main__':
    assert __debug__
    stress()
    lift()
    scales()
    for k,v in sorted(counts.items()):
        print(k,v)
