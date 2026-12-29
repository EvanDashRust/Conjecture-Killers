"""Finite controls for three_scale_cut.md and its two aggregate inputs."""

from collections import defaultdict
from itertools import combinations
from math import comb
from random import Random


rng = Random(326401)


def e(x, y):
    assert x != y
    return (x, y) if x < y else (y, x)


def inside(edges, sites):
    return {(x, y) for x, y in edges if x in sites and y in sites}


def vertices(edges):
    return {z for pair in edges for z in pair}


def outside(edges, s):
    return vertices({pair for pair in edges if s.intersection(pair)}) - s


def reach(edges, initial, forbidden=frozenset()):
    frontier = set(initial) - forbidden
    visited = set()
    neighbors = defaultdict(set)
    for x, y in edges:
        neighbors[x].add(y)
        neighbors[y].add(x)
    while frontier:
        x = frontier.pop()
        visited.add(x)
        frontier.update(neighbors[x] - visited - forbidden)
    return visited


def comps(edges, sites):
    todo = set(sites)
    edges = inside(edges, todo)
    while todo:
        component = reach(edges, {min(todo)})
        todo -= component
        yield component


def paths(edges, start, targets, prefix=()):
    # Stop at first terminal.
    if start in targets:
        yield prefix + (start,)
        return
    for x in outside(edges, {start}):
        if x not in prefix:
            yield from paths(edges, x, targets, prefix+(start,))


def traversal_control():
    n_good = n_examined = 0
    x, h = -2, -1
    for n in range(1, 6):
        a = set(range(n))
        candidates = list(combinations(range(n), 2))
        x_links = [(i,) for i in range(n)] + candidates
        for mask in range(1 << len(candidates)):
            inside_a = {edge for j, edge in enumerate(candidates) if mask >> j & 1}
            if reach(inside_a, {0}) != a:
                continue
            for neighbors in x_links:
                # The unique inward socket of h can be 0 by relabeling.
                real = inside_a | {e(0, h)} | {e(x, i) for i in neighbors}
                aux = real | {e(x, h)}
                sites = a | {x, h}
                n_examined += 1
                if not all(reach(aux, {min(sites - {w})}, {w}) == sites - {w} for w in sites):
                    continue
                n_good += 1
                options = list(paths(real, x, {h}))
                assert options and all(len(set(p)) == len(p) for p in options)
                p_max = max(map(len, options)) - 1
                assert {e(u, v) for p in options for u, v in zip(p, p[1:])} == real
                for z_socket in a:
                    assert any(z_socket in p and p.index(z_socket)+1 <= p_max for p in options)
    return n_examined, n_good


def heavy_order_control():
    # A fixed interlacing gives one cycle with the old long arcs.
    for ears, keep in [
        ([(1, 3), (2, 4)], [(2, 3), (4, 1)]),
        ([(1, 6), (2, 5), (3, 8), (4, 7)], [(2, 3), (4, 5), (6, 7), (8, 1)]),
    ]:
        combined = {e(*edge) for edge in ears+keep}
        s = vertices(combined)
        assert reach(combined, {1}) == s
        assert all(len(outside(combined, {i})) == 2 for i in s)
    # Every two labels can reverse their relative order at most over two bins.
    assert not any(all(((bits >> i) ^ (bits >> j)) & 1 for i, j in combinations(range(3), 2))
                   for bits in range(8))
    valid = 0
    for n in range(2, 7):
        tests = list(combinations(range(n), 2))
        conflicts = [(tests.index((i, k)), tests.index((j, l)))
                     for i, j, k, l in combinations(range(n), 4)]
        for mask in range(1 << len(tests)):
            if any((mask >> a) & (mask >> b) & 1 for a, b in conflicts):
                continue
            assert mask.bit_count() <= 2*n
            valid += 1
    smallest = 1
    for t in (16, 32, 64, 128, 256, 512, 1024, 2048):
        for k in range(t, 2*t):
            witness = (comb(k, 2)-2*k) * (1-1/(2*t))**(k-2)/(2*t)**2
            smallest = min(smallest, witness)
            assert witness > 1/128
    return valid, smallest


