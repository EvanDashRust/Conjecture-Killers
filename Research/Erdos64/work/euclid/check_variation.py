"""Direct exhaustive price-profile test and constructive check of each exchange."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(649345)
out = Counter()


def examine(g, pairs, checkproof):
    w = {(a,b): data.get("weight",1)
         for a in g for b, data in g[a].items()}
    for s,t in pairs:
        def costs(p):
            a = [0]
            for x, y in zip(p,p[1:]):
                a.append(a[-1]+w[x,y])
            return a
        paths = [(q[-1], p, q) for p in nx.all_simple_paths(g,s,t) if (q:=costs(p))]
        if not paths:
            continue
        paths.sort(key=lambda v:v[0])
        age = {}
        for price, p, q in paths:
            for v in p:
                if v not in age:
                    age[v] = price
        lo = paths[0][0]

        def proof(P, targets):
            if len(targets)<2:
                return
            price = costs(P)
            where = {v:i for i,v in enumerate(P)}
            ix = [where[v] for v in targets]
            vals = [min(age[v] for v in P[a:b+1]) for a,b in zip(ix,ix[1:])]
            for i,m in enumerate(vals):
                for j in [i,i+1]:
                    if m == age[targets[j]]:
                        proof(P, targets[:j]+targets[j+1:])
                        return
            q = min(vals)
            z = next(v for v in P[ix[0]:ix[-1]+1] if age[v] == q)
            _, Q, coords = next(rec for rec in paths if rec[0] == q and z in rec[1])
            loc = {v:i for i,v in enumerate(Q)}
            assert set(targets).isdisjoint(Q)
            hits = [v for v in P if v in loc]
            middle = {v for v in hits if ix[0] < where[v] < ix[-1]}
            assert middle
            def qdist(v,w):
                return abs(coords[loc[v]]-coords[loc[w]])
            small = min((qdist(v,w),abs(loc[v]-loc[w]),v,w) for v in middle for w in set(hits)-middle)
            length, _, v, u = small
            a,b = sorted((where[v],where[u]))
            new = Q[loc[P[a]]:loc[P[b]]+1] if loc[P[a]] < loc[P[b]] else Q[loc[P[b]]:loc[P[a]]+1][::-1]
            repl = P[:a]+new+P[b+1:]
            assert nx.is_simple_path(g,repl)
            remain = [x for x in targets if x in repl]
            assert 0<len(remain)<len(targets)
            proof(repl,remain)
            reduced = 0
            for i,j in zip(hits,hits[1:]):
                ri, rj = where[i], where[j]
                if ri < a or rj > b:
                    continue
                sub = [v for v in targets if ri < where[v] < rj]
                weight = price[rj]-price[ri]
                if sub:
                    k,l = sorted((loc[i],loc[j]))
                    piece = P[ri:rj+1]
                    if Q[k] != i:
                        piece=piece[::-1]
                        sub=sub[::-1]
                    trial = Q[:k]+piece+Q[l+1:]
                    assert nx.is_simple_path(g,trial)
                    proof(trial,sub)
                    cost = sum(age[v] for v in sub) - sum(min(age[w] for w in
                            P[min(where[x],where[y]):max(where[x],where[y])+1])
                            for x,y in zip(sub,sub[1:]))
                    weight -= cost-q
                    assert weight >= qdist(i,j)
                reduced += weight
            assert reduced >= length
            out["recursive_exchanges"] += 1

        for price,p,_ in paths:
            a = [age[v] for v in p]
            up = sum(max(0,j-i) for i,j in zip(a,a[1:]))
            assert lo+up <= price
            out["simple_paths"] += 1
            out["sharp"] += lo+up == price
            out["multi_rise"] += sum(j>i for i,j in zip(a,a[1:])) > 1
            if max(a)==price:
                peak = a.index(price)
                assert a[:peak]==sorted(a[:peak])
                assert a[peak:]==sorted(a[peak:],reverse=True)
                out["minimum_at_a_site"] += 1
            for cut in sorted(set(a))[:-1]:
                gaps = [i for i,(j,k) in enumerate(zip(a,a[1:])) if j <= cut < k]
                nxt = min(cost for cost in a if cost > cut)
                assert price >= nxt+(len(gaps)-1)*(nxt-cut)
                out["outside_splits"] += len(gaps)>1
            if checkproof and rng.randrange(5)==0:
                peak = [i for i in range(1,len(p)-1)
                        if a[i]>a[i-1] and a[i]>=a[i+1]]
                proof(p,[p[i] for i in peak])
                proof(p,sorted(rng.sample(p,rng.randrange(1,len(p)+1)),key=p.index))


if __name__=='__main__':
    for g in nx.graph_atlas_g():
        if len(g)>=3 and nx.is_connected(g):
            examine(g,combinations(sorted(g),2),False)
    for t in range(300):
        n = rng.randrange(4,11)
        g = nx.gnp_random_graph(n,rng.uniform(.2,.44),seed=rng)
        for i,j in g.edges:
            g[i][j]['weight'] = rng.choice([0, 1, 1, 2, 3, 10, 200, 10**16+1])
        examine(g,[(0,1),(2,3)],True)
    # Low sections alternate with individually replaceable peaks.
    for n in range(2,9):
        g=nx.path_graph(n+1)
        for i in range(n):
            g.add_edge(i,n+1+i,weight=2*i+3)
            g.add_edge(n+1+i,i+1,weight=1)
        examine(g,[(0,n)],True)
    print(dict(sorted(out.items())))
