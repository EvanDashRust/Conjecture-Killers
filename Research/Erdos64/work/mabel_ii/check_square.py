"""Construct the split LP and replay the lifted flows with Fractions."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random
import networkx as nx
import numpy as np
from scipy.optimize import linprog
from check_graphs import (mask_edges, matching_masks, bitlist, circuits,
                          three_connected, capped_ladder)
from stress_cubic import graphs


def decomposition(g,f):
    # F edges are given as pairs. Classify conflicts before building T.
    hits = []
    used = set()
    for a,b in combinations(sorted(f),2):
        if a in used or b in used:
            continue
        if any(g.has_edge(a[0],b[j]) and g.has_edge(a[1],b[1-j]) for j in (0,1)):
            hits.append(set(a+b))
            used.update((a,b))
    s = len(f)-len(used)
    bags = hits+[set(a) for a in sorted(f-used)]
    m = len(bags)
    unmatched = sorted(set(g)-set.union(*bags))
    bags += [{x} for x in unmatched]
    owner = {v:i for i,w in enumerate(bags) for v in w}
    es = mask_edges(g)
    links = [a for a in es if owner[a[0]] != owner[a[1]]]
    # The split graph orders its central edges first and old edges last.
    connect = [(2*i,2*i+1) for i in range(m)]
    free = {}
    for i,w in enumerate(bags):
        at = [(v,u) for v in sorted(w) for u in sorted(g[v]) if u not in w]
        if i>=m:
            for v,u in at:
                free[v,u]=m+i
            continue
        assert len(at)==4
        if len(w)==4:
            cnt = Counter(owner[u] for v,u in at)
            pairs = [j for j in sorted(cnt) if cnt[j]==2 and j<m]
            if pairs:
                at.sort(key=lambda e: owner[e[1]] != pairs[0])
        else:
            assert [x for x,y in at][:2]==[min(w)]*2
        for j,(v,u) in enumerate(at):
            free[v,u]=2*i+j//2
    connect += [(free[x,y],free[y,x]) for x,y in links]
    # Enumerate simple cycles in T with explicit edge identities.
    adj = defaultdict(list)
    for i,(x,y) in enumerate(connect):
        assert x!=y
        adj[x].append((y,i))
        adj[y].append((x,i))

    def go(x,last,vis,edges):
        for u,i in adj[last]:
            if edges and i==edges[-1]:
                continue
            if u==x:
                if edges[0]<i:
                    yield edges+[i]
            elif u>x and u not in vis:
                yield from go(x,u,vis|{u},edges+[i])
    cs=[c for x in sorted(adj) for c in go(x,x,{x},[])]
    assert cs
    matrix=np.zeros((len(connect),len(cs)))
    for col,c in enumerate(cs):
        matrix[c,col]=1
    forced=set()
    if unmatched:
        check=nx.MultiGraph()
        for idx,(a1,b1) in enumerate(connect):
            check.add_edge(a1,b1,key=idx)
        for idx in range(m):
            a1,b1=connect[idx]
            check.remove_edge(a1,b1,key=idx)
            assert nx.is_connected(check)
            for ends in nx.bridges(check):
                if next(iter(check[ends[0]][ends[1]]))>=m:
                    forced.add(idx)
            check.add_edge(a1,b1,key=idx)
        assert all(len(bags[i])==4 for i in forced)
    b=np.array([1 if i in forced else 2 for i in range(m)]+[1]*len(links))
    sol=linprog(np.zeros(len(cs)),A_eq=matrix,b_eq=b,bounds=(0,None),method="highs")
    assert sol.success
    pack=[(cs[j],Fraction(float(w)).limit_denominator(10**6))
          for j,w in enumerate(sol.x) if w>1e-9]
    assert all(sum(w for c,w in pack if i in c)==v for i,v in enumerate(b))
    orig={frozenset(a):1<<i for i,a in enumerate(es)}
    fm=sum(orig[frozenset(a)] for a in f)
    mark=Counter()
    flows=Counter()
    allcycles=set(circuits(g,es))
    extra=Counter()
    for c,w in pack:
        real=[links[i-m] for i in c if i>=m]
        cross=sorted({owner[v] for a in real for v in a if owner[v]<m})
        base=sum(orig[frozenset(e)] for e in real)
        if all(owner[v]<m for e in real for v in e):
            assert len(cross)>=3 or any(i in forced and i not in c for i in cross)
        options=[]
        for i in cross:
            x,y=[v for a in real for v in a if owner[v]==i]
            assert x!=y
            if len(bags[i])==2:
                opts=[orig[frozenset((x,y))]]
            else:
                opts=[sum(orig[frozenset((a,b))] for a,b in zip(p,p[1:]))
                      for p in nx.all_simple_paths(g.subgraph(bags[i]),x,y)]
                assert len(opts)==2
                opts=[u for u in opts if u&fm]
                if len(opts)==1:
                    extra[i] += w
            options.append(opts)
        scale=Fraction(1)
        for o in options:
            scale *= len(o)
        for choice in product(*options):
            mask=base+sum(choice)
            assert mask in allcycles
            if (mask&fm).bit_count()>=3:
                flows[mask]+=w/scale
            mark[mask]+=w/scale
    pre=[sum(w for c,w in mark.items() if c>>i&1) for i in range(len(es))]
    post=[sum(w for c,w in flows.items() if c>>i&1) for i in range(len(es))]
    for i,(x,y) in enumerate(es):
        if (x,y) in f:
            j=owner[x]
            target=1+extra[j]/Fraction(2) if len(bags[j])==4 else 2
            assert 1<=pre[i]==target<=2
        else:
            assert pre[i]==1
        assert post[i]<=pre[i]
    val=sum(post[i] for i in bitlist(fm))
    limit=len(f)-len(forced) if forced else len(f)+s
    assert val>=limit-sum(g.degree(v) for v in unmatched)
    if not unmatched:
        assert pre==post and val>=len(f)+s
    return bool(hits),bool(extra),len(flows),len(forced)


def no_bad_cut(g,f):
    n=len(g)
    for w in range(1,1<<(n-1)):
        if w.bit_count() in (1,n-1):
            continue
        if any((w>>x ^ w>>y)&1 for x,y in f):
            continue
        if sum((w>>x ^ w>>y)&1 for x,y in g.edges)==3:
            return False
    return True


def two_squares():
    count = Counter()
    for perm in permutations(range(4)):
        g=nx.Graph()
        groups=[(0,1,2,3),(4,5,6,7)]
        for block in groups:
            nx.add_cycle(g,block)
        second=[4+i for i in perm]
        joins=list(zip(range(4),second))
        g.add_edges_from(joins)
        assert three_connected(g)
        es=mask_edges(g)
        names=[tuple(range(4)),tuple(second)]
        mat=[]
        for order in names:
            mat.append({(i,j) for i,j in combinations(range(4),2)
                        if (order[i]+order[j])%8 in {3,7} and
                        g.has_edge(order[i],order[j])})
        # The unmarked pairs in each cycle are 03 and 12 up to translation.
        assert all(len(m)==2 for m in mat)
        f={(0,1),(2,3),(4,5),(6,7)}
        weight=Fraction(1, 1 if mat[0]==mat[1] else 2)
        cset=set(circuits(g,es))
        loads=Counter()
        for i,j in mat[0] | mat[1]:
            options=[]
            for block,order,pairs in zip(groups,names,mat):
                ps=list(nx.all_simple_paths(g.subgraph(block),order[i],order[j]))
                options.append([max(ps,key=len)] if (i,j) in pairs else ps)
            for p,q in product(*options):
                route=p+q[::-1]
                route.append(route[0])
                selected={tuple(sorted(e)) for e in zip(route,route[1:])}
                assert sum(1<<es.index(e) for e in selected) in cset
                assert len(selected&f)>=3
                for e in selected:
                    loads[e]+=weight/(len(options[0])*len(options[1]))
        assert all((1<=loads[e]<=2 if e in f else loads[e]==1) for e in es)
        count["aligned" if mat[0]==mat[1] else "crossed"]+=1
    print("two square bijections",dict(sorted(count.items())))


def run():
    two_squares()
    rng=Random(13617)
    counts=Counter()
    for n in (10,12,14,16,18):
        for seed in range(36):
            g=graphs(seed,n)
            assert three_connected(g)
            es=mask_edges(g)
            ps=list(matching_masks(es,n//2))
            rng.shuffle(ps)
            for fm in ps[:3]:
                f={es[j] for j in bitlist(fm)}
                use,correction,length,forced=decomposition(g,f)
                assert forced==0
                counts["perfect"]+=1
                counts["paired"]+=use
                counts["needs correction"]+=correction
                counts["nonzero lifted columns"]+=length
                if n in (12,14) and seed<16:
                    a=rng.choice(sorted(f))
                    forced=decomposition(g,f-{a})[-1]
                    counts["partial"]+=1
                    counts["forced split sites"]+=forced
                    if no_bad_cut(g,f-{a}):
                        assert not forced
                        counts["extra cut condition"]+=1
    for n in range(5,11):
        g,f,e=capped_ladder(n)
        forced=decomposition(g,set(f))[-1]
        counts["ladder forced split sites"]+=forced
        assert forced
    assert counts["partial"] and counts["needs correction"]
    print("rational lift checks",dict(sorted(counts.items())))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
