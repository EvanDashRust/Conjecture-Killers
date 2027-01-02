"""Exact small tests for fork_rank. We do not model minimum graphs."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from random import Random

import networkx as nx

rng = Random(639013)
counts = Counter()


def exponent(p, slots):
    B = 1
    k = Counter(slots)
    order = 0
    for t in sorted(k, reverse=True):
        order += k[t]
        while order * t**B > (2*p)**B:
            B += 1
    return B


def check_local(p, slots, desc, bad):
    # eta = 1/3
    B = exponent(p, slots)
    b = 2*B+2
    q = 2*b+2
    assert sum(t**b for t in slots) <= (2*p)**b
    assert sum(t**b for _, t in desc) <= (2*p)**b
    assert all(sum(t for j, t in desc if i == j) <= price
               for i, price in enumerate(slots))
    assert max((t for _, t in desc), default=0) < p
    h = max(range(len(desc)), key=lambda i: desc[i][1])
    f, m = desc[h]
    sides = [g for g in bad.get(f, ()) if g != f]
    assert len(sides) <= 1
    J = {i for i, (g, t) in enumerate(desc) if g in sides and t**3 >= p**2}
    split = (2*m > p and bool(J))
    all_terms = set(range(len(desc)))
    for omit in ([J, {h}] if split else [set()]):
        assert sum(desc[i][1]**q for i in all_terms - omit) <= p**q + p**(q-2)
    if split:
        counts["two active classes"] += 1
        if len(J) >= 2:
            counts["several second-class children"] += 1
    if len(desc) > len(slots):
        counts["serial tests"] += 1
    if sum(t**q for _, t in desc) > p**q + p**(q-2):
        # Dropping neither class can really fail on the numerical input.
        assert split
        counts["necessary branch choices"] += 1
    counts["weight systems"] += 1


def skeleton_tests():
    for G in nx.graph_atlas_g():
        if len(G) < 4 or min(dict(G.degree).values()) < 3:
            continue
        if nx.node_connectivity(G) < 3:
            continue
        seen = False
        for a, b in list(G.edges):
            if G.degree(a) != 3 or G.degree(b) != 3:
                continue
            H = G.copy()
            H.remove_edge(a, b)
            edges = list(H.edges)
            index = {frozenset(x): j for j, x in enumerate(edges)}
            routes = [{index[frozenset(x)] for x in zip(P, P[1:])}
                      for P in nx.all_simple_paths(H, a, b)]
            assert set.union(*routes) == set(range(len(edges)))
            bad = defaultdict(set)
            for f, g in combinations(range(len(edges)), 2):
                if not any(f in R and g in R for R in routes):
                    bad[f].add(g)
                    bad[g].add(f)
                    J = H.copy()
                    J.remove_edges_from([edges[f], edges[g]])
                    assert not nx.is_connected(J)
            assert all(len(v) == 1 for v in bad.values())
            seen = True
            counts["marker tests"] += 1
            for row in range(3):
                slots = [rng.randrange(1, 15) for _ in edges]
                if bad and row:
                    f = rng.choice(sorted(bad))
                    g = next(iter(bad[f]))
                    slots[f] = 10**5
                    slots[g] = 10**5 - row
                desc = []
                for j, t in enumerate(slots):
                    if row == 2 and t >= 6 and (not bad or j != f):
                        desc.extend([(j, t//2-1), (j, t//2-1)])
                    elif t > 2:
                        desc.append((j, t-1))
                p = max(sum(slots[i] for i in R) for R in routes)
                if desc:
                    check_local(p, slots, desc, bad)
        counts["skeletons with eligible markers"] += int(seen)
    for _ in range(400):
        p = rng.randrange(20, 2000)
        x = rng.randrange(3, p)
        check_local(p, [p, x], [(0, p-2), (1, x-2)], {0: {1}, 1: {0}})


def record_tests():
    for _ in range(650):
        n = rng.randrange(2, 350)
        child = [[] for _ in range(n)]
        for x in range(1, n):
            child[rng.randrange(x)].append(x)
        side, lower, rank = {}, {}, [0]*n
        for x in reversed(range(n)):
            kids = child[x]
            rank[x] = max((rank[y] for y in kids), default=0)
            if len(kids) >= 2 and rng.randrange(5):
                rng.shuffle(kids)
                A = set(kids[:1])
                B = set(kids[1:rng.randrange(2, len(kids)+1)])
                a, b = max(rank[y] for y in A), max(rank[y] for y in B)
                rank[x] = max(rank[x], 1+min(a, b))
                lower[x] = A if a <= b else B
                side[x] = A | B
                assert max(rank[y] for y in lower[x]) < rank[x]
        def walk(x, j, bits, choices):
            assert len(bits) <= rank[0]
            for z, i, y in choices:
                if y in side[z]:
                    assert (i in bits) == (y in lower[z])
                else:
                    counts["unrestricted side steps"] += 1
            yield j, bits
            for y in child[x]:
                take = y in side.get(x, ())
                rec = bits | {j} if y in lower.get(x, ()) else bits
                ext = [(x, j, y)] if x in side else []
                yield from walk(y, j+int(take), rec, choices+ext)
        records = list(walk(0, 0, frozenset(), []))
        m = max(j for j, _ in records)
        budget = sum(comb(m, j) for j in range(min(m, rank[0])+1))
        assert len({D for _, D in records}) <= budget
        counts["ranked nodes"] += n
    # One long chain of binary splits with only a leaf on each side.
    r = 0
    for i in range(1, 1001):
        r = max(r, 1+min(r, 0))
        assert r == 1
    counts["unbalanced chain length"] = i


if __name__ == "__main__":
    skeleton_tests()
    record_tests()
    for key, value in sorted(counts.items()):
        print(key, value)
    assert counts["several second-class children"] > 0
    assert counts["necessary branch choices"] > 0
    print("OK")
