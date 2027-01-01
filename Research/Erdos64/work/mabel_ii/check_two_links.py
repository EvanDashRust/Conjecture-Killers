"""Endpoint obstructions from literal vertex and edge deletions, and real lifts."""
from collections import Counter
from itertools import combinations, product

import networkx as nx


def bits(s):
    while s:
        t=s & -s
        yield t.bit_length()-1
        s-=t


def masks(g):
    return [sum(1<<j for j in g[i]) for i in range(len(g))]


def comp(adj,v,disabled=0):
    out=0
    front=(1<<v) & ~disabled
    while front:
        out|=front
        fresh=0
        for w in bits(front):
            fresh|=adj[w]
        front=fresh & ~(out|disabled)
    return out


def toggle(adj,e):
    u,v=e
    adj[u]^=1<<v
    adj[v]^=1<<u


def losses(adj,es,e,f,c):
    toggle(adj,e)
    toggle(adj,f)
    n=len(adj)
    # Minimum of the size of the larger component accessible from either
    # chosen end, testing all failures individually, including terminals.
    scores={(u,v):n for u in e for v in f if u!=v}

    def test(z):
        seen={}
        def size(i):
            if z>>i&1:
                return 0
            if i not in seen:
                w=comp(adj,i,z)
                count=w.bit_count()
                for a in set(e+f):
                    if w>>a&1:
                        seen[a]=count
            return seen[i]
        for u,v in scores:
            scores[u,v]=min(scores[u,v],max(size(u),size(v)))
        c["tests"]+=len(scores)
    test(0)
    for i in range(n):
        test(1<<i)
    for h in es:
        if h not in (e,f):
            toggle(adj,h)
            test(0)
            toggle(adj,h)
    toggle(adj,e)
    toggle(adj,f)
    return scores


def two_sides(adj,es):
    # Maximum possible small shore behind three vertex deletions and
    # all oriented eligibility masks, independently of pair tests.
    n=len(adj)
    bmax=n//2
    best=0
    sides={e:0 for f in es for e in (f,f[::-1])}
    for k in range(1,bmax+1):
        for subset in combinations(range(n),k):
            outside=0
            s=0
            for v in subset:
                outside|=adj[v]
                s|=1<<v
            outside&=~s
            if outside.bit_count()!=3:
                continue
            best=k
            if comp(adj,subset[0],~s)!=s:
                continue
            for y in bits(outside):
                xs=adj[y]&s
                if xs.bit_count()==1:
                    sides[xs.bit_length()-1,y]|=s
    return best,sides


