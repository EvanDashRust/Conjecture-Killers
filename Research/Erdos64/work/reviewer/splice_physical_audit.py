"""Independent physical-graph and atom-orbit check for the splice spectra."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def templates():
    all_pairs = lambda n: combinations(range(n), 2)
    yield "tetrahedron", graph(4, all_pairs(4))
    yield "K33", graph(6, product(range(3), range(3, 6)))
    yield "cube", graph(8, [(i, j) for i, j in all_pairs(8) if (i ^ j).bit_count() == 1])
    yield "Wagner", graph(8, [(i, j) for i, j in all_pairs(8) if (j-i) in (1, 4, 7)])
    pairs = [set(s) for s in combinations(range(5), 2)]
    yield "Petersen", graph(10, [(i, j) for i, j in all_pairs(10) if not pairs[i] & pairs[j]])


def orbit_reps(adj):
    """Directly enumerate adjacency-preserving bijections."""
    n = len(adj)
    edges = {(i, j) for i in range(n) for j in adj[i] if i < j}
    vertices = set(range(n))
    vertex_reps, edge_reps = [], []
    autos = []
    def extend(mapping):
        i = len(mapping)
        if i == n:
            autos.append(tuple(mapping))
            return
        for j in vertices.difference(mapping):
            if all((k in adj[i]) == (v in adj[j]) for k, v in enumerate(mapping)):
                extend([*mapping, j])
    extend([])
    unseen = vertices.copy()
    while unseen:
        v = min(unseen)
        vertex_reps.append(v)
        unseen -= {a[v] for a in autos}
    while edges:
        u, v = min(edges)
        edge_reps.append((u, v))
        edges -= {tuple(sorted((a[u], a[v]))) for a in autos}
    return len(autos), vertex_reps, edge_reps


def coarse(adj):
    """Cycle supports by enumerating edge-subsets; stored assignments as meet-in-the-middle masks."""
    edges = [(i, j) for i, ns in enumerate(adj) for j in ns if i < j]
    supports = set()
    for mask in range(1, 1 << len(edges)):
        deg, neighbors = Counter(), defaultdict(set)
        for k, (u,v) in enumerate(edges):
            if (mask >> k) & 1:
                deg[u] += 1
                deg[v] += 1
                neighbors[u].add(v)
                neighbors[v].add(u)
        if any(d != 2 for d in deg.values()):
            continue
        active = {next(iter(deg))}
        for _ in range(len(deg)):
            active |= set().union(*(neighbors[u] for u in active))
        if len(active) == len(deg):
            supports.add(tuple(sorted(active)))
    n = len(adj)
    split = n // 2
    right = list(product(range(4), repeat=n-split))
    low, high = (1,2,4,6), (1,3,7,15)
    def totals(pattern, subset):
        return sum(low[pattern[i]] for i in subset), sum(high[pattern[i]] for i in subset)
    blocks = []
    for cycle in sorted(supports, key=len):
        ls, rs = [i for i in cycle if i < split], [i-split for i in cycle if i >= split]
        bins = defaultdict(int)
        for idx, row in enumerate(right):
            bins[totals(row, rs)] |= 1 << idx
        blocks.append((ls, bins))
    @cache
    def allowed(block, a, b):
        survivors = 0
        for (c,d), mask in blocks[block][1].items():
            if max(4, 1 << (a+c-1).bit_length()) > b+d:
                survivors |= mask
        return survivors
    out = []
    for lrow in product(range(4), repeat=split):
        flags = (1 << len(right))-1
        for j,(ls,_) in enumerate(blocks):
            flags &= allowed(j, *totals(lrow,ls))
            if not flags:
                break
        while flags:
            bit = flags & -flags
            out.append(tuple((1,3,7,15)[x] for x in lrow+right[bit.bit_length()-1]))
            flags ^= bit
    return out


def lengths(adj, s, t):
    lens = set()
    def walk(v, seen):
        if v == t:
            lens.add(len(seen)-1)
            return
        for w in adj[v] - seen:
            walk(w, seen | {w})
    walk(s, {s})
    return tuple(sorted(lens))


def dyadic_free(adj):
    # Each cycle is a popped edge plus a simple path in the remaining graph.
    for v, ns in enumerate(adj):
        for w in list(ns):
            if v >= w:
                continue
            ns.remove(w)
            adj[w].remove(v)
            ws = lengths(adj, v, w)
            ns.add(w)
            adj[w].add(v)
            if any((d+1).bit_count() == 1 for d in ws):
                return False
    return True


def expand(base, pieces):
    edges, sockets, outer = [], [], []
    size = 0
    for v,(adj, ordered) in enumerate(pieces):
        edges.extend((size+i, size+j) for i,ns in enumerate(adj) for j in ns if i < j)
        sockets.append(dict(zip(sorted(base[v]),[size+i for i in ordered])))
        if len(base[v]) == 2:
            outer.append(size+ordered[-1])
        size += len(adj)
    edges.extend((sockets[i][j], sockets[j][i]) for i,ns in enumerate(base) for j in ns if i < j)
    return graph(size, edges), outer


def menus(adj, ports):
    return tuple(lengths(adj, i, j) for i,j in combinations(ports,2))


def audit():
    tasks = []
    orbit_sizes = {}
    for name, adj in templates():
        group, vs, es = orbit_reps(adj)
        orbit_sizes[name] = (group, len(vs), len(es))
        jobs = []
        for v in vs:
            remain = [i for i in range(len(adj)) if i != v]
            jobs.append(("vertex", [{remain.index(j) for j in adj[i] if j != v} for i in remain]))
        for u,v in es:
            base = [ns.copy() for ns in adj]
            base[u].remove(v)
            base[v].remove(u)
            jobs.append(("edge",base))
        for kind,base in jobs:
            rows = coarse(base)
            print(name,kind,"coarse",len(rows))
            if kind == "edge":
                assert not rows
            tasks += [(sum(row), name, base, row) for row in rows]
    assert list(orbit_sizes.values()) == [(24,1,1),(72,1,1),(48,1,1),(16,1,2),(120,1,1)]
    reps = {1: {((0,),)*3: ([set()], (0,0,0))}}
    counts = Counter()
    for n,name,base,row in sorted(tasks, key=lambda item: item[0]):
        def choices(k):
            orientations = {}
            for adj,ports in reps[k].values():
                for p in permutations(ports):
                    orientations[menus(adj,p)] = adj,p
            return list(orientations.values())
        for pieces in product(*(choices(k) for k in row)):
            phys,ports = expand(base,pieces)
            if dyadic_free(phys):
                key = tuple(sorted(menus(phys,ports)))
                reps.setdefault(n, {}).setdefault(key, (phys,ports))
                counts[name,n] += 1
    got = set()
    for n,profiles in sorted(reps.items()):
        for p in profiles:
            assert all(q == tuple(range(q[0],q[-1]+1)) for q in p)
            limits = tuple((q[0],q[-1]) for q in p)
            print(n, limits)
            got.add((n, limits))
    assert got == {(1, ((0,0),)*3), (3, ((1,2),)*3),
                   (7, ((2,6),(2,6),(3,6))), (7, ((2,6),)*3),
                   (15, ((3,14),(3,14),(5,14)))}
    assert counts == {("tetrahedron",3):1,("tetrahedron",7):3,("tetrahedron",15):3,("K33",7):2}
    print("physical survivors", dict(counts))


if __name__ == "__main__":
    audit()
