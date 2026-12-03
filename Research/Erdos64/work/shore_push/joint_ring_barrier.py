"""All order-at-most-264 ring substitutions and all pair-syndrome weight identities."""

from collections import Counter
from itertools import combinations, product
from random import Random
from verify_disjoint_scales import Shore, make_right


def make_equal_order_left():
    g = Shore()
    rows = [g.path(0, 1, 16)]
    for width in (14, 12, 10):
        out = []
        for route in rows:
            old = route[1:-1]
            assert len(old)-1 == width
            new = g.path(old[0], old[-1], width)
            out.extend((old, new))
        rows = out
    for route in rows[:3]:
        g.path(route[2], route[8], 6)
    a, b, c, d, e, f = [g.vertex() for _ in range(6)]
    g.path(0, a, 1); g.path(b, 1, 1)
    g.path(a, c, 3); g.path(d, b, 2)
    g.path(c, d, 6); g.path(c, d, 8)
    g.path(a, e, 1); g.path(f, b, 1)
    g.path(e, f, 8); g.path(e, f, 2)
    return g


def make_small():
    g = Shore()
    for n, first in ((3, 1), (3, 7)):
        left = g.vertex()
        stem = g.path(0, left, first)
        if first == 7:
            repeated = g.path(stem[1], stem[6], 5)
            g.path(repeated[1], repeated[4], 3)
        for i in range(n):
            right = g.vertex()
            g.path(left, right, 1)
            g.path(left, right, 2)
            if i < n-1:
                left = g.vertex()
                g.path(right, left, 1)
        g.path(right, 1, 1)
    return g


def check_physical(g, order):
    adj = g.adj
    assert len(adj) == order and all(len(star) in (2, 3) for star in adj)
    assert len(adj[0]) == len(adj[1]) == 2
    for omitted in range(order):
        start = int(omitted == 0)
        queue = [start]
        visited = {start}
        for v in queue:
            for w in adj[v] - visited - {omitted}:
                visited.add(w)
                queue.append(w)
        assert len(visited) == order-1
    paths, cycles = set(), set()
    for s in range(order):
        def dfs(v, seen):
            for w in adj[v]:
                if w == s and len(seen) >= 3:
                    cycles.add(len(seen))
                elif w > s and w not in seen:
                    if s == 0 and w == 1:
                        paths.add(len(seen))
                    dfs(w, seen | {w})
        dfs(s, {s})
    assert all(l & (l-1) for l in cycles)
    print("order", order, "terminal menu", sorted(paths), "internal dyadic count", 0,
          "ordinary degree-two vertices", sum(len(adj[i]) == 2 for i in range(2, order)))
    return paths


def gf2rank(words):
    basis = {}
    for w in words:
        while w and w.bit_length() in basis:
            w ^= basis[w.bit_length()]
        if w:
            basis[w.bit_length()] = w
    return len(basis)


