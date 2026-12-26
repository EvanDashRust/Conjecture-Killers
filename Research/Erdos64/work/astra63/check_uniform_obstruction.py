"""Finite certificates for uniform_obstruction.md. Standard Python 3.10+."""
from collections import Counter, defaultdict
from itertools import combinations, permutations


# Each pair in a row is an undirected edge. Vertex numbers start at zero.
F = """
0-1 0-5 0-17 1-10 1-14 2-7 2-12 2-14 3-4 3-12 3-20
4-8 4-9 5-13 5-16 6-17 6-18 6-19 7-8 7-20 8-15 9-13
9-14 10-11 10-15 11-13 11-17 12-16 15-18 16-19
"""
F_PORTS = (18, 19, 20)
F_ORDER = (0, 1, 17, 11, 10, 5, 13, 9, 14, 2, 16, 12, 3, 4, 8, 7, 15, 20, 6, 19, 18)
F_C16 = (0, 1, 10, 11, 17, 6, 18, 15, 8, 4, 9, 14, 2, 12, 16, 5)

H = """
0-12 0-16 0-22 1-7 1-11 1-12 2-9 2-15 2-26 3-4 3-5
3-7 4-15 4-16 5-8 5-18 6-7 6-14 6-19 8-12 8-15 9-13
9-22 10-11 10-17 10-23 11-18 13-14 13-21 14-16 17-19
17-21 18-24 19-24 20-21 20-24 20-25 22-23 23-25 25-26
"""
H_PORTS = (26,)
H_ORDER = (5, 3, 4, 15, 8, 16, 12, 0, 7, 1, 14, 6, 18, 11, 19, 24, 10, 17, 21, 13, 20, 9, 22, 23, 25, 2, 26)
H_C16 = (0, 16, 4, 3, 5, 8, 12, 1, 11, 10, 17, 21, 20, 25, 23, 22)


def edges(text):
    return [tuple(map(int, pair.split("-"))) for pair in text.split()]


def graph(n, pairs, bivalent=()):
    g = [set() for _ in range(n)]
    for u, v in pairs:
        assert 0 <= u < n and 0 <= v < n and u != v and u not in g[v]
        g[u].add(v)
        g[v].add(u)
    for i in range(n):
        assert len(g[i]) == (2 if i in bivalent else 3)
    return g


def double(n, pairs, ports):
    return graph(2*n, pairs + [(i+n, j+n) for i, j in pairs]
                 + [(p, p+n) for p in ports])


def connectivity(g, k):
    # Check all deletions of fewer than k vertices.
    vertices = set(range(len(g)))
    for size in range(k):
        for deleted in combinations(sorted(vertices), size):
            unseen = vertices.difference(deleted)
            todo = [unseen.pop()]
            while todo:
                for w in g[todo.pop()] & unseen:
                    unseen.remove(w)
                    todo.append(w)
            assert not unseen, deleted


def physical(name, g, k, c16):
    connectivity(g, k)
    count = Counter()

    def extend(path):
        v = path[-1]
        if len(path) >= 3 and path[0] in g[v] and path[1] < v:
            count[len(path)] += 1
        if len(path) < 8:
            for w in g[v]:
                if w > path[0] and w not in path:
                    extend(path + (w,))

    for start in range(len(g)):
        extend((start,))
    assert count[3] == count[4] == count[8] == 0
    assert len(c16) == len(set(c16)) == 16
    assert all(c16[i-1] in g[v] for i, v in enumerate(c16))
    print(name, "connectivity >=", k, "C3..C8 counts",
          tuple(count[i] for i in range(3, 9)), "C16 verified")


# A directed half-edge label is read from the endpoint whose state is being
# assigned. Labels 1 and 2 are opposite, as are 3 and 4. See the proof.
REV = (0, 2, 1, 4, 3)


def signatures(g, order, length, ports=()):
    """Exact minimum defect cost through one for (outward port word, branch flag)."""
    n = len(g)
    assert length in (2, 4) and sorted(order) == list(range(n))
    stub = {v: n+j for j, v in enumerate(ports)}
    assert all(len(g[v]) == 2 for v in ports) and len(stub) == len(ports)
    forms = [(0, 0, 0), (1, 1, 1), (1, 1, 0)]
    forms += [(2, 2, 0)] if length == 2 else [(2, 3, 0), (4, 4, 0)]
    words = sorted({w for form in forms for w in permutations(form)})

    seen = set()
    frontier = []  # edges directed from their processed end
    costs = {((), False): 0}
    for v in order:
        previous = [frontier.index((u, v)) for u in sorted(g[v] & seen)]
        future = sorted(g[v] - seen)
        if v in stub:
            future.append(stub[v])
        keep = [i for i in range(len(frontier)) if i not in previous]
        r = len(previous)
        degree = r + len(future)
        assert 2 <= degree <= 3
        options = defaultdict(list)
        for w in words:
            # A genuine degree-two site has a permanently unused third slot.
            if degree == 2 and w[2] != 0:
                continue
            key = tuple(REV[t] for t in w[:r])
            options[key].append((w[r:degree], 1 in w, int(w.count(1) == 2)))

        new = {}
        for (word, active), cost in costs.items():
            prescribed = tuple(word[i] for i in previous)
            choices = options.get(prescribed)
            if not choices:
                continue
            saved = tuple(word[i] for i in keep)
            for suffix, branch, extra in choices:
                state = (saved + suffix, active or branch)
                if cost + extra < new.get(state, 2):
                    new[state] = cost + extra
        costs = new
        frontier = [frontier[i] for i in keep] + [(v, w) for w in future]
        seen.add(v)

    assert len(frontier) == len(ports)
    indices = [frontier.index((p, stub[p])) for p in ports]
    return {(tuple(word[i] for i in indices), flag): d
            for (word, flag), d in costs.items()}


