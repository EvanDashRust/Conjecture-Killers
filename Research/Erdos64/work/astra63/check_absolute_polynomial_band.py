"""Geometric controls for absolute_polynomial_band.md, independent of its dyadic inputs."""
from collections import defaultdict
from itertools import combinations, product
from random import Random

rng = Random(640515)


def endpoints(edges):
    return {v for e in edges for v in e}


def graph(edges):
    d = defaultdict(set)
    for a, b in edges:
        d[a].add(b)
        d[b].add(a)
    return d


def make_case(n, theta):
    # Subdivide each edge of a theta or a four-clique into seven links.
    macro = [(0, 1)]*3 if theta else list(combinations(range(4), 2))
    nxt = 4
    groups = []
    for a, b in macro:
        path = [a, *range(nxt, nxt+n-1), b]
        nxt += n-1
        for u, v in zip(path, path[1:]):
            raw = rng.choice([
                [(0, 1)],
                [(0, 1), (0, 2), (2, 1)],
                [(0, 2), (2, 1), (1, 3), (3, 0)],
                [(0, 1), (0, 2), (2, 1), (1, 3), (3, 0)],
                [(0, 2), (2, 3), (3, 1), (1, 4), (4, 0), (2, 4)],
                [(0, 2), (2, 1), (0, 3), (3, 1), (0, 4), (4, 1)],
            ])
            extra = len(endpoints(raw)) - 2
            lab = [u, v, *range(nxt, nxt+extra)]
            groups.append({tuple(sorted((lab[i], lab[j]))) for i, j in raw})
            nxt += extra
    for v in range(2 if theta else 4):
        if rng.randrange(2):
            ports = [v, nxt, nxt+1]
            nxt += 2
            i = 0
            for j, g in enumerate(groups):
                if v in endpoints(g):
                    groups[j] = {tuple(sorted(ports[i] if x == v else x for x in e)) for e in g}
                    i += 1
            assert i == 3
            groups.append(set(combinations(ports, 2)))
    return groups


def blocks(es):
    # Union all edges on any connected circular subset. Only tiny classes are tested.
    parts = [{e} for e in es]
    for n in range(3, len(es)+1):
        for sub in combinations(es, n):
            if all(len(z) == 2 for z in graph(sub).values()):
                # Six or fewer edges on at most five vertices precludes two cycles.
                same = set(sub)
                for a in parts:
                    if a & same:
                        same |= a
                parts = [a for a in parts if a.isdisjoint(same)] + [same]
    return parts


def core(groups, cut):
    family = []
    for i, g in enumerate(groups):
        for block in blocks([e for e in g if cut.isdisjoint(e)]):
            family.append((i, block))
    inc = graph((v, -1-j) for j, (_, g) in enumerate(family) for v in endpoints(g))
    queue = [v for v in inc if len(inc[v]) < 2]
    while queue:
        v = queue.pop()
        if v in inc:
            for u in inc.pop(v):
                inc[u].remove(v)
                if len(inc[u]) < 2:
                    queue.append(u)
    members = [(i, g) for j, (i, g) in enumerate(family) if -1-j in inc]
    y = {e for _, g in members for e in g}
    assert all(len(es) >= 2 for es in graph(y).values())
    return members, y


def dfs_depth(g):
    d = {}
    adj = graph(g)

    def visit(v, h):
        if v not in d:
            d[v] = h
            for u in adj[v]:
                visit(u, h+1)

    visit(min(adj), 0)
    assert len(d) == len(adj)
    return d


def groups_at(groups, cut, depths):
    byedge = {}
    roots = {}
    for i, g in enumerate(groups):
        rem = {e for e in g if cut.isdisjoint(e)}
        adj = graph(rem)
        while rem:
            q = [next(iter(rem))[0]]
            seen = set()
            while q:
                x = q.pop()
                if x not in seen:
                    seen.add(x)
                    q.extend(adj[x] - seen)
            d, z = min((depths[i][x], x) for x in seen)
            assert sum(depths[i][x] == d for x in seen) == 1
            key = i, z
            roots[key] = d
            these = {e for e in rem if e[0] in seen}
            for e in these:
                byedge[e] = key
            rem -= these
    return byedge, roots


def topology():
    transitions = 0
    charged = 0
    hits = 0
    for i in range(400):
        groups = make_case(7, i % 2)
        depths = list(map(dfs_depth, groups))
        vertices = sorted(set().union(*(endpoints(g) for g in groups)))
        cut = set()
        parts, edges = core(groups, cut)
        for _ in range(8):
            lab, root = groups_at(groups, cut, depths)
            adj = graph(edges)
            assert all(e in edges or cut.intersection(e) or not set(e) <= adj.keys()
                       for g in groups for e in g)
            active = set()
            for _, g in parts:
                if len(g) > 1 and rng.randrange(6) == 0:
                    active.add(lab[next(iter(g))])
            # Probe the rule for repeated group contacts of core degree two.
            for k in set(lab.values()):
                verts = endpoints([e for e, t in lab.items() if k == t])
                if len(verts & adj.keys()) < 2:
                    continue
                for x in verts & adj.keys():
                    if len(adj[x]) == 2:
                        assert any(lab[tuple(sorted((x, y)))] == k for y in adj[x])
                        hits += 1
            cut.update(z for _, z in active)
            cut.update(rng.sample(vertices, rng.randint(0, 3)))
            nxt, after = core(groups, cut)
            assert after <= edges
            assert all(any(g <= old for _, old in parts) for _, g in nxt)
            lab2, root2 = groups_at(groups, cut, depths)
            for e in after:
                if lab[e] in active:
                    assert root2[lab2[e]] > root[lab[e]]
                    charged += 1
            transitions += 1
            parts, edges = nxt, after
    print("core transitions", transitions, "retained paid edges", charged,
          "repeated contacts", hits)


def arithmetic():
    cases = 0
    for p, a in product(range(1, 150), range(1, 80)):
        per_site = 2*p+3
        s = 4*a*per_site
        for v in (2, 371, 10**6, 2**46):
            # If the final cohort exceeds one half, charges exceed the full budget.
            assert s*(v//2+1) > 2*a*per_site*v
            cases += 1
    print("halving inequalities", cases)


if __name__ == "__main__":
    topology()
    arithmetic()
