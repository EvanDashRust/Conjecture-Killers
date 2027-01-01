"""Structural tests for the rooted and side arguments.
Graph-only examples deliberately need not avoid powers of two.
"""
from itertools import combinations, product
from math import isqrt
from random import Random
import networkx as nx


def paths(g, x, target=None):
    def visit(p):
        if target is None or p[-1] in target:
            yield p
        if target is not None and p[-1] in target:
            return
        for v in g[p[-1]]:
            if v not in p:
                yield from visit(p+[v])
    return visit([x])


def blocks(g, x):
    """Root the vertex/block incidence tree at original vertex x."""
    tree = nx.Graph()
    tree.add_nodes_from(g)
    for j, sites in enumerate(nx.biconnected_components(g), 1):
        tree.add_edges_from((-j, v) for v in sites)
    assert nx.is_tree(tree)
    t = nx.bfs_tree(tree, x)
    down = {v: {i for i in nx.descendants(t, v) | {v} if i >= 0} for v in t}
    pred = {v: next(t.predecessors(v)) for v in t if v != x}
    return t, down, pred


def cut_tests(graphs):
    rng = Random(718033)
    checks = partial = lights = repeated = 0
    for g in graphs:
        n = len(g)
        for size in range(3, n):
            for subset in combinations(g, size):
                s = set(subset)
                rest = g.subgraph(set(g)-s)
                for part in nx.connected_components(rest):
                    q = rest.subgraph(part).copy()
                    for x in q:
                        t, down, pred = blocks(q, x)
                        heavy = {v for v in q if sum(len(set(g[u]) & s)
                                                          for u in down[v]) >= 3}
                        assert x in heavy
                        first = {v for v in q if v not in heavy and
                                 pred[pred[v]] in heavy}
                        assert sum(len(down[v]) for v in first)+len(heavy) == len(q)
                        for v in first:
                            w = down[v]-{v}
                            if not w:
                                continue
                            lights += 1
                            assert nx.is_connected(g.subgraph(w))
                            labels = [j for i in w for j in g[i] if j in s]
                            assert len(labels) == len(set(labels)) == 2
                            assert not set(g[v]) & s
                            # Every descendant block has both contact edges below it.
                            for a in nx.descendants(t,v):
                                if a < 0:
                                    assert sorted(j for i in down[a] for j in g[i]
                                                  if j in s) == sorted(labels)
                        for d in {pred[v] for v in first}:
                            group = sorted(v for v in first if pred[v] == d)
                            w = pred[d]
                            assert w not in group
                            b = q.subgraph(set(t.successors(d)) | {w})
                            if len(group) > 1:
                                repeated += 1
                            for i in group:
                                # Paths in the parent block to arbitrary selected
                                # targets followed by a chosen descendant path.
                                enter = nx.shortest_path(q, x, w)
                                p1 = max((p for p in paths(b, w, {i})), key=len)
                                targets = {u for u in down[i] if rng.randrange(3)} or {i}
                                p2 = max((p for p in paths(q.subgraph(down[i]), i)
                                          if p[-1] in targets), key=len)
                                route = enter[:-1]+p1[:-1]+p2
                                assert len(route) == len(set(route))
                                assert nx.is_simple_path(q, route)
                                assert route[0] == x and route[-1] in targets
                                partial += 1
                        checks += 1
    print("rooted cuts", checks, "nontrivial first light portions", lights)
    print("multi-site groups", repeated, "two-stage target routes", partial)


def transition_tests(graphs):
    cases = equal = dropped = 0
    for g in graphs:
        cs = [set(tuple(sorted(pair)) for pair in zip(c,c[1:]+c[:1]))
              for c in nx.simple_cycles(g)]
        for e in g.edges:
            if any(g.degree(v) != 3 for v in e):
                continue
            e = tuple(sorted(e))
            containing = [c for c in cs if e in c]
            for f in g.edges:
                f = tuple(sorted(f))
                if e == f:
                    continue
                cases += 1
                through = [c for c in containing if f in c]
                lower = max(len(c)-2 for c in through)+len(set(e)&set(f))
                assert lower >= 2
                if lower == 2:
                    equal += 1
                    assert len(g) == 4 and g.number_of_edges() == 6
                    sides = set.union(*through)-{e,f}
                    assert len(sides) == 4 and sides in cs
                    # Increasing even one of the four real flank prices
                    # destroys the two-unit equality.
                    for a in sides:
                        assert max(len(c)-2+(a in c) for c in through) >= 3
                        dropped += 1
    print("rigid choices", cases, "two-unit equalities forcing square", equal,
          "flank increases", dropped)