def digits(word):
    return "".join(map(str, word))


def verify_signatures(name, g, order, ports):
    for ell in (2, 4):
        table = signatures(g, order, ell, ports)
        zero = (0,)*len(ports)
        assert table.get((zero, False)) == 0 and (zero, True) not in table
        free = {digits(w) for (w, flag), d in table.items() if d == 0}
        if name == "F":
            assert free == ({"000"} if ell == 2 else
                            {"000", "220", "121", "211", "221", "142", "412"})
            assert len(table) == (4 if ell == 2 else 76)
        else:
            assert name == "H" and free == {"0"}
            assert len(table) == (1 if ell == 2 else 5)
        absent = set()
        for (w, flag), d in table.items():
            if d == 0 and w != zero:
                opposite = tuple(REV[t] for t in w)
                assert all((opposite, b) not in table for b in (False, True))
                absent.add(digits(opposite))
        print(name, "length", ell, "states", len(table), "zero-cost words",
              sorted(free), "required opposite words absent", sorted(absent))


def positive_controls():
    # Subdivide K4, or K4 with a single bivalent on edge 01.
    for ell in (2, 4):
        for defect in (0, 1):
            pairs = []
            n = 4
            for u, v in combinations(range(4), 2):
                size = ell * (2 if defect and (u, v) == (0, 1) else 1)
                path = [u] + list(range(n, n+size-1)) + [v]
                n += size-1
                pairs.extend(zip(path, path[1:]))
            g = graph(n, pairs, range(4, n))
            assert signatures(g, range(n), ell)[(), True] == defect
    print("K4 positive controls passed for both lengths, costs 0 and 1")


def independent_check_h(g):
    # A second algorithm with no half-edge transfer or port labels.
    n = len(g)

    def independent(prefix=(), first=0):
        if prefix:
            yield prefix
        for v in range(first, n):
            if g[v].isdisjoint(prefix):
                yield from independent(prefix + (v,), v+1)

    tested = 0
    minimum = n+1
    for a in independent():
        odd = set()
        for v in a:
            odd ^= g[v]
        minimum = min(minimum, len(odd) + int(26 in a))
        tested += 1
    assert (tested, minimum) == (134231, 2)
    print("H length 2 independent nonempty sets", tested, "minimum loss", minimum)

    def match(b, candidates):
        if not b:
            return True
        x = min(b)
        for y in b - {x}:
            for z in candidates & g[x] & g[y]:
                if match(b - {x, y}, candidates - {z}):
                    return True
        return False

    for size in (4, 5):
        starts = 0
        distinct = 0
        for a in combinations(range(n), size):
            if any(not g[v].isdisjoint(a) for v in a):
                continue
            if size == 4 and 26 in a:
                continue
            spokes = [(v, w) for v in a for w in g[v]]
            choices = spokes if size == 5 and 26 not in a else [None]
            for omit in choices:
                starts += 1
                retained = [w for v, w in spokes if (v, w) != omit]
                assert len(retained) == (12 if size == 4 else 14)
                b = set(retained)
                if len(b) == len(retained):
                    distinct += 1
                    assert not match(b, set(range(n)) - set(a) - b)
        assert (starts, distinct) == ((6625, 688) if size == 4 else (242163, 7055))
        print("H length 4 branches", size, "starts", starts,
              "distinct-spoke starts", distinct, "completions 0")


def main():
    positive_controls()
    f = graph(21, edges(F), F_PORTS)
    assert all(f[p].isdisjoint(F_PORTS) for p in F_PORTS)
    physical("F", f, 2, F_C16)
    cap = graph(22, edges(F) + [(v, 21) for v in F_PORTS])
    connectivity(cap, 3)
    print("F plus a common neighbor of all three ports is 3-connected")
    verify_signatures("F", f, F_ORDER, F_PORTS)
    g = double(21, edges(F), F_PORTS)
    physical("G42", g, 3, F_C16)
    for ell in (2, 4):
        full_order = F_ORDER + tuple(v+21 for v in F_ORDER)
        assert signatures(g, full_order, ell) == {((), False): 0}
        print("G42 length", ell, "full transfer nonempty states 0")

    h = graph(27, edges(H), H_PORTS)
    physical("H", h, 2, H_C16)
    verify_signatures("H", h, H_ORDER, H_PORTS)
    independent_check_h(h)
    physical("G54", double(27, edges(H), H_PORTS), 1, H_C16)
    print("All assertions passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are enabled.")
    main()
