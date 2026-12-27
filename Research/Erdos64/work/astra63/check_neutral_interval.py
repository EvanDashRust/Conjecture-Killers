"""Finite neutral intervals, including nested, repeated and touching spans."""
from collections import Counter
from itertools import combinations


def crossing(arc, chord):
    a, b = arc
    c, d = chord
    return a < c < b < d or c < a < d < b


totals = Counter()


def test(n, spans):
    totals["layouts"] += 1
    sites = list(range(n))
    occupied = {x for a in spans for x in a}
    adjacency = {x: set() for x in sites}
    ears = []
    for p, q in spans:
        z = len(adjacency)
        ear = [p] + list(range(z, z+q-p-1)) + [q]
        for x in ear[1:-1]:
            adjacency[x] = set()
        ears.append(ear)
    for p in ears + [sites]:
        for a, b in zip(p, p[1:]):
            adjacency[a].add(b)
            adjacency[b].add(a)
    # Two stubs supply the missing line incidence at the window ends.
    adjacency[0].add(-1)
    adjacency[n-1].add(-2)
    cache = {}

    def region(left, right, mandatory):
        a, b = sorted((left, right))
        key = (a, b, mandatory)
        if key in cache:
            return cache[key]
        inside = set(range(a, b+1))
        for j, (p, q) in enumerate(spans):
            if j == mandatory or a < p < b or a < q < b:
                # A contact at the first fork of a stem may also run
                # past the chosen end. That extra branch need not be used.
                if min(p,q) < a or max(p,q) > b:
                    continue
                inside.update(ears[j])
        for x in inside - {a, b}:
            if len(adjacency[x] & inside) == 2:
                assert adjacency[x] <= inside
        current = [a]
        used = set()
        count = 0

        def dfs():
            nonlocal count
            if current[-1] == b:
                assert len(current) == b-a+1
                used.update(tuple(sorted(pair)) for pair in zip(current, current[1:]))
                count += 1
                return
            for y in adjacency[current[-1]] & inside:
                if y not in current:
                    current.append(y)
                    dfs()
                    current.pop()

        dfs()
        assert count >= 2
        assert used == {(x,y) for x in inside for y in adjacency[x] & inside if x<y}
        totals["exact through paths"] += count
        totals["nonpath regions"] += 1
        cache[key] = inside
        return inside

    for j, (p, q) in enumerate(spans):
        inside = region(p, q, j)
        assert set(ears[j]) | set(range(p, q+1)) <= inside

    for w in range(2, n-2):
        if any(p <= w <= q for p, q in spans):
            continue
        together = []
        for direction in (-1, 1):
            u = next((w+t*direction for t in (1,2) if w+t*direction in occupied), None)
            candidates = []
            if u is None:
                positions = {w+direction, w+2*direction}
                assert all(len(adjacency[v])==2 for v in positions)
                candidates.append(positions)
                totals["three-site tests"] += 1
            else:
                for j, (p, q) in enumerate(spans):
                    if u not in (p, q):
                        continue
                    v = p + q - u
                    assert (v-u)*direction > 0
                    inner = region(w, v, j)
                    assert len(adjacency[u] & inner) >= 3
                    candidates.append(inner - {w})
                    totals["one-sided regions"] += 1
            together.append(candidates)
        assert all(not left & right for left in together[0] for right in together[1])


def laminar(n):
    pairs = [(p, q) for p, q in combinations(range(n),2) if q-p >= 3]

    def visit(chosen, remaining):
        test(n, chosen)
        if chosen:
            test(n, chosen + [chosen[-1]])
        for j, pair in enumerate(remaining):
            visit(chosen+[pair], [a for a in remaining[j+1:] if not crossing(pair,a)])

    visit([], pairs)


assert __debug__
for size in range(5, 10):
    laminar(size)
for name in sorted(totals):
    print(name, totals[name])
print("All interval tests passed")
