"""Independent geometry stress test of the two-join part of first_departure.md.
The fixtures deliberately allow internal dyadics; outside-crossing cycles only.
"""
from collections import Counter
from itertools import combinations, product


def add(G, i, j):
    assert i != j and j not in G[i] and i not in G[j]
    G[i].add(j)
    G[j].add(i)


def routes(G, s, t):
    if s == t:
        yield (s,)
        return
    stack = [(s,)]
    while stack:
        path = stack.pop()
        for x in G[path[-1]]:
            if x in path:
                continue
            if x == t:
                yield path+(x,)
            else:
                stack.append(path+(x,))


def minimum(G):
    # A bivalent pair, full internal vertices and no cutvertex.
    if (len(G[0]) != 2 or len(G[1]) != 2 or any(len(row)<3 for row in G[2:])):
        return False
    for v in range(len(G)):
        seen = {(v+1) % len(G)}
        q = list(seen)
        for u in q:
            for y in G[u]:
                if y != v and y not in seen:
                    seen.add(y)
                    q.append(y)
        if len(seen) != len(G)-1:
            return False
    return True


def bill(G):
    return len(G), sum(map(len,G))//2


def fixtures():
    reps = {}
    count = 0
    for n in (4, 5, 6):
        pool = [e for e in combinations(range(n), 2) if e!=(0,1)]
        for mask in range(1<<len(pool)):
            G = [set() for _ in range(n)]
            for j, e in enumerate(pool):
                if mask >> j & 1:
                    add(G, *e)
            if minimum(G):
                count += 1
                costs = frozenset(len(p)-1 for p in routes(G, 0, 1))
                reps[(bill(G), costs)] = G
    print("Physical fixtures", count, "order/size/menu classes", len(reps))
    return reps


def substitute(old, port_a, port_b, piece, left, right):
    base = [set(x) for x in old]
    new = set()
    def fresh():
        i = len(base)
        base.append(set())
        new.add(i)
        return i
    names = [fresh() if left else port_a, fresh() if right else port_b]
    names += [fresh() for _ in piece[2:]]
    for i in range(len(piece)):
        for j in piece[i]:
            if i < j:
                add(base, names[i], names[j])
    for u, v in [(port_a, names[0]), (port_b, names[1])]:
        if u != v:
            add(base, u, v)
    return base, new


def cross_prices(G, inside):
    # Every simple cycle meeting both private open sites and their exterior
    # uses a fixed exterior vertex w, and is enumerated via its two neighbors.
    prices = set()
    for w in (0, 1):
        trimmed = [s-{w} for s in G]
        for a,b in combinations(sorted(G[w]), 2):
            for path in routes(trimmed, a, b):
                if any(v in inside for v in path):
                    prices.add(len(path)+1)
    return prices


def run():
    outcomes = Counter()
    reps = fixtures()
    # A cubic two-rail strip with triangular ends realizes the additional
    # two-to-zero case at equal total order and lower total size.
    strip = [set() for _ in range(8)]
    for a, b in ((0,2), (0,3), (2,3), (2,4), (3,5), (4,5),
                 (4,6), (5,7), (6,7), (6,1), (7,1)):
        add(strip, a, b)
    assert minimum(strip)
    costs = frozenset(len(p)-1 for p in routes(strip, 0, 1))
    assert costs == frozenset((4,5,6,7))
    reps[(bill(strip), costs)] = strip
    base = [set((2,3)),set((2,3)),set((0,1)),set((0,1))]
    rows = []
    for (key, L), G in reps.items():
        for a,b in product(range(2), repeat=2):
            X, interior = substitute(base, 2, 3, G, a, b)
            assert minimum(X)
            v,e = bill(X)
            assert v == 4+key[0]-2+a+b and e == 4+key[1]+a+b
            through = set(len(p)-1 for p in routes(X, 0, 1))
            crossing = cross_prices(X, interior)
            rows.append((a+b, key, L, bill(X), through, crossing))
    for j,key,L,old,paths,cross in rows:
        for y,k,S,new,qpaths,qcross in rows:
            if new < old and all(p+y-j in L for p in S):
                assert qpaths <= paths and qcross <= cross
                assert (k[0]+y,k[1]+y) < (key[0]+j,key[1]+j)
                outcomes[(j,y)] += 1
    print("Strict replacements checked", sum(outcomes.values()))
    print("Paid join transitions", sorted(outcomes.items()))
    assert set(outcomes) == set(product(range(3), repeat=2))
    print("All new crossing and parent prices lift exactly.")
    print("Topology only. Neither internal dyadic avoidance nor global closure claimed.")


if __name__ == "__main__":
    run()
