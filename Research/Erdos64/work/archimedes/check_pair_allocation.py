"""Exhaustive controls for physical rerouting, Hall concentration and the cut tree."""
from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx

rng = Random(640221)
cnt = Counter()


def partitions(n):
    def add(x):
        if len(x) == n:
            if max(x):
                yield x
            return
        for g in range(max(x)+2):
            yield from add(x+(g,))
    yield from add((0,))


def trivial(f, labels):
    return len({f[i] for i in labels}) <= 1


def concentration():
    for t in range(3, 8):
        labels = set(range(t))
        edges = list(combinations(labels, 2))
        perms = list(partitions(t))
        cuts = {p:{(i,j) for i,j in edges if p[i]!=p[j]} for p in perms}
        for _ in range(900):
            F = set(rng.sample(edges, rng.randint(1, len(edges))))
            a = rng.choices(perms, k=7)
            b = rng.choices(perms, k=6)
            d = [(f,g) for f,g in product(a,b) if cuts[f]&cuts[g] <= F]
            if not d:
                continue
            adj = {x:{y for y in labels if tuple(sorted((x,y))) in F}
                   for x in labels}
            for k in range(1,t):
                low = {x for x in labels if len(adj[x]) <= k}
                if len(low) <= 2*k:
                    continue
                cnt["applicable asymmetric tests"] += 1
                if 2*sum(trivial(f,low) for f in a)*len(b) >= len(d):
                    continue
                f = max((f for f in a if not trivial(f,low)),
                        key=lambda p:sum(cuts[p]&cuts[g] <=F for g in b))
                i,j=next(e for e in sorted(cuts[f]-F) if set(e)<=low)
                c = adj[i] | adj[j]
                assert len(c)<=2*k
                assert all(trivial(g,labels-c) for g in b if cuts[f]&cuts[g] <=F)
                assert 2*sum(trivial(g,labels-c) for g in b)*len(a) >= len(d)
                cnt["second-side common sets"] += 1
        if t <= 6:
            for f,g in product(perms,repeat=2):
                cross = cuts[f]&cuts[g]
                assert cross
                for h in set.intersection(*map(set,cross)):
                    assert trivial(f,labels-{h}) or trivial(g,labels-{h})
                    cnt["star tests"] += 1
                if len(cross)==1:
                    i,j=next(iter(cross))
                    assert ((trivial(f,labels-{i}) and trivial(g,labels-{j}))
                            or (trivial(f,labels-{j}) and trivial(g,labels-{i})))
                    cnt["singleton orientations"] += 1


def passage_masks(g,x,y,a,chambers):
    ids = {z:i for i,c in enumerate(chambers) for z in c}
    masks = set()
    for p in nx.all_simple_paths(g,x,y):
        if a in p:
            masks.add(frozenset(ids[z] for z in p if z in ids))
    for m in masks:
        assert any(k<=m and len(k)<=2 for k in masks)
        if len(m)>2:
            cnt["reroutes from three or more"] += 1
    cnt["tested mask families"] += 1
    return masks


def fan_lists():
    # Random chambers may have their two access sites separated by an internal cut.
    for _ in range(130):
        n=rng.randint(3,5)
        g=nx.Graph()
        g.add_nodes_from(range(5))
        chambers=[]
        for j in range(n):
            z=len(g)
            c=list(range(z,z+rng.randint(1,3)))
            g.add_nodes_from(c)
            g.add_edges_from(zip(c,c[1:]))
            g.add_edge(0,c[0])
            g.add_edge(1,c[-1])
            g.add_edge(rng.choice([2,3,4]),rng.choice(c))
            chambers.append(c)
        for _ in range(5):
            g.add_edge(*rng.sample(list(g)[2:],2))
        for a in [2,3,4]:
            passage_masks(g,0,1,a,chambers)
    # A same-chamber revisit occurs on an actual cycle, so "proper B" need
    # not give the stronger whole-chamber avoidance premise at the same pair.
    g=nx.Graph()
    c=[5,6,7]
    g.add_edges_from([(0,5),(5,1),(5,6),(6,7),(1,2),(2,7),(7,3),(3,4),(4,0)])
    assert nx.is_biconnected(g)
    s={0,1,2,3}
    assert not nx.has_path(g.subgraph(set(g)-set(c)),0,1)
    assert not nx.has_path(g.subgraph(set(g)-s),4,5)
    assert 4 not in s and 5 in c
    assert nx.is_connected(g.subgraph(c))
    cnt["first-hit-only counterexamples"] += 1


def products():
    for _ in range(400):
        b=rng.randint(1,8)
        chambers=set(range(b))
        weights=[rng.randint(1,6) for _ in range(b)]
        masks=[]
        for a in range(9):
            row={}
            for j in chambers:
                if rng.randrange(3):
                    row[j]=set(rng.sample(sorted(chambers-{j}),
                                          rng.randint(0,min(2,b-1))))
            masks.append(row)
        m=sum(weights[j] for row in masks for j in row)
        count=0
        best=0
        for bits in product(range(2),repeat=b):
            B={j for j,f in enumerate(bits) if f}
            selected=0
            na=0
            for row in masks:
                q=sum(weights[j] for j,v in row.items() if j in B and not v&B)
                selected+=q
                if q:
                    na+=1
            assert selected<=na*sum(weights[j] for j in B)
            count += selected * 2**(b-len(B))
            best=max(best,selected)
        assert 27*count>=4*m*3**b
        assert 27*best>=4*m
        cnt["joint product thinnings"]+=1


def cuts():
    for g in nx.graph_atlas_g():
        if len(g)<4 or not nx.is_biconnected(g):
            continue
        for w in range(1,len(g)-1):
            for a in combinations(g,w):
                A=set(a)
                if not nx.is_connected(g.subgraph(A)):
                    continue
                T=set(nx.node_boundary(g,A))
                R=set(g)-A-T
                if not R:
                    continue
                for c in nx.connected_components(g.subgraph(R)):
                    L=set(nx.node_boundary(g,c))
                    u=nx.node_connected_component(g.subgraph(set(g)-L),a[0])
                    assert set(nx.node_boundary(g,u))==L and L<=T
                    if rng.randrange(20):
                        continue
                    def cores(W):
                        h=g.subgraph(W|L)
                        return {f:set().union(*(set(p[1:-1]) for p in
                            nx.all_simple_paths(h,*f) if set(p[1:-1])<=W))
                            for f in combinations(sorted(L),2)}
                    uc,vc=cores(u),cores(c)
                    for x,y in product(A,c):
                        assert any(x in uc[f] and y in vc[f] for f in uc)
                        cnt["rooted compatible requests"] += 1
                    for side,catalog in [(u,uc),(c,vc)]:
                        for i in L:
                            if len(L)<3:
                                break
                            core=set().union(*(catalog[e] for e in uc if i not in e))
                            assert nx.is_connected(g.subgraph(core))
                            for part in nx.connected_components(g.subgraph(side-core)):
                                names=set(nx.node_boundary(g,part))
                                assert len(names)==2 and i in names
                                assert len(names & core)==1
                                cnt["one-joint pockets"]+=1


if __name__=="__main__":
    concentration()
    fan_lists()
    products()
    cuts()
    for k in sorted(cnt):
        print(k,cnt[k])