def side_families(graphs):
    total = unequal = 0
    seen = set()
    sides = []
    for g in graphs:
        for a,b in g.edges:
            if g.degree(a) != 3 or g.degree(b) != 3:
                continue
            for x in sorted(set(g[a]) & set(g[b])):
                inside = set(g)-{x,a,b}
                if not inside or not nx.is_connected(g.subgraph(inside)):
                    continue
                h = g.copy()
                h.remove_edges_from([(x,a),(x,b),(a,b)])
                ext = {a,b}
                w = h.subgraph(inside | {x})
                p = max(map(len,paths(w,x)))-1
                choices = list(paths(h,x,ext))
                assert {z[-1] for z in choices} == ext
                best = max(choices, key=len)
                q = len(best)-1
                assert 15*(q+1) >= p and nx.is_simple_path(h, best)
                total += 1
                costs = [max(len(c) for c in choices if c[-1] == t)-1
                         for t in (a,b)]
                unequal += costs[0] != costs[1]
                # Give the two labels separate names and keep the true joint.
                perm = {x:0, a:-1, b:-2}
                perm.update((v,i) for i,v in enumerate(sorted(inside),1))
                key = tuple(sorted(tuple(sorted((perm[u],perm[v]))) for u,v in h.edges))
                if key not in seen:
                    seen.add(key)
                    sides.append((nx.relabel_nodes(h,perm),p))
    print("closed three-site portions", total, "unequal contact maxima", unequal)
    return sides


def detours(sides):
    rng = Random(932831)
    routes = old_charge = repeated = matched = 0
    for _ in range(350):
        h = nx.Graph()
        # Labels 0..7 form the new connected cut. 8 and 9 are old contacts.
        nx.add_path(h,range(8))
        h.add_nodes_from([8,9])
        k = rng.randint(4,7)
        parent = list(range(10,10+k))
        nx.add_cycle(h,parent)
        arms = {}
        for i, u in enumerate(parent):
            a, b = rng.sample([2,3,4,5],2)
            if i < 2 and rng.randrange(2):
                b = 8+i
            g,p = rng.choice(sides)
            mapping = {0:u,-1:a,-2:b}
            mapping.update((v,(u,v)) for v in g if v > 0)
            w = nx.relabel_nodes(g,mapping)
            h.add_edges_from(w.edges)
            q = max(paths(w,u,{a,b}),key=len)
            cont = max(paths(w.subgraph(set(w)-{a,b}),u),key=len)
            assert len(cont)-1 == p
            arms[u] = (p,q,cont,{a,b})
        # Root in the connected cut, including cases where a selected
        # return ends at the root. Each group can have two old exceptions.
        old = {u for u in parent if max(arms[u][3]) >= 8}
        assert len(old) <= 2
        old_charge += len(old)
        fresh = [u for u in parent if u not in old]
        first = max(fresh,key=lambda u: arms[u][0])
        pj,qj,_,labels = arms[first]
        for other in fresh:
            if other == first:
                continue
            pi,_,tail,labs = arms[other]
            assert pj >= pi
            repeated += bool(labels & labs)
            matched += labels == labs
            cross = nx.shortest_path(h.subgraph(parent),first,other)
            for x in (0, qj[-1]):
                approach = nx.shortest_path(h.subgraph(range(8)),x,qj[-1])
                path = approach[:-1]+qj[:0:-1]+cross[:-1]+tail
                assert len(path) == len(set(path))
                assert nx.is_simple_path(h,path)
                assert (len(path)-1+1-pi)*15 >= pj
                assert all(v not in {8,9} for v in path)
                routes += 1
    print("two-side detours",routes,"old-contact charges",old_charge)
    print("pairs with shared new contacts",repeated,"including identical pairs",matched)


def costs():
    n = 0
    for h in range(4,21):
        for p in range(64*h+1,8193):
            k = isqrt(p*h)
            k += k*k < p*h
            assert k <= 2*isqrt(p*h)+1
            assert 32*15*(p+1) <= 31*16*p
            assert 31*64**2 <= 32*63**2
            assert 8*12+8*12+64*4+110+36 < 2048
            n += 1
    for j in range(1,258):
        assert 2*(j+1) <= 2**(j+1)
        for i in range(j+1):
            # Entropy inequality with 0^0 = 1.
            assert j**j <= 2**j*i**i*(j-i)**(j-i)
    print("threshold pairs",n,"entropy inequalities",257*260//2)


def splitting():
    # Small prefix trees. A largest successor class retains at least half.
    def compute(words):
        if not words or not words[0]:
            return 0
        children = [[w[1:] for w in words if w[0] == a] for a in (0,1)]
        return int(all(children))+compute(max(children,key=len))
    calls = 0
    for k in range(1,5):
        w = list(product((0,1),repeat=k))
        for bits in range(1,1 << len(w)):
            words = [v for i,v in enumerate(w) if bits >> i & 1]
            assert 2**compute(words) >= len(words)
            calls += 1
    print("binary history sets",calls)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    graphs = [g for g in nx.graph_atlas_g() if len(g) >= 4
              and min(dict(g.degree).values()) >= 3 and nx.node_connectivity(g) >= 3]
    cut_tests(graphs)
    transition_tests(graphs)
    detours(side_families(graphs))
    costs()
    splitting()
