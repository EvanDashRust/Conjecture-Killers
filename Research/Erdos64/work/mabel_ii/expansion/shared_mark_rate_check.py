"""Local controls for shared_mark_effective, _scores, _program and _growing.
No LP or asymptotic parameter is evaluated.
"""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


counts = Counter()
rng = Random(814733)


def subsets(vs, start=0, end=None):
    vs = sorted(vs)
    for size in range(start, min(len(vs), len(vs) if end is None else end)+1):
        for a in combinations(vs, size):
            yield set(a)


def boundary(g, vertices):
    return set().union(*(set(g[v]) for v in vertices))-vertices


def min_hit(g, families):
    for mask in subsets(g):
        if all(mask & a for a in families):
            return mask


def max_pack(families):
    best = {frozenset(): 0}
    for a in families:
        for b, val in list(best.items()):
            if not a & b:
                w = frozenset(a|b)
                best[w] = max(best.get(w, 0), 1+val)
    return max(best.values())


def ear_case(g, root, m, marks, lows):
    cyc = next(c for c in nx.simple_cycles(g) if root in c and m in c)
    at = set(cyc)
    paths = []
    for v,w in combinations(sorted(at),2):
        p = g.subgraph((set(g)-at)|{v,w})
        for order in nx.all_simple_paths(p,v,w):
            if set(order[1:-1]) & marks:
                paths.append(set(order))
    cut = min_hit(g, paths)
    packing = max_pack(paths)
    assert len(cut) <= 2*packing
    k = max([int(root in marks)]+[len(set(p)&marks) for v in g if v != root
                for p in nx.all_simple_paths(g,root,v)])
    assert packing <= 2*k*(1+4*k*k)
    if paths:
        counts["nonempty_ear_families"] += 1
    Y = lows | cut | (marks & at) | {root}
    assert len(Y) <= len(lows)+4*k*(1+4*k*k)+2*k+1
    f = g.subgraph(set(g)-Y)
    R = at-Y
    for a,b in combinations(sorted(R),2):
        for p in nx.all_simple_paths(f,a,b):
            R.update(p)
    assert not R & marks
    comps = list(nx.connected_components(f.subgraph(set(f)-R)))
    for w in comps:
        assert len(boundary(f,w)) <= 1
        # In this 2-connected fixture a branch behind one site must see Y.
        assert boundary(g,w)&Y
    for U in subsets(set(g)-Y,1):
        D = boundary(g,U)
        if D&Y:
            continue
        assert D
        links = set()
        pieces = 0
        charge = 0
        for w in comps:
            if w&U or boundary(f,w)&U:
                assert w&D
            if w&U:
                pieces += 1
                j = (w&U) | boundary(g,w&U)
                charge += len(j-U)+len((j&U)-w)
                assert len(j&at) <= 1 and root not in j and m not in j
                for a in nx.connected_components(g.subgraph(j)):
                    if a&at:
                        x = next(iter(a&at))
                    else:
                        preferred = next(iter(at-{root}))
                        path = nx.shortest_path(g.subgraph(set(g)-{root}),preferred,min(a))
                        x = next(v for v in path if v in a)
                    cost = max([int(x in marks)]+[len(set(p)&marks) for v in a if v != x
                                for p in nx.all_simple_paths(g.subgraph(a),x,v)])
                    assert cost <= k-1
                    counts["reduced_rooted_components"] += 1
            links.update(boundary(f,w)&U)
        assert pieces <= len(D) and charge <= 2*len(D)
        assert len(links) <= len(D)
        bare = (R&U)-links
        assert boundary(g,bare) <= (D|links)
        assert not (bare|boundary(g,bare)) & (marks|Y)
        counts["closed_tests"] += 1
    counts["rooted_cycles"] += 1


def dyadic(length):
    return length >= 4 and not length & (length-1)


def table(g):
    # Verify the price flags and shared degree histogram on actual
    # finite atlas graphs. A star deletion creates marks at its leaves.
    n = len(g)
    assert not any(dyadic(len(c)) for c in nx.simple_cycles(g))
    z = {i for i in g if g.degree(i) < 3}
    if rng.randrange(2) and n >= 2:
        z.update((0,n-1))
    deg = Counter(g.degree(v) for v in set(g)-z)
    for d in range(3,7):
        y = z|{i for i in g if g.degree(i) > d}
        f = g.subgraph(set(g)-y)
        assert len(f) == sum(deg[i] for i in range(3,d+1))
        assert (len(y)-len(z))*(d+1) <= 4*n
        cold = {i for i in f if g.degree(i) > f.degree(i)}
        flags = {p:set() for p in (2,4,8)}
        for p in (2,4,8):
            winners = set()
            for a,b in combinations(sorted(y),2):
                h = g.subgraph(set(f)|{a,b})
                for path in nx.all_simple_paths(h,a,b,cutoff=p):
                    if len(path)-1 == p and not flags[p]&set(path[1:-1]):
                        assert (a,b) not in winners
                        winners.add((a,b))
                        flags[p].update(path[1:-1])
            assert len(flags[p]) <= 2*(p-1)*len(y)
        assert all(x in flags[2] for x in cold if g.degree(x)-f.degree(x) >= 2)
        for a,b in combinations(sorted(cold),2):
            for path in nx.all_simple_paths(f,a,b):
                if dyadic(len(path)+1):
                    assert flags[len(path)+1] & set(path)
                    counts["intercepted_flag_paths"] += 1
        for r in (1,2):
            # One cylinder transport check with full endpoint truncation.
            balls = {i:set(nx.single_source_shortest_path_length(f,i,cutoff=r)) for i in f}
            sent = sum(len(a & cold) for a in balls.values())
            received = sum(len(balls[i]) for i in cold)
            assert sent == received
        counts["histogram_tables"] += 1


def constants():
    for _ in range(500):
        R = rng.randint(16, 10**25)
        a = rng.randint(1,R//16)
        b = 10**4*R
        l = 1+(b+1).bit_length()
        u = (10**6*R*l)**5
        y = u//(10**6*R*l)
        d = y
        total = (1+8*l)*y+7*d+4*u//b
        assert total*8*R <= u
        n = u//8
        assert 16*a*(1+total)+n < 16*n
        j = rng.randint(1,R)
        # Cubed logarithmic budget at an explicit oversized scale.
        exponent = 3*(340200+j.bit_length())
        assert (16*j*(exponent+1))**3 <= 1 << (exponent-3*340000)
        assert (16*j)**30 <= (16*R)**30
        counts["finite_threshold_rows"] += 1


if __name__ == "__main__":
    assert __debug__
    for g in nx.graph_atlas_g():
        if not g or not nx.is_connected(g):
            continue
        if not any(dyadic(len(c)) for c in nx.simple_cycles(g)):
            table(g)
        if len(g) < 3 or not nx.is_biconnected(g):
            continue
        for j in range(2):
            root, m = rng.choice(list(g)), rng.choice(list(g))
            mark = {m}|{i for i in g if rng.randrange(4)==0}
            z = {i for i in g if j and rng.randrange(5)==0}
            ear_case(g,root,m,mark,z)
    constants()
    for k in sorted(counts):
        print(k, counts[k])
    print("PASS. Local charges and programs only. No asymptotic threshold evaluated.")
