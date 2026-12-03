"""Enumerate every physical cycle in each of the nine induced Fano-group sectors."""
import argparse
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path


GROUP = {1: "A", 2: "A", 5: "B", 6: "B", 4: "C", 7: "C", 3: "R"}


def canonical(cycle):
    i = cycle.index(min(cycle))
    around = tuple(cycle[i:] + cycle[:i])
    return min(around, (around[0], *reversed(around[1:])))


def literal_cycles(adj):
    """Each physical simple cycle starts at its least site and uses its lower neighbor first."""
    found = set()
    def visit(start, tail, route, seen):
        for nxt in adj[tail]:
            if nxt == start:
                if len(route) > 2 and route[1] < tail:
                    cyc = tuple(route)
                    assert cyc not in found
                    found.add(cyc)
            elif nxt > start and nxt not in seen:
                route.append(nxt)
                seen.add(nxt)
                visit(start, nxt, route, seen)
                seen.remove(nxt)
                route.pop()
    for root in adj:
        visit(root, root, [root], {root})
    return found


def cycle_space(adj):
    """Independent complete enumeration by connected binary even edge sets."""
    todo = set(adj)
    found = set()
    dimensions = []
    while todo:
        root = min(todo)
        todo.remove(root)
        trace = {root: 0}
        stack = [root]
        tree = set()
        edges = []
        seen = set()
        while stack:
            v = stack.pop()
            for w in adj[v]:
                e = tuple(sorted((v, w)))
                if e in seen:
                    continue
                seen.add(e)
                k = len(edges)
                edges.append(e)
                if w in todo:
                    todo.remove(w)
                    stack.append(w)
                    trace[w] = trace[v] ^ (1 << k)
                    tree.add(k)
        basis = [trace[u] ^ trace[v] ^ (1 << k)
                 for k, (u, v) in enumerate(edges) if k not in tree]
        assert len(basis) == len(edges) - len(trace) + 1
        assert len(basis) <= 6
        dimensions.append(len(basis))
        vectors = [0]
        for b in basis:
            vectors.extend([m ^ b for m in vectors])
        for mask in vectors[1:]:
            links = {}
            while mask:
                low = mask & -mask
                mask -= low
                u, v = edges[low.bit_length() - 1]
                links.setdefault(u, []).append(v)
                links.setdefault(v, []).append(u)
            assert all(len(ns) == 2 for ns in links.values())
            a = min(links)
            route = [a]
            prev, v = a, min(links[a])
            while v != a:
                route.append(v)
                u, w = links[v]
                prev, v = v, u if w == prev else w
            if len(route) == len(links):
                found.add(tuple(route))
    return found, sorted(dimensions, reverse=True)


def load_physical(data):
    cols = data["cols"]
    m = len(cols)
    rows = [[x for x, col in enumerate(cols) if y in col] for y in range(m)]
    labels = [*data["xlabels"], *data["ylabels"]]
    for ns, opposite, own in ((cols, data["ylabels"], data["xlabels"]),
                              (rows, data["xlabels"], data["ylabels"])):
        assert len(own) == m and own[:3] == [3,3,4] and own.count(3) == 2
        for i, slots in enumerate(ns):
            assert len(slots) == len(set(slots)) == 3 - (i < 3)
            xor = 0
            for w in slots:
                xor ^= opposite[w]
            assert xor == (1 << i if i < 3 else 0)
        # For a nonsingular square matrix these products uniquely characterize labels.
        pivots = {}
        for slots in ns:
            v = sum(1 << w for w in slots)
            while v and (j := v.bit_length() - 1) in pivots:
                v ^= pivots[j]
            assert v
            pivots[v.bit_length() - 1] = v
        specials = Counter((GROUP[own[v]], tuple(sorted(opposite[i] for i in s)))
                           for v,s in enumerate(ns[3:],3) if 3 in [opposite[i] for i in s])
        assert specials == {("C",(1,2,3)):1, ("C",(3,5,6)):1, ("B",(3,5,6)):2}
        assert [sorted(opposite[w] for w in slots) for slots in ns[:2]] == [[4,5],[4,6]]
        assert sorted(GROUP[opposite[w]] for w in ns[2]) == ["A","B"]
    all_edges = [(x, m+y) for x, col in enumerate(cols) for y in col] + [(0,1),(m,m+1)]
    return m, labels, all_edges


def expected_branches(x, y):
    """Number of degree-three vertices in the X part when X omits x, Y omits y."""
    return (x != "C" and y != "A") + (y != "B")*((x != "C") + 2*(x != "B")) + 2*(y == "A")


def audit(path):
    raw = json.loads(path.read_text())
    m, labels, base = load_physical(raw)
    out = {}
    for gx, gy in product("ABC", repeat=2):
        adj = {i: set() for i, label in enumerate(labels) if GROUP[label] != (gx if i < m else gy)}
        for i, j in base:
            if i in adj and j in adj:
                adj[i].add(j)
                adj[j].add(i)
        for xpart,g,h in ((True,gx,gy), (False,gy,gx)):
            assert sum(len(ns) == 3 for v,ns in adj.items() if (v<m) == xpart) == expected_branches(g,h)
        cycles = literal_cycles(adj)
        independent, dimensions = cycle_space(adj)
        assert independent == cycles
        counts = Counter()
        good = []
        for c in sorted(cycles, key=lambda c: (len(c), c)):
            assert len(c) >= 3 and len(set(c)) == len(c) and canonical(list(c)) == c
            assert all(v in adj[u] for u, v in zip(c, c[1:] + c[:1]))
            mates = sum((u<m) == (v<m) for u,v in zip(c,c[1:] + c[:1]))
            counts[len(c), mates] += 1
            if len(c) & (len(c)-1) == 0:
                good.append({"length": len(c), "mates": mates, "cycle": c})
        key = gx+gy
        out[key] = {"deleted_X_group":gx, "deleted_Y_group":gy, "sites":len(adj),
                    "branches":sum(len(n)==3 for n in adj.values()),
                    "component_cycle_ranks":dimensions,
                    "all_cycle_counts":[[k,r,n] for (k,r),n in sorted(counts.items())],
                    "dyadic_cycles":good}
        print(key, "sites", len(adj), "cycles", len(cycles), "dyadic",
              dict(sorted(Counter(c["length"] for c in good).items())))
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donors", nargs="+", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    results = {}
    for donor in args.donors:
        print(donor.name)
        results[donor.name] = audit(donor)
    if args.out:
        args.out.write_text(json.dumps(results, separators=(",",":"))+"\n")
