"""Independent row-equation certificate for the hard root, using ordinary GF(2) RREF."""
from collections import Counter
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
src = json.loads((HERE.parent / "physical_dichotomy/completion_results.json").read_text())[-1]["result"]
ports = (20, 23)
edges = sorted(set(tuple(sorted(e)) for e in src["M"] + src["T"]) - {ports})
n = 40
adj = [sum(1 << w for a, b in edges for v, w in ((a, b), (b, a)) if v == u) for u in range(n)]
assert all(mask.bit_count() == 3 - (v in ports) for v, mask in enumerate(adj))


def row_reduce(eq):
    """Full row operations, retaining the unit-row multipliers for arbitrary right sides."""
    rows = [[r, 1 << i] for i, r in enumerate(eq)]
    cols = []
    for j in range(n):
        found = next((i for i in range(len(cols), n) if rows[i][0] >> j & 1), None)
        if found is None:
            continue
        k = len(cols)
        rows[found], rows[k] = rows[k], rows[found]
        for i, r in enumerate(rows):
            if i != k and r[0] >> j & 1:
                r[0] ^= rows[k][0]
                r[1] ^= rows[k][1]
        cols.append(j)
    return rows, cols


root_mask = sum(1 << i for i in ports)
eq = [m ^ ((1 << i) if i in ports else 0) for i, m in enumerate(adj)]

# Five short row sums also give a certificate without Gaussian elimination.
sets_by_coordinate = {
    26: (12, 14, 23, 24, 25, 26, 27),
    27: (0, 3, 11, 12, 14, 20, 21, 22, 24, 26, 27),
    36: (5, 8, 10, 16, 18, 20, 30, 31, 32, 33, 35, 36, 37, 38, 39),
    37: (10, 18, 20, 36, 37, 38, 39),
    None: (0, 3, 4, 7, 11, 16, 20, 21, 22, 23, 25, 29, 30, 31, 32, 33),
}
for coordinate, selected in sets_by_coordinate.items():
    value = 0
    for i in selected:
        value ^= eq[i]
    assert value == (0 if coordinate is None else 1 << coordinate)
    assert (len(set(selected) & set(ports)) % 2) == (coordinate is not None)
family = lambda i, j: set(sets_by_coordinate[i]) | set(sets_by_coordinate[j])
assert family(26, 27) & family(36, 37) == {20}
assert 20 in sets_by_coordinate[None]
assert (26, 27) in edges and (36, 37) in edges
print("five row-XOR identities verified")
rows, cols = row_reduce(eq)
free = sorted(set(range(n)) - set(cols))
print("rank", len(cols), "free columns", free)
sets = []
totals = Counter()
for omitted in [None, *range(n)]:
    rhs = root_mask ^ (0 if omitted is None else (1 << omitted))
    ys = [(s & rhs).bit_count() % 2 for _, s in rows]
    if any(ys[len(cols):]):
        continue
    for choice in range(1 << len(free)):
        mask = sum(1 << j for i, j in enumerate(free) if choice >> i & 1)
        for (row, _), target, j in zip(rows, ys, cols):
            if ((row & mask).bit_count() % 2) ^ target:
                mask |= 1 << j
        assert all(((r & mask).bit_count() % 2) == ((rhs >> i) & 1) for i, r in enumerate(eq))
        t = sum(1 - (mask >> v & 1) for v in ports)
        totals[t, omitted is not None] += 1
        conflicts = frozenset(e for e in edges if all(mask >> x & 1 for x in e))
        sets.append((omitted, mask, conflicts))
print("algebraic candidates by (number of tails, one spare)", dict(sorted(totals.items())))
assert all(bad for _, _, bad in sets)
print("remaining with independent branches", 0)

# Return a small fixed family of ordinary physical adjacencies that already excludes all masks.
def edge_certificate():
    pending = [bad for _, _, bad in sets]
    kept = []
    while pending:
        e, count = Counter(x for bad in pending for x in bad).most_common(1)[0]
        kept.append(e)
        pending = [bad for bad in pending if e not in bad]
    return kept

cert = edge_certificate()
print("adjacency certificate", sorted(cert))
assert all(any(e in bad for e in cert) for _, _, bad in sets)

# Determine the odd spectrum independently from all simple physical paths.
odd = set()
one_mate = set()
mate_masks = [sum(1 << w for a,b in src["M"] for v,w in ((a,b),(b,a)) if v == u)
              for u in range(n)]
prefixes = 0
def terminal_paths(v, visited, length, mates):
    global prefixes
    prefixes += 1
    if v == ports[1]:
        if length % 2:
            odd.add(length)
        if mates == 1:
            one_mate.add(length)
        return
    available = adj[v] & ~visited
    while available:
        b = available & -available
        available -= b
        terminal_paths(b.bit_length() - 1, visited | b, length + 1, mates + bool(mate_masks[v] & b))

terminal_paths(ports[0], 1 << ports[0], 0, 0)
assert odd == one_mate == set(range(7, 40, 2))
print("physical odd terminal paths", sorted(odd), "prefixes", prefixes)
print("each attainable odd length has a one-mate realization")

donor_edges = ((1,3), (2,4), (3,4), (0,5), (1,5), (3,5), (0,6), (2,6), (4,6))
neighbors = lambda v: {b for a,b in donor_edges if a == v} | {a for a,b in donor_edges if b == v}
assert [len(neighbors(v)) for v in range(7)] == [2,2,2,3,3,3,3]
menu, cycles = set(), set()
def donor_paths(route):
    v = route[-1]
    if route[0] == 1 and v == 2:
        menu.add(len(route) - 1)
    if len(route) >= 3 and route[0] in neighbors(v):
        cycles.add(len(route))
    for w in neighbors(v) - set(route):
        donor_paths(route + [w])

for v in range(7):
    donor_paths([v])
assert menu == {3,4,5,6} and not cycles & {4}
print("Seven A donor vertices 1,2", sorted(menu), "internal cycle lengths", sorted(cycles))
