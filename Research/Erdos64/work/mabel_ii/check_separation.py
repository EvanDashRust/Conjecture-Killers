"""Exhaustive tests for separation on small split graphs and tests of the
routing changes with a nonfinal F edge at an occupied target.
"""
from collections import Counter
from itertools import combinations, product
from random import Random

import networkx as nx


def powerset_even(row):
    return [frozenset(c) for k in range(0,len(row)+1,2)
            for c in combinations(row,k)]


def models(g):
    # Ordinary copy retained at the selected incidences. Every other
    # incidence at this vertex is split off to its own protected leaf.
    opts = {}
    for x in g:
        row = list(g[x])
        opts[x] = [] if len(row)%2 else [(False,frozenset(row))]
        opts[x] += [(True,ns) for ns in powerset_even(row)]
    for word in product(*opts.values()):
        prot = {x for x,(d,ns) in enumerate(word) if d}
        if not prot:
            continue
        w = nx.Graph()
        orig = {}
        for x,y in g.edges():
            a = x if y in word[x][1] else (x,y)
            b = y if x in word[y][1] else (y,x)
            orig[a],orig[b] = x,y
            w.add_edge(a,b)
        leaves = [s for s in w if not isinstance(s,int)]
        if not leaves:
            continue
        yield w,orig,prot | set(leaves)


def legal_avoid(w,z):
    return all(len(set(p) & z)<=1 for p in nx.connected_components(w))


def count_all():
    # For a fixed decorated graph each F mask is legal iff its deletion
    # disconnects every pair of protected occurrences. Compare a path test
    # and connectivity independently; check each cycle can be removed.
    stats = Counter()
    for g in nx.graph_atlas_g():
        if len(g)<2 or len(g)>5 or g.number_of_edges()>6 or not nx.is_connected(g):
            continue
        stats['atlas']+=1
        for w,orig,protected in models(g):
            assert all((w.degree[v]%2==0)==isinstance(v,int) for v in w)
            stats["splits"]+=1
            leaves = [s for s in w if not isinstance(s,int)]
            counts = Counter(orig[s] for s in leaves)
            edges = list(w.edges)
            key = {frozenset(e):i for i,e in enumerate(edges)}
            def emask(route):
                return sum(1 << key[frozenset(uv)]
                           for uv in zip(route,route[1:]))
            demands = [emask(p) for u,v in combinations(protected & set(w),2)
                       for p in nx.all_simple_paths(w,u,v)]
            cycles = list(nx.cycle_basis(w))
            drop = [emask(p+[p[0]]) for p in cycles]
            for f in range(1,1<<len(edges)):
                stats["cases"]+=1
                # Check reachability by propagating bitsets at the two ends.
                conn = [1<<i for i in range(len(w))]
                labels = {v:i for i,v in enumerate(w)}
                for i,(x,y) in enumerate(edges):
                    if not (f>>i)&1:
                        a,b = labels[x],labels[y]
                        merged = conn[a]|conn[b]
                        for j in range(len(conn)):
                            if merged>>j & 1:
                                conn[j] = merged
                colored = sum(1<<labels[v] for v in protected & set(w))
                ok = all((r & colored).bit_count()<=1 for r in conn)
                assert ok==all(h&f for h in demands)
                if not ok:
                    continue
                stats["feasible"]+=1
                # Valid terminal trails can have internal visits at earlier
                # labels. The last restart before first different hit matters.
                if not cycles:
                    for u,v in combinations(leaves,2):
                        if counts[orig[u]]!=1 and counts[orig[v]]==1:
                            u,v = v,u
                        if counts[orig[u]]!=1 or not nx.has_path(w,u,v):
                            continue
                        p = nx.shortest_path(w,u,v)
                        i = next(j for j,z in enumerate(p)
                                 if z in protected and orig[z]!=orig[u])
                        j = max(j for j,z in enumerate(p[:i])
                                if orig[z]==orig[u])
                        assert emask(p[j:i+1]) & f
                        assert len({orig[z] for z in p[j:i+1]})==i+1-j
                        stats["proper"]+=1
                        stats['restart']+=bool(j)
                for h in drop:
                    assert h.bit_count()>=3
                    assert all(not (h&wanted) or (f&wanted)
                               for wanted in demands)
                    residue = w.copy()
                    residue.remove_edges_from(e for j,e in enumerate(edges) if h>>j&1)
                    assert all((residue.degree[v]%2==0)==isinstance(v,int) for v in w)
                    residue.remove_edges_from(e for j,e in enumerate(edges) if f>>j&1)
                    assert legal_avoid(residue,protected)
                    stats["deletions"]+=1
    assert stats["deletions"] and stats["restart"]
    print("Edge subsets and split incidences",dict(sorted(stats.items())))