def syndrome_classes():
    prior = []
    targets, labels, representatives, all_pairs = [], [], [], []
    rng = Random(64)
    supports = set()
    for size in (10, 10, 10, 9, 9, 9, 9):
        for _ in range(200):
            g = [0] + [rng.randrange(128) << 1 for _ in range(7)]
            points = list(range(1, 64))
            rng.shuffle(points)
            idx = [(a, 0) for a in range(1, 8)] + [(0, 1), (0, 2)]
            words = []
            for a, b in idx[:size-1]:
                word = 0
                for i, uv in enumerate(points):
                    u, v = divmod(uv, 8)
                    f = ((a & u).bit_count() + (b & v).bit_count() + (g[a] >> v)) % 2
                    word |= f << i
                words.append(word)
            if gf2rank(prior+words) == len(prior)+size-1:
                break
        else:
            raise AssertionError("no extension from the chosen seed")
        prior.extend(words)
        rows = [0] + words
        base = len(labels)
        label = len(representatives)+1
        representatives.append(base)
        labels.extend([label]*size)
        targets.extend((1 << base) | (1 << (base+j)) for j in range(1,size))
        for i,j in combinations(range(size), 2):
            x, y = rows[i], rows[j]
            assert (x ^ y).bit_count() == 32 and (x ^ y) not in supports
            supports.add(x ^ y)
            all_pairs.append((x^y, (1 << (base+i)) | (1 << (base+j))))
        for x, y, z in combinations(rows, 3):
            t = (x ^ y, y ^ z, z ^ x)
            assert t[0] ^ t[1] ^ t[2] == 0
            assert (t[0] | t[1] | t[2]).bit_count() == 48
    assert len(prior) == gf2rank(prior) == 59
    assert len(supports) == 279
    # Complete both bases, preserving parity, and produce the full column map.
    for i in range(1,63):
        even = 1 | (1 << i)
        if gf2rank(prior+[even]) > len(prior):
            prior.append(even)
    assert len(prior) == 62
    prior.append(1)
    for parity in (0,1):
        for mask in range(1,128):
            chosen = [i for i in range(7) if mask & (1 << i)]
            if len(chosen)%2 != parity:
                continue
            label_sum, z = 0, 0
            for i in chosen:
                label_sum ^= i+1
                z |= 1 << representatives[i]
            if label_sum == 0 and gf2rank(targets+[z]) > len(targets):
                targets.append(z)
        assert len(targets) == 62+parity
    paired_basis = {}
    for x,y in zip(prior,targets,strict=True):
        while x.bit_length() in paired_basis:
            u,v = paired_basis[x.bit_length()]
            x ^= u
            y ^= v
        assert x
        paired_basis[x.bit_length()] = x,y
    def mapped(x):
        y = 0
        while x:
            u,v = paired_basis[x.bit_length()]
            x ^= u
            y ^= v
        return y
    columns = [mapped(1 << i) for i in range(63)]
    assert gf2rank(columns) == 63
    for col in columns:
        s = 0
        for i,l in enumerate(labels):
            if col & (1 << i):
                s ^= l
        assert s == 0 and col.bit_count()%2 == 1
    assert all(mapped(x) == y for x,y in all_pairs)
    print("66 rows, 7 classes, pair supports", len(supports), "all weight 32, difference rank 59")
    print("full exact column rank 63, image is Fano-label kernel, all columns odd,"
          " column weight range", min(v.bit_count() for v in columns), max(v.bit_count() for v in columns))


def ring_verification(A, B, D):
    N = 264
    outcomes = Counter()
    misses = []
    for a,b,d in product(range(3), range(3), range(9)):
        n = a+b+d
        if not n:
            continue
        # A fusion saves one site. Even n=9 all-small pieces cost >=9*31>N.
        charges = {0}
        for count, menu in ((a,A), (b,B), (d,D)):
            for _ in range(count):
                charges = {p+q for p in charges for q in menu}
        for h in range(n+1):
            order = 132*(a+b) + 32*d - (n-h)
            if order > N:
                continue
            hit = any(x+h >= 4 and not ((x+h) & (x+h-1)) for x in charges)
            outcomes[order == N, hit] += 1
            if not hit:
                misses.append((a,b,d,h,order))
    assert outcomes == {(False, True): 90, (True, True): 2, (True, False): 1}
    assert misses == [(1,1,0,2,264)]
    print("90 of 90 smaller spectra hit; 2 of 3 equal-order spectra hit; sole miss", misses[0])