def tile_fixture():
    # Structural fixture. The arbitrary labels "failure", "long", "offer"
    # model the three possible payments, without assuming random dyadic graphs.
    b = rng.randrange(8, 18)
    n = b * rng.randrange(3, 7)
    d3 = rng.randrange(2, b)
    rim = set(range(n))
    old = {e(i, (i+1) % n) for i in rim}
    edges = set(old)
    v = n
    def new():
        nonlocal v
        v += 1
        return v
    z = set(rng.sample(range(n), n//12)) | {new() for _ in range(4)}
    h = z | set(rng.sample(range(n), n//8))
    for _ in range(n//2):
        u = rng.randrange(n)
        if rng.randrange(4) == 0:
            w = rng.choice(sorted(z - {u}))
        else:
            w = (u + rng.randrange(1, d3)) % n
        edges.add(e(u, w))
    for _ in range(n//4):
        first = rng.randrange(n)
        segment = [(first+i) % n for i in range(d3)]
        hub = new()
        h.add(hub)
        for _ in range(rng.randrange(3)):
            edges.add(e(hub, rng.choice(segment)))
        for _ in range(rng.randrange(1, 5)):
            sites = [new() for _ in range(rng.randrange(1, 7))]
            edges.add(e(hub, sites[0]))
            for i in range(1, len(sites)):
                edges.add(e(sites[i], rng.choice(sites[:i])))
            if len(sites) > 2 and rng.randrange(2):
                edges.add(e(*rng.sample(sites, 2)))
            for _ in range(rng.randrange(4)):
                edges.add(e(rng.choice(sites), rng.choice(segment)))
            if rng.randrange(3) != 0:
                edges.add(e(rng.choice(sites), rng.choice(sorted(z))))
    all_sites = vertices(edges) | h
    arcs = [[(j+i) % n for i in range(b+1)] for j in range(0, n, b)]
    boundary = {x for a in arcs for i, x in enumerate(a) if min(i, b-i) <= d3}
    charged = set(h) | boundary
    pieces = [{e(u, w) for u, w in zip(a, a[1:])} for a in arcs]
    assigned = {}
    for i, f in enumerate(comps(edges, all_sites - rim - z)):
        contacts = outside(edges, f) & (rim - z)
        if not contacts:
            continue
        assert all(min((x-y) % n, (y-x) % n) < d3 for x, y in combinations(contacts, 2))
        dest = next((j for j, a in enumerate(arcs) if contacts <= set(a)), None)
        if dest is not None:
            for w in f:
                assigned[w] = dest
            # Direct incidences at retained S1-S3 sites.
            pieces[dest].update(inside(edges, (f & h) | contacts) - inside(edges, contacts))
        else:
            assert contacts <= boundary
    offers = set()
    for u, w in edges-old:
        if u in rim-z and w in z:
            offers.add(u)
        if w in rim-z and u in z:
            offers.add(w)
        if {u, w} <= rim-z:
            j = next((j for j, a in enumerate(arcs) if {u, w} <= set(a)), None)
            if j is None:
                assert {u, w} <= boundary
            else:
                pieces[j].add(e(u, w))
    # Recover each return core by exhaustive first-contact traversals.
    regions = []
    failed = set()
    long_joints = set()
    total_r = set()
    for w in comps(edges, all_sites - rim - h):
        t = outside(edges, w) & (rim - h)
        if not t:
            continue
        local = inside(edges, w | t)-inside(edges, t)
        r = set()
        for t0 in t:
            for p in paths(local, t0, t-{t0}):
                r.update(e(a, b0) for a, b0 in zip(p, p[1:]))
        if len(t) >= 2:
            assert t <= vertices(r)
            assert not (outside(local, t)-vertices(r))
        rv = vertices(r) | t
        total_r.update(r)
        hanging = []
        if outside(edges, rv-t) & z:
            offers |= t
        for a in comps(local, w-rv):
            joint = outside(local, a)
            assert len(joint) == 1
            joint = next(iter(joint))
            hit = outside(edges, a) & z
            if hit:
                status = rng.randrange(3)
                if status == 0:
                    offers |= t
                if status == 1:
                    failed.add(joint)
                if status == 2:
                    long_joints.add(joint)
            hanging.append((a, joint, bool(hit)))
        regions.append((w, t, r, rv, hanging))
    # An arbitrary inclusion-minimal cut of bad joints. Terminal deletions allowed.
    k = vertices(total_r) | (long_joints & rim)
    order = sorted(k)
    rng.shuffle(order)
    for site in order:
        k.remove(site)
        if reach(total_r, rim-h, k) & long_joints:
            k.add(site)
    assert not reach(total_r, rim-h, k) & long_joints
    charged |= offers | k | failed
    for w, t, r, rv, hanging in regions:
        if t <= offers or min(w) not in assigned:
            continue
        target = assigned[min(w)]
        assert all(assigned[x] == target for x in w)
        arc = set(arcs[target])
        active = reach(r, t, k)
        keep = active | (outside(r, active) & k)
        pieces[target].update(inside(r, keep))
        assert not active & long_joints
        for a, joint, hit in hanging:
            if joint not in active:
                continue
            if hit:
                assert joint in failed
                continue
            keep.update(a)
            pieces[target].update(inside(edges, a | {joint}))
        for x in keep-rim:
            for y in outside(edges, {x}) & (h-z):
                assert y not in rim or y in arc
                pieces[target].add(e(x, y))
    seen_v, seen_e = set(), set()
    total_restored = 0
    for a, piece in zip(arcs, pieces):
        keep = reach(piece, {a[0]})
        piece = inside(piece, keep)
        assert set(a) <= keep
        assert keep & rim == set(a)
        assert (keep & seen_v) <= {a[0], a[-1]}
        assert not piece & seen_e
        for x in keep-charged:
            assert outside(edges, {x}) == outside(piece, {x})
        total_restored += len(keep-rim)
        seen_v.update(keep)
        seen_e.update(piece)
    assert old <= seen_e
    return len(regions), len(k), len(failed), len(long_joints), total_restored


def coefficients():
    for ell in range(1, 250):
        q2 = 9*ell
        marks = 2*ell + q2 + 2*(q2+1)*ell + 4*ell
        q6 = 22
        enlarged = q6 + 6*(q6+1)
        assert marks + 7*enlarged + 4 <= 2000*ell**2
    for t in range(3, 401):
        lam, x, u, w = t*t, t**5, t**12, t**16
        assert lam < x < 6*x < x*x < u < u + 10*x + 5*lam < w
        assert 2*lam**120 + w + lam < lam**130
        assert 2*lam**130 + w + lam < lam**150


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("hinge graphs and accepted traversals", *traversal_control())
    count, minimum = heavy_order_control()
    print("noncrossing edge sets and minimum selection probability", count, f"{minimum:.7f}")
    totals = [0]*5
    for _ in range(300):
        totals = [a+b for a, b in zip(totals, tile_fixture())]
    print("regions, cut sites, failures, long joints and restored off-rim sites", *totals)
    coefficients()
    print("aggregate loss and exponent controls OK")
