"""Independent bare-distance and spacer checks for unbounded_group_strands.
Only tests the ruled-out finite patterns, not the existence of poles or the
structural reductions. Run with python -B, no third-party modules.
"""
from itertools import product, combinations

TYPES = "D01"  # direct or W with indicated lead

def distances(edges, a, b):
    def paths(x, seen):
        if x == b:
            yield len(seen) - 1
            return
        for u, v in edges:
            if v == x:
                u, v = v, u
            if x == u and v not in seen:
                yield from paths(v, seen | {v})
    return set(paths(a, {a}))

def obstruction(edges, lookup):
    # Keep single-pole offsets that must miss because of direct marks.
    missing = {u: set() for u, t in lookup.items() if t != "D"}
    pair = {}
    for u, v in combinations(lookup, 2):
        a, b = lookup[u], lookup[v]
        ds = distances(edges, u, v)
        if a == b == "D":
            if any((x+2) & (x+1) == 0 for x in ds):
                return "two direct"
        elif "D" in (a, b):
            w = v if a == "D" else u
            missing[w].update(x + 1 + int(lookup[w]) for x in ds)
        else:
            pair[u, v] = {x + int(a) + int(b) for x in ds}
    for m in missing.values():
        if 2 in m or {3, 4} <= m:
            return "one pole"
    for (u, v), m in pair.items():
        if m & {1, 2, 3}:
            return "two poles"
        if 4 in m and 3 in missing[u] & missing[v]:
            return "offset four"
        # A theta with a direct third branch needs at most one extra
        # bivalent. Each branch length is the pole price + connector total.
        for i, j in product(range(1, 4), repeat=2):
            if (i, j) != (3, 3) and i + 1 in missing[u] and j + 1 in missing[v] and i + j in m:
                return "theta"
    return None

def check(name, edges, sites):
    counts = {}
    for tags in product(TYPES, repeat=len(sites)):
        types = dict(zip(sites, tags))
        result = obstruction(edges, types)
        assert result, (edges, types)
        counts[result] = counts.get(result, 0) + 1
    print(name, sum(counts.values()), sorted(counts.items()))

check("three bivalents", ["ab", "bc"], "abc")
check("meeting threes", ["ua", "ab", "bv", "uc", "cd", "dw"], "abcd")
check("exceptional band", ["ui", "ij", "jv", "ub", "bt", "tc", "cv", "us", "sv"], "bijc")

# Enumerate possible two-site band chains after local incidence rules.
# End pairs differ by a rung mod g, seam lengths equal, lengths in 1..3.
def all_paths(adj, a, b, seen):
    if a == b:
        yield 0
        return
    for u, w in adj[a]:
        if u not in seen:
            for y in all_paths(adj, u, b, seen | {u}):
                yield w + y

def possible(w, g, k):
    for ends in product(range(1, 4), repeat=4):
        if any((ends[i] - ends[i+1] - w) % g for i in (0, 2)):
            continue
        for seams in product(range(1, 4), repeat=k-1):
            E = [(2*i, 2*i+1, w) for i in range(k)]
            E += [(2*i+j, 2*i+2+j, seams[i]) for i in range(k-1) for j in range(2)]
            E += [(-1, j, ends[j]) for j in range(2)]
            E += [(-2, 2*k-2+j, ends[j+2]) for j in range(2)]
            adj = {v: [] for v in range(-2, 2*k)}
            for a, b, val in E:
                if any((val+y) in (4, 8, 16, 32, 64) for y in all_paths(adj, a, b, {a})):
                    break
                adj[a].append((b, val))
                adj[b].append((a, val))
            else:
                if any(sum(t > 1 for _, t in row) >= 3 or sum(t == 3 for _, t in row) >= 2
                       for row in adj.values()):
                    continue
                yield (w, g, k, ends, seams)

cases = [c for w, g in [(2, 4), (3, 3), (3, 6)] for k in (1, 2, 3) for c in possible(w, g, k)]
print("before exceptional-band test", cases)
assert cases == [(3, 3, 1, (1, 1, 2, 2), ()), (3, 3, 1, (2, 2, 1, 1), ())]