def check_relay(g,leaves,marked):
    assert all(g.degree[u]==1 for u in leaves)
    assert all(g.degree[u]%2==0 for u in set(g)-leaves)
    h = g.copy()
    h.remove_edges_from(marked)
    return legal_avoid(h,leaves|{'hub'})


def relay():
    # Use the occupied hub in the middle of a second path. The marked step
    # of each new arm can be arbitrarily far from both the hub and its base.
    count = passed = reject = 0
    for r,s in product(range(1,9),repeat=2):
        for a,b in product(range(r+1),range(s+1)):
            g = nx.Graph()
            p = ['s','x']+[('a',k) for k in range(1,r)]+['hub']
            q = ['t','y']+[('b',k) for k in range(1,s)]+['hub']
            for walk in [p,q,['u','hub','v']]:
                nx.add_path(g,walk)
            f = [('u','hub'),('v','hub')]
            if a:
                f.append((p[a],p[a+1]))
            if b:
                f.append((q[b],q[b+1]))
            ans = check_relay(g,set('stuv'),f)
            assert ans==bool(a and b)
            count+=1
            passed+=ans
            reject+=not ans
    # This is the failure of the earlier flag-at-the-last-edge rule.
    print("Occupied joins",count,"accepted at arbitrary marked positions",passed,
          "negative controls failing one or both sides",reject)


def project_and_lift():
    rng = Random(8557)
    runs = visits = 0
    for _ in range(1700):
        # Build a true support for a routing on a cycle. Every replacement
        # interval has disjoint interior. Turns can share a vertex elsewhere.
        g = nx.cycle_graph(7)
        marks = []
        for j in range(rng.randint(1,4)):
            x,y = rng.sample(range(7),2)
            p = [(j,i) for i in range(12)]
            nx.add_path(g,[x]+p+[y])
            selected = []
            for i in [0,4,8]:
                g.remove_nodes_from(p[i+1:i+3])
                arm = [p[i]]+[(j,i,'a',l) for l in range(rng.randint(1,4))]+[p[i+3]]
                nx.add_path(g,arm)
                t = rng.randrange(len(arm)-1)
                selected.append(frozenset(arm[t:t+2]))
            marks.append(selected)
        assert not list(nx.bridges(g))
        # An even set is split into actual simple cycles before counting.
        basis = list(nx.cycle_basis(g))
        h = nx.Graph()
        for c in basis:
            if rng.getrandbits(1):
                for u,v in zip(c,c[1:]+c[:1]):
                    if h.has_edge(u,v):
                        h.remove_edge(u,v)
                    else:
                        h.add_edge(u,v)
        assert all(z%2==0 for v,z in h.degree)
        while h.number_of_edges():
            c = nx.find_cycle(h)
            support = {frozenset(e) for e in c}
            assert len({x for x,y in c})==len(c)
            for row in marks:
                hits = len(set(row)&support)
                assert hits in (0,3)
                visits+=hits//3
            h.remove_edges_from(c)
        runs += 1
    print("Independent replacement supports",runs,"full triples in simple components",visits)


if __name__=="__main__":
    assert __debug__
    count_all()
    relay()
    project_and_lift()