def run(g,c):
    assert nx.node_connectivity(g)>=3
    es=sorted(tuple(sorted(e)) for e in g.edges)
    n=len(g)
    adj=masks(g)
    pairs={}
    for e,f in combinations(es,2):
        opt=losses(adj,es,e,f,c)
        for u,v in e,f:
            assert (adj[u]>>v)&1
        pairs[e,f]=opt
    c["graphs"]+=1
    bd,sides=two_sides(adj,es) if n<=14 else (n,{})
    for b in range(1,(n-3)//2+1):
        bad=nx.Graph()
        for (e,f),scores in pairs.items():
            fail=[(u,v) for (u,v),t in scores.items() if t<=b]
            c["pairs"]+=1
            if len(scores)==3:
                assert not fail
                c["incident"]+=1
            assert len(fail)<=1
            for u,v in fail:
                c["one bad"]+=1
                bad.add_edge((u,e[0]+e[1]-u),(v,f[0]+f[1]-v))
            if b>=bd and n>4*b:
                for (u,v),t in scores.items():
                    p=(u,e[0]+e[1]-u)
                    q=(v,f[0]+f[1]-v)
                    assert (t<=b)==bool((sides[p]>>v)&(sides[q]>>u)&1)
                    c["local tests"]+=1
        if n<=3*b+2:
            continue
        for p,q in bad.edges:
            tri=set(bad[p]) & set(bad[q])
            # A pair cannot occur in two different cut triples.
            assert len(tri)<=1
            for r in tri:
                if p!=min(p,q,r):
                    continue
                for e in (p,q,r):
                    toggle(adj,e)
                shore=comp(adj,p[0])
                for e in (p,q,r):
                    assert (shore>>e[0])&1 and not (shore>>e[1])&1
                    toggle(adj,e)
                c["triangle sides"]+=1
        for m in range(4,8):
            # Test the bound on the full set of nonisolated choices when small.
            if len(bad)==m:
                assert bad.number_of_edges()<=m*m//4
                c["small extremal tests"]+=1


def cliques(a,b):
    g=nx.disjoint_union(nx.complete_graph(a),nx.complete_graph(b))
    g.add_edges_from((i,i+a) for i in range(3))
    return g


def controls():
    c=Counter()
    for g in nx.graph_atlas_g():
        if len(g)>=4 and min(dict(g.degree).values())>=3 and nx.node_connectivity(g)>=3:
            run(g,c)
    assert c["graphs"]==157
    for k in range(4,9):
        run(nx.circular_ladder_graph(k),c)
    for k in range(9,16):
        run(nx.wheel_graph(k),c)
        run(cliques(3,k-3),c)
        for i in range(4):
            g=nx.random_regular_graph(3+k%2,k,seed=477*k+i)
            if nx.node_connectivity(g)>=3:
                run(g,c)
    assert c["triangle sides"] and c["one bad"] and c["local tests"]
    print("deletion census",sorted(c.items()))
    cnt=Counter()
    for k in range(2,10):
        for a in (k+1,k+2):
            g=cliques(k+1,a)
            e,f=(0,k+1),(1,k+2)
            res=losses(masks(g),list(g.edges),e,f,cnt)
            assert sum(t<=k for t in res.values())==(2 if a==k+1 else 1)
    print("sharp size thresholds",16)
    tot=0
    for m in range(4,17):
        g=nx.wheel_graph(6*m+5)
        edges=[(2*i+1,2*i+2) for i in range(m)]
        ds=[e[::-1] if i<m//2 else e for i,e in enumerate(edges)]
        for i,j in combinations(range(m),2):
            vals=losses(masks(g),list(g.edges),edges[i],edges[j],cnt)
            assert (vals[ds[i][0],ds[j][0]]<=2*m)==(i<m//2<=j)
            tot+=1
    print("wheel prescribed matching pairs",tot)


def rotate(mask,h,d):
    d%=h
    return ((mask<<d)|(mask>>(h-d)))&((1<<h)-1)


def residues():
    cnt=Counter()
    for h in range(3,10):
        # For target zero, minus the second menu is stored directly.
        # Fix a missing sign at (--). Reflection symmetry covers the other cases.
        for i,j in product(range(h),repeat=2):
            for a in range(1,1<<h):
                ap=rotate(a,h,i)
                am=rotate(a,h,-i)
                u=(ap|am).bit_count()-a.bit_count()
                forb=rotate(ap|am,h,j)|rotate(ap,h,-j)
                free=((1<<h)-1)^forb
                b=free
                while b:
                    v=(rotate(b,h,j)|rotate(b,h,-j)).bit_count()-b.bit_count()
                    gap=h-a.bit_count()-b.bit_count()
                    assert gap>=max(u,v)
                    cnt["pairs"]+=1
                    cnt["positive gain"]+=max(u,v)>0
                    cnt["tight gain"]+=gap==max(u,v)>0
                    b=(b-1)&free
    print("three usable signs, fixed missing corner",sorted(cnt.items()))


def lifts():
    tests=0
    for h in (3,4,5,6):
        t=nx.complete_graph(5)
        es=list(t.edges)
        for e,f in combinations(es,2):
            for i,j in product(range(1,h),repeat=2):
                g=nx.Graph()
                passages={}
                for x,y in es:
                    p=[x]+[(x,y,k) for k in range(1,h)]+[y]
                    nx.add_path(g,p)
                    passages[x,y]=p
                for edge,k in [(e,i),(f,j)]:
                    g.add_edge(passages[edge][k],"q")
                z=t.copy()
                z.remove_edges_from([e,f])
                for d1,d2 in product((1,-1),repeat=2):
                    x=e[0 if d1==1 else 1]
                    y=f[0 if d2==1 else 1]
                    if x==y:
                        continue
                    p=passages[e]
                    a=p[:i+1] if d1==1 else p[i:][::-1]
                    p=passages[f]
                    b=p[:j+1] if d2==1 else p[j:][::-1]
                    for path in nx.all_simple_paths(z,y,x):
                        cycle=a+["q"]+b[::-1]
                        for u,v in zip(path,path[1:]):
                            p=passages[min(u,v),max(u,v)]
                            cycle+=(p if u<v else p[::-1])[1:]
                        assert cycle[0]==cycle[-1] and len(cycle)==len(set(cycle))+1
                        assert all(g.has_edge(u,v) for u,v in zip(cycle,cycle[1:]))
                        assert (len(cycle)-1-2-i*d1-j*d2)%h==0
                        tests+=1
    print("literal cycles via one label",tests)


if __name__=="__main__":
    controls()
    residues()
    lifts()
