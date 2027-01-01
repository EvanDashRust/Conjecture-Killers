"""Exact projection versus independent enumeration on actual graphs."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from random import Random
import networkx as nx


def bits(mask):
    while mask:
        h = mask & -mask
        yield h.bit_length()-1
        mask -= h


def newgraph(pairs):
    g = nx.Graph()
    for name, (x,y) in pairs.items():
        assert not g.has_edge(x,y)
        g.add_edge(x,y, key_id=name)
    return g


def cycles(g):
    return [frozenset(g[a][b]["key_id"] for a,b in zip(c,c[1:]+c[:1]))
            for c in nx.simple_cycles(g)]


def simultaneous(sets, mode):
    out = {0}
    for s in sets:
        if mode == "mask":
            assert all(not a & b for a,b in product(out,s))
            out = {a | b for a,b in product(out,s)}
        elif mode == "max":
            out = {max(out)+max(s)}
        else:
            out = {a+b for a,b in product(out,s)}
    return out


def tree_for(g, stats):
    parts = []
    endpoints = {i: tuple(sorted(e)) for i,e in enumerate(sorted(g.edges))}
    m = len(endpoints)

    def split(edges):
        now = newgraph({i:endpoints[i] for i in edges})
        assert nx.is_biconnected(now)
        for x,y in combinations(sorted(now),2):
            cs = list(nx.connected_components(now.subgraph(set(now)-{x,y})))
            if len(cs) <= 1:
                continue
            old = {i for i in edges if set(endpoints[i]) == {x,y}}
            pair = len(cs)==2 and not old
            mids = set(old)
            for index,w in enumerate(cs):
                real = {i for i in edges if set(endpoints[i]) & w}
                if not pair or index == 0:
                    v = len(endpoints)
                    endpoints[v] = (x,y)
                    mids.add(v)
                split(real | {v})
            if not pair:
                parts.append((mids, list(map(frozenset,combinations(mids,2))),
                              "parallel",None))
            return
        kind = "triangle" if len(now)==3 else "rigid"
        parts.append((edges,cycles(now),kind,now))

    split(set(endpoints))
    t = nx.Graph()
    t.add_nodes_from(range(len(parts)))
    homes = {i:[] for i in endpoints}
    for j,(edges,_,kind,_) in enumerate(parts):
        stats[kind] += 1
        for e in edges:
            homes[e].append(j)
    for i,where in homes.items():
        if i < m:
            assert len(where)==1
        else:
            assert len(where)==2
            t.add_edge(*where,name=i)
    assert nx.is_tree(t)
    return parts,t,homes,endpoints,m


def run(g, rng, stats):
    parts,t,homes,ends,m = tree_for(g,stats)
    actual = cycles(newgraph({i:ends[i] for i in range(m)}))
    signed = [{rng.randint(-5,5)} for _ in range(m)]
    prices = [{rng.randint(1,6),rng.randint(1,6)} for _ in range(m)]
    masks = [{1<<i} for i in range(m)]
    values = {"mask":masks,"max":signed,"sum":prices}

    @lru_cache(None)
    def side(node,edge,mode):
        if edge < m:
            return frozenset(values[mode][edge])
        other = next(j for j in homes[edge] if j!=node)
        data = set()
        for cir in parts[other][1]:
            if edge in cir:
                data.update(simultaneous(
                    [side(other,h,mode) for h in cir if h!=edge],mode))
        assert data
        return frozenset(data)

    for e,f in combinations(range(m),2):
        js = nx.shortest_path(t,homes[e][0],homes[f][0])
        real = [c-{e,f} for c in actual if e in c and f in c]
        assert real
        allparts = {s:[] for s in values}
        for ix,j in enumerate(js):
            x = e if ix==0 else t[js[ix-1]][j]["name"]
            y = f if ix==len(js)-1 else t[j][js[ix+1]]["name"]
            slots,local,kind,h = parts[j]
            options = [c-{x,y} for c in local if x in c and y in c]
            assert options
            visible = set().union(*options)
            for z in slots-{x,y}:
                if kind=="rigid":
                    triples = [ends[k] for k in (x,y,z)]
                    bad = bool(set.intersection(*map(set,triples)))
                    if not bad and len(set.union(*map(set,triples)))==6:
                        r = h.copy()
                        r.remove_edges_from(triples)
                        bad = not nx.is_connected(r)
                else:
                    bad = kind=="parallel"
                assert (z in visible) == (not bad)
                stats["invisible" if bad else "visible"] += 1
            for mode in values:
                q = set()
                for c in options:
                    q.update(simultaneous([side(j,v,mode) for v in c],mode))
                assert q
                allparts[mode].append(q)
        stats["anchors"] += 1
        stats["different homes"] += len(js)>1
        for mode in values:
            observed = simultaneous(allparts[mode],mode)
            want = set()
            for c in real:
                want.update(simultaneous([values[mode][v] for v in c], mode))
            if mode == "max":
                want={max(want)}
            if mode == "sum":
                assert len(want)-1 >= sum(len(q)-1 for q in allparts[mode])
            assert observed==want, (g.edges,e,f,mode,observed,want)
        if set(ends[e]) & set(ends[f]):
            continue
        # Any surviving-end separation is enough to exempt the pair.
        def separates(delete):
            u = set(ends[e])-set(delete)
            v = set(ends[f])-set(delete)
            if not u or not v:
                return False
            rest = g.subgraph(set(g)-set(delete))
            return not nx.has_path(rest,next(iter(u)),next(iter(v)))
        if any(separates(d) for d in combinations(g,2)):
            continue
        support = set().union(*real)
        rs = [sum(1<<z for z in c) for c in real]
        for c in actual:
            if not c <= support:
                continue
            b = sum(1<<z for z in c)
            v = {b&a for a in rs}
            w = {a|d for a in v for d in v}
            assert any(a|d==b for a in w for d in w)
            stats["covered cycles"] += 1


def opened_strip(n):
    g=nx.circular_ladder_graph(n)
    x,y=0,n-1
    a,b,s,t=range(2*n,2*n+4)
    g.remove_edge(x,y)
    g.add_edges_from([(x,a),(a,b),(b,y),(a,s),(s,b)])
    g.remove_edge(1,2)
    g.add_edges_from([(1,t),(t,2),(s,t)])
    assert nx.node_connectivity(g)==3 and set(dict(g.degree()).values())=={3}
    g.remove_edge(s,t)
    assert nx.is_biconnected(g)
    e=frozenset((a,b))
    f=frozenset((n,2*n-1))
    marks={frozenset((i,i+n)) for i in range(1,n-1)}
    high=0
    seen=set()
    for c in nx.simple_cycles(g):
        es={frozenset(uv) for uv in zip(c,c[1:]+c[:1])}
        if not es & {e,f}:
            high=max(high,len(marks & es))
        if {e,f}<=es:
            assert len(marks & es)<=2
            if len(marks & es)==2:
                seen.add(frozenset(marks & es))
    assert high==len(marks)
    assert len(seen)==(n-2)*(n-3)//2


def sharp(k):
    g=nx.Graph([(0,1),(0,3),(0,4),(1,2),(3,4)])
    anchors={frozenset((0,1)),frozenset((3,4))}
    marks=set()
    for j,(x,y) in enumerate(product((1,2),(3,4))):
        mid=list(range(5+2*j*k,5+2*(j+1)*k))
        nx.add_path(g,[x]+mid+[y])
        g.add_edges_from((u,7-y) for u in mid)
        marks.update(frozenset(e) for e in zip(mid[::2],mid[1::2]))
    assert nx.node_connectivity(g)==3
    mx=without=0
    groups=set()
    for c in nx.simple_cycles(g):
        es={frozenset(uv) for uv in zip(c,c[1:]+c[:1])}
        if not es & anchors:
            without=max(without,len(es & marks))
        elif anchors<=es:
            mx=max(mx,len(es & marks))
            groups.add(frozenset(es & marks))
    assert without==4*k and mx==k
    assert len([s for s in groups if len(s)==k])==4


def main():
    rng=Random(61283)
    stats=Counter()
    for g in nx.graph_atlas_g():
        if len(g)<3 or not nx.is_biconnected(g) or nx.node_connectivity(g)>2:
            continue
        stats["two-connected nonrigid graphs"]+=1
        run(g,rng,stats)
    print("decomposition vs true cycles, prices and scores",dict(sorted(stats.items())))
    for n in range(6,15,2):
        opened_strip(n)
    for k in range(1,6):
        sharp(k)
    print("cubic completions at 6,8,10,12,14 columns")
    print("four disjoint matchings at 1 through 5 marks per limb")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
