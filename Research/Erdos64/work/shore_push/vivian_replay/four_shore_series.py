"""Check the serial decomposition and exact labelled total spectra on small cubic hosts."""

from collections import Counter
def generalized_petersen(n, step):
    edges = set()
    for i in range(n):
        for x, y in ((i, (i+1) % n), (i, i+n), (i+n, (i+step) % n+n)):
            edges.add(tuple(sorted((x, y))))
    return sorted(edges)


def cut_masks(vertices, edges):
    ids = {v: i for i, v in enumerate(vertices)}
    incident = [0] * len(vertices)
    for i, (u, v) in enumerate(edges):
        incident[ids[u]] |= 1 << i
        incident[ids[v]] |= 1 << i
    cuts = [0] * (1 << len(vertices))
    for mask in range(1, len(cuts)):
        bit = mask & -mask
        cuts[mask] = cuts[mask ^ bit] ^ incident[bit.bit_length()-1]
    return cuts


def sites(vertices, mask):
    return {v for i, v in enumerate(vertices) if mask >> i & 1}


def physical_spectrum(vertices, edges, left, right):
    adj = {v: set() for v in vertices}
    for v, w in edges:
        adj[v].add(w)
        adj[w].add(v)

    def paths(u, t, blocked, trail):
        if u in blocked:
            return
        if u == t:
            yield trail
            return
        for v in adj[u] - blocked - trail:
            yield from paths(v, t, blocked, trail | {v})

    ans = set()
    for pairing in range(2):
        a, b = left
        x, y = right[pairing], right[1-pairing]
        for p in paths(a, x, {b, y}, {a}):
            for q in paths(b, y, p, {b}):
                ans.add((pairing, len(p)+len(q)-2))
    return ans


def check_shore(vertices, edges, ends, groups, counts):
    left = (ends[0], ends[groups])
    right = tuple(x for x in ends if x not in left)
    gates = [left, right]
    capedges = edges + gates
    low = []
    for m, boundary in enumerate(cut_masks(vertices, capedges)):
        if not m or m+1 == 1 << len(vertices) or boundary.bit_count() > 2:
            continue
        assert boundary.bit_count() == 2 and boundary < (1 << len(edges))
        x = sites(vertices, m)
        if left[0] not in x:
            continue
        assert set(left) <= x and not x.intersection(right)
        low.append((x, [e for i, e in enumerate(edges) if boundary >> i & 1]))
    low.sort(key=lambda item: len(item[0]))
    layers, interfaces = [], [left]
    previous = set()
    previous_seams = set()
    for x, seam in low:
        assert previous < x
        assert len({u for edge in seam for u in edge}) == 4
        assert previous_seams.isdisjoint(seam)
        layers.append(x-previous)
        interfaces.append(seam)
        previous_seams.update(seam)
        previous = x
    layers.append(set(vertices)-previous)
    interfaces.append(right)
    global_menu = physical_spectrum(vertices, edges, left, right)
    series = {(0, 0)}
    for i, layer in enumerate(layers):
        actual = [(u, v) for u, v in edges if u in layer and v in layer]
        def port(e):
            endpoints = set(e) & layer
            assert len(endpoints) == 1
            return endpoints.pop()
        gl = interfaces[0] if not i else tuple(map(port, interfaces[i]))
        gr = interfaces[-1] if i+1 == len(layers) else tuple(map(port, interfaces[i+1]))
        localcuts = cut_masks(sorted(layer), actual + [gl, gr])
        assert min(c.bit_count() for c in localcuts[1:-1]) >= 3
        local_menu = physical_spectrum(layer, actual, gl, gr)
        series = {(a ^ b, c + d + (2 if i else 0))
                  for a, c in series for b, d in local_menu}
    assert global_menu == series and global_menu
    counts[len(layers)] += 1


def main():
    hosts = [(f"GP {n} {s}", generalized_petersen(n, s))
             for n, s in ((4, 1), (5, 1), (6, 1), (8, 1))]
    pole = [(u, v) for u in range(3) for v in range(3, 6)
            if (u, v) not in ((0, 3), (1, 4))]
    tips = (0, 1, 3, 4)
    for perm in ((0, 1, 3, 4), (0, 3, 1, 4)):
        glued = pole + [(u+6, v+6) for u, v in pole]
        glued += [(u, v+6) for u, v in zip(tips, perm)]
        hosts.append((f"two opened K3,3 {perm}", glued))
    for name, edges in hosts:
        order = max(v for e in edges for v in e) + 1
        vertices = list(range(order))
        cuts = cut_masks(vertices, edges)
        assert all(b.bit_count() >= 4 for m, b in enumerate(cuts)
                   if 2 <= m.bit_count() <= order-2)
        counts = Counter()
        for m, boundary in enumerate(cuts):
            if boundary.bit_count() != 4:
                continue
            seam = [e for i, e in enumerate(edges) if boundary >> i & 1]
            if len({v for e in seam for v in e}) != 8:
                continue
            vset = sites(vertices, m)
            ends = sorted(next(v for v in e if v in vset) for e in seam)
            body = [e for e in edges if set(e) <= vset]
            for j in (1, 2, 3):
                check_shore(sorted(vset), body, ends, j, counts)
        print(name, "fixed groupings checked by layer count", sorted(counts.items()))


if __name__ == "__main__":
    main()