def small_pads():
    tokens = ("Bw", "FANTO", "FCS~?", "N???GgIcAOEAIA`OGS?")
    result = []
    for token in tokens:
        n = ord(token[0])-63
        stream = "".join(f"{ord(c)-63:06b}" for c in token[1:])
        adj = [set() for _ in range(n)]
        for b in range(n):
            for a in range(b):
                if stream[b*(b-1)//2+a] == "1":
                    adj[a].add(b)
                    adj[b].add(a)
        ports = [i for i, star in enumerate(adj) if len(star) == 2]
        assert len(ports) == 3 and all(len(star) in (2,3) for star in adj)
        for a,b in combinations(ports, 2):
            menu = set()
            def dfs(v, seen):
                if v == b:
                    menu.add(len(seen)-1)
                    return
                for w in adj[v]-seen:
                    dfs(w, seen|{w})
            dfs(a,{a})
            result.append((n,token,menu))
    return result


def recursive_substitutions(A, B, D):
    """Keep all dyadic-free series/parallel poles at orders up to N+1."""
    N = 264
    powers = {1 << k for k in range(2,9)}
    states = [dict() for _ in range(N+2)]
    for n, menu, name in ((132,A,"A"), (132,B,"B"), (32,D,"D")):
        states[n][frozenset(menu), (1,1)] = name
    realizations = []
    one = []
    padded = []
    parallel = Counter()
    three_poles = small_pads()
    for i in range(32, N+2):
        for (X, flags), name in list(states[i].items()):
            for delta in (0,1):
                n = i-1+delta
                if n <= N and not any(x+delta in powers for x in X):
                    realizations.append((n, name, "closure"))
            if sum(flags) == 0 and i <= N:
                realizations.append((i, name, "already saturated"))
            if sum(flags) == 1:
                one.append(i)
            # A fresh return of length two, or a padded triangle fused or
            # joined independently at its two attachment sites.
            if not any(x+2 in powers for x in X):
                padded.append((i+1, "single vertex", name))
            for size,token,menu in three_poles:
                for h in range(3):
                    if not any(x+h+t in powers for x in X for t in menu):
                        padded.append((i+size-2+h, token, name))
            for j in range(32, i+1):
                if i+j-2 > N+1:
                    break
                for (Y, otherflags), other in list(states[j].items()):
                    sums = {x+y for x in X for y in Y}
                    for h in (0,1):
                        n = i+j-1+h
                        if n > N+1:
                            continue
                        menu = frozenset(x+h for x in sums)
                        for f,g in product(set(flags), set(otherflags)):
                            key = menu, tuple(sorted((f,g)))
                            states[n].setdefault(key, f"({name}+{h}+{other})")
                    # At either junction the terminal has distances (a,b)
                    # to the two entering branches. (0,0) fuses sites,
                    # asymmetric pairs use a unit edge, (1,1) a fresh site.
                    for a,b,c,d in product((0,1), repeat=4):
                        h = a+b+c+d
                        n = i+j+h-2
                        if n > N+1 or any(x+h in powers for x in sums):
                            continue
                        menu = frozenset({x+a+c for x in X} | {y+b+d for y in Y})
                        defects = tuple(sorted((int(a+b==2), int(c+d==2))))
                        key = menu, defects
                        if key not in states[n]:
                            states[n][key] = f"({name}|{a}{b}{c}{d}|{other})"
                            parallel[n] += 1
    assert all(n == N and "A" in description and "B" in description
               for n, description, _ in realizations)
    assert len(realizations) == 4
    assert sum(map(len, states)) == 86 and sum(parallel.values()) == 5
    least_one = min(one + [n for n, _, _ in padded])
    assert 2*least_one-1 > N
    print("series/parallel order/menu/flag states", sum(map(len, states)),
          "new parallel states", dict(sorted(parallel.items())))
    print("zero-defect states or closures no larger than 264", realizations)
    print("least one-defect state", min(one), "including vertex/triangle/H7A/H7B/H15 pads", least_one)


if __name__ == "__main__":
    A = check_physical(make_equal_order_left(), 132)
    B = check_physical(make_right()[0], 132)
    D = check_physical(make_small(), 32)
    assert A == {6,12,13,15,16} and B == {16,28,29,30,31,32}
    assert D == {7,8,9,10,13,14,15,16}
    syndrome_classes()
    ring_verification(A, B, D)
    recursive_substitutions(A, B, D)
