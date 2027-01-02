"""Finite geometry and identities in RestoredStar, StarGeometry and ArmMajority."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx

rng=Random(64974)
out=Counter()


def allpaths(g,s,t):
    return list(nx.all_simple_paths(g,s,t))


def costs(g,s,t):
    return {len(p)-1 for p in allpaths(g,s,t)}


def add(a,b):
    return {x+y for x in a for y in b}


def excess(a):
    # No estimates needed. Compute the exact optimum signed excess.
    ans=None
    for bottom in sorted(a):
        top=bottom
        while top+1 in a:
            top+=1
        ans=max(ans,top-2*bottom) if ans is not None else top-2*bottom
    return ans


def audit_avoid(g,s,t):
    full=allpaths(g,s,t)
    prices={len(p)-1 for p in full}
    blocks=list(nx.biconnected_components(g))
    tree=nx.Graph()
    for i,block in enumerate(blocks):
        tree.add_edges_from((('b',i),v) for v in block)
    assert nx.is_tree(tree)
    nodes=nx.shortest_path(tree,s,t)
    portions=[]
    for i in range(1,len(nodes),2):
        block=blocks[nodes[i][1]]
        a,b=nodes[i-1],nodes[i+1]
        paths=allpaths(g.subgraph(block),a,b)
        portions.append((block,[(len(p)-1,set(p)) for p in paths]))
    ordinary=sorted(set(g)-{s,t})
    for j in range(min(3,len(ordinary)+1)):
        for subset in combinations(ordinary,j):
            X=set(subset)
            actual={len(p)-1 for p in full if X.isdisjoint(p)}
            if not actual:
                continue
            off={0}
            runs=[]
            f=0
            fixed=0
            n=0
            a={0}
            for block,paths in portions:
                allowed={q for q,sites in paths if sites.isdisjoint(X)}
                a=add(a,allowed)
                if X & block:
                    f+=min(q for q,part in paths)
                    fixed+=min(allowed)
                    n+=1
                    runs.append(off)
                    off={0}
                else:
                    off=add(off,allowed)
            runs.append(off)
            assert a==actual and n<=2*len(X)
            assert fixed==f+min(actual)-min(prices)
            attainable={fixed}
            for run in runs:
                attainable=add(attainable,run)
            assert attainable<=actual
            assert excess(actual)>=sum(map(excess,runs))-fixed
            assert max(actual)-min(actual)>=sum(excess(r)+min(r) for r in runs)
            out["penalty_positive"]+=fixed>f
            out["split_runs"]+=sum(len(r)>1 for r in runs)>=2
            out["avoidance"]+=1


def triangles(g):
    for x,s,t in combinations(sorted(g),3):
        inside=set(g)-{x,s,t}
        if not inside or not nx.is_connected(g.subgraph(inside)):
            continue
        if not {x,s,t}<=set(nx.node_boundary(g,inside)):
            continue
        w=g.copy()
        w.remove_edges_from(combinations([x,s,t],2))
        def M(u,v):
            return max(costs(w.subgraph(inside|{u,v}),u,v))
        b=M(s,t)
        assert M(x,t)<=M(x,s)+b
        assert max(costs(w,s,t))<=b+2*M(x,s)
        out["triple_tests"]+=1


def tree_tests(g,s,t):
    paths=allpaths(g,s,t)
    h=nx.single_source_shortest_path_length(g,s)
    d=h[t]
    mu={v:min(len(p)-1 for p in paths if v in p)
        for v in set().union(*map(set,paths))}
    if len(mu)<3:
        return
    def arms(a,b):
        return [[a]] if a==b else allpaths(g,a,b)
    tau={}
    left={v:arms(v,s) for v in mu}
    right={v:arms(v,t) for v in mu}
    for u,v in combinations(mu,2):
        p=min(len(i)+len(j)-2 for x,y in [(u,v),(v,u)]
              for i in left[x] for j in right[y] if set(i).isdisjoint(j))
        tau[u,v]=tau[v,u]=p
    for a in sorted(set(mu.values())):
        k=a-d
        old={v for v in mu if mu[v]<=a}
        if len(old)<3:
            continue
        m=a+rng.randrange(1,14)
        D=lambda x,y:m-tau[x,y]
        for u,v in combinations(old,2):
            top=m-d+abs(h[u]-h[v])
            assert top-2*k<=D(u,v)<=top
            out["height_pairs"]+=1
        for x in old:
            for size in range(2,len(old)):
                for L in combinations(sorted(old-{x}),size):
                    F2=max(D(x,y)+D(x,z)-D(y,z) for y,z in combinations(L,2))
                    assert F2>=m-a
                    for b in [False,True]:
                        side=sorted([y for y in L if (h[y]>=h[x])==b],
                                    key=lambda i:abs(h[i]-h[x]))
                        assert all(D(x,y)<=F2+3*k for y in side[:-1])
                    if len(L)>2:
                        for y in L:
                            pend=min(D(y,u)+D(y,v)-D(u,v)
                                     for u,v in combinations(set(L)-{y},2))
                            assert pend>=2*D(x,y)-F2
                    else:
                        assert 2*D(*L)>=2*max(D(x,u) for u in L)-F2
                    out["tree_lists"]+=1


for g in nx.graph_atlas_g():
    if 3<=len(g)<=6 and nx.is_connected(g):
        for s,t in rng.sample(list(combinations(sorted(g),2)),2):
            audit_avoid(g,s,t)
        triangles(g)
        if g.size()<=8:
            tree_tests(g,s,t)

# Two nontrivial side runs and a middle forbidden site where d0>d.
g=nx.Graph()
for i in range(3):
    nx.add_cycle(g,[2*i,2*i+1,2*i+2,20+i,30+i])
audit_avoid(g,0,6)
assert out["penalty_positive"] and out["split_runs"]
for i in range(1,101):
    gamma=F(i,100)
    c=gamma/10**60
    for D in (10**65+i,10**120+i):
        B=int(c*D)
        L=int(gamma*D/10**13)
        assert L>=10**40*(B+1)
        assert 10**10*L<=(D-B)//2
        assert 100*L<gamma*D/4
        assert 5*(D-3*B-7)>=3*D
        assert 2*(10**50*(B+1)+B)<gamma*(10**60*(B+1)/gamma)/2
        out["arm_scales"]+=1
print(dict(sorted(out.items())))
