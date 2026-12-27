"""Finite independent controls for atom_density.md and atom_clock.md.

Python 3.10+, standard library. No search for a degree-three counterexample.
"""
from itertools import combinations, product


def bits(s):
    while s:
        v = s & -s
        yield v
        s ^= v


def cubic(n):
    # Label all neighbors of 0 as 1,2,3. Complete in vertex order.
    adj = [0] * n
    adj[0] = 14
    for x in (1, 2, 3):
        adj[x] = 1

    def fill(i):
        if i == n:
            yield tuple(adj)
            return
        future = [x for x in range(i + 1, n) if adj[x].bit_count() < 3]
        for nbrs in combinations(future, 3 - adj[i].bit_count()):
            for x in nbrs:
                adj[x] |= 1 << i
                adj[i] |= 1 << x
            yield from fill(i + 1)
            for x in nbrs:
                adj[x] ^= 1 << i
                adj[i] ^= 1 << x
    yield from fill(1)


def connected(A, deleted=0):
    sites = ((1 << len(A)) - 1) ^ deleted
    start = sites & -sites
    seen = todo = start
    while todo:
        b = todo & -todo
        todo ^= b
        rest = A[b.bit_length() - 1] & sites & ~seen
        seen |= rest
        todo |= rest
    return sites == seen


def all_cycles(A, edges):
    # Smallest vertex first. Identify opposite orientations by edge masks.
    support = {}
    for i, (x, y) in enumerate(edges):
        support[x, y] = support[y, x] = (1 << i)
    out = set()

    def visit(a, v, path, used):
        if path.bit_count() >= 3 and A[v] & (1 << a):
            out.add(used | support[v, a])
        for b in bits(A[v] & ~path & ~((1 << (a+1)) - 1)):
            u = b.bit_length() - 1
            visit(a, u, path | b, used | support[v, u])
    for a in range(len(A)):
        visit(a, a, 1 << a, 0)
    return out


def atom_control(n):
    labelled = conn = pairs = omitted = steps = 0
    rests = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
    for A in cubic(n):
        labelled += 1
        if not all(connected(A, x) for x in rests):
            continue
        conn += 1
        edges = [(i, j) for i, j in combinations(range(n), 2) if A[i] >> j & 1]
        cycles = all_cycles(A, edges)
        for e, f in combinations(range(len(edges)), 2):
            pair = (1 << e) | (1 << f)
            both = [c for c in cycles if c & pair == pair]
            lengths = {c.bit_count() for c in both}
            assert any(l % 2 == 0 for l in lengths)
            pairs += 1
            free = not any(c.bit_count() in (4, 8) and not c & pair for c in cycles)
            if free:
                assert any(1 <= y - x <= 2 for x, y in product(lengths, repeat=2))
                steps += 1
            others = ((1 << len(edges)) - 1) ^ pair
            for c in both:
                others &= ~c
            assert others.bit_count() <= 1
            if others:
                test = list(A)
                for b in bits(others | pair):
                    x, y = edges[b.bit_length() - 1]
                    test[x] ^= 1 << y
                    test[y] ^= 1 << x
                assert not connected(test)
                omitted += 1
    print("normalized labelled atoms", n, "cubic", labelled,
          "3-connected", conn, "even pair tests", pairs,
          "third cut tests", omitted, "physical step tests", steps)

def reflect():
    # Vary all binary colorings of each triple in a short interval and test the
    # center/difference certificates used to exclude three reflections.
    triples = 0
    for r, s, t in combinations(range(4, 9), 3):
        xx = (r+s-t, r+t-s, s+t-r)
        assert min(xx) >= 0 and max(xx) <= 12
        for colors in product((0, 1), repeat=3):
            mapping = dict(zip(xx, colors))
            equal = 0
            for mid, diff in [(r, t-s), (s, t-r), (t, s-r)]:
                equal += mapping[mid-diff] == mapping[mid+diff]
            assert equal >= 1
            triples += 1

    def mask(S):
        return sum(1 << i for i in S)
    C = 8
    masks = []
    for x in range(1, 1 << C):
        r = x.bit_length()
        vals = {b.bit_length() for b in bits(x)}
        err = max(t - 2 * sum(v > r-t for v in vals) for t in range(r+1))
        masks.append((r, vals, err))
    pairs = holes = 0
    for (a, A, e), (b, B, f) in product(masks, repeat=2):
        for d in range(1, 5):
            for D in (4, 8, 16):
                t = a+b+d-D+1
                if not 1 <= t <= min(a, b):
                    continue
                # B_0 = A and C_d = D - d - B.
                x = mask(A)
                y = mask(D-d-u for u in B)
                if x & y:
                    continue
                cover = mask(range(a-t+1, a+1))
                loss = (cover & ~(x | y)).bit_count()
                assert 2*loss <= e+f
                pairs += 1
                holes += loss
    print("three-center color controls", triples,
          "reflection overlaps", pairs, "integer holes", holes)


def clocks():
    tested = 0
    for ti, tj, pi, pj in product(range(7), range(7), range(1, 9), range(1, 9)):
        for di, dj in product(range(ti+1), range(tj+1)):
            ci, cj = (ti + pj) % 3, (tj + pi) % 4
            for between in (0, 1, 4, 7):
                fi, fj = 5, 5+ti+2+between
                direct = ti-di+ci+pi + 2+between + dj+cj+pj
                shifted = pi+ci+pj+cj + (fj+dj)-(fi+di)
                assert direct == shifted and fj+dj > fi+di
                tested += 1
    print("cap identities with two fixed contacts", tested)


if __name__ == "__main__":
    for order in (4, 6, 8):
        atom_control(order)
    reflect()
    clocks()
