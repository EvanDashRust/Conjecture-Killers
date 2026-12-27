"""Construct and check induced-forest exchanges on actual subcubic supports.

Controls need not be dyadic-free.  Blocked centers are tested by replacing
the path and restoring *all* induced edges.  There is no graph library.
"""
from collections import Counter
from itertools import product

assert __debug__
totals = Counter()


def edge(a, b):
    assert a != b
    return min(a, b), max(a, b)


def path_edges(p):
    return {edge(a, b) for a, b in zip(p, p[1:])}


def forest(I, edges):
    # Components as sets, deliberately no assumption on the shape of I.
    parts = {i: {i} for i in I}
    for a, b in sorted(edges):
        if a not in I or b not in I:
            continue
        if parts[a] is parts[b]:
            return None
        u = parts[a] | parts[b]
        for v in u:
            parts[v] = u
    return parts


def check(vertices, edges, I, paths, links):
    sets = forest(I, edges)
    assert sets is not None
    assert set(links) == {x for p in paths for x in (p[0], p[-1])}
    v = list(I)
    for p in paths:
        assert len(p) >= 2 and not ((len(p) + 2) & (len(p) + 1))
        assert path_edges(p) <= edges
        v.extend(p)
    assert len(v) == len(set(v)) and set(v) == vertices
    assert all(t in I and edge(x, t) in edges for x, t in links.items())
    parity = Counter(min(sets[x]) for x in links.values())
    assert all(c % 2 == 0 for c in parity.values())
    assert max(Counter(x for e in edges for x in e).values()) <= 3
    return sum(len(p)**2 for p in paths)


def swaps():
    for k in range(3, 7):
        n = 2**k - 2
        for dist in range(1, 8):
            Q = list(range(dist + 1))
            for c in range(dist):
                d = c + 1
                # Flag 0 no attached tree, 1 even tree, 2 odd tree.
                for u, v in product(range(3), repeat=2):
                    I = set(Q)
                    edges = path_edges(Q)
                    legs = {}
                    for z, flag in ((c, u), (d, v)):
                        if flag:
                            w = len(I)
                            I.add(w)
                            edges.add(edge(z, w))
                            legs[z] = w
                    p = list(range(len(I), len(I) + n))
                    half = n // 2
                    a, b = p[half-1:half+1]
                    edges.update(path_edges(p))
                    edges.update({edge(Q[0], a), edge(Q[-1], b)})
                    # Use two free leaves in a branch away from c,d,
                    # or give the main links to a separate tree.
                    main = list(set(Q) - {c, d})
                    old = {z: legs[z] for z, f in ((c, u), (d, v)) if f == 2}
                    needed = len(old) % 2
                    if len(main) < needed:
                        continue
                    sites = list(old.values()) + main[:needed]
                    for use_q in (0, 1):
                        if use_q and len(main) < needed + 2:
                            continue
                        graph = set(edges)
                        base = set(I)
                        if use_q:
                            l, r = main[needed:needed+2]
                        else:
                            l = 200
                            r = 201
                            base.update({l, r})
                            graph.add(edge(l, r))
                        links = {p[0]: l, p[-1]: r}
                        extra = []
                        for j in range(0, len(sites), 2):
                            z = [202+j, 203+j]
                            graph.update(path_edges(z))
                            extra.append(z)
                            links.update(dict(zip(z, sites[j:j+2])))
                        graph.update(edge(x, y) for x, y in links.items())
                        V = {z for e in graph for z in e}
                        old_cost = check(V, graph, base, [p]+extra, links)
                        new = (base | {a, b}) - {c, d}
                        paths = [p[:half-1], p[half+1:], [c, d]] + extra
                        send = links.copy()
                        send[p[half-2]] = a
                        send[p[half+1]] = b
                        send[c] = old.get(c, c-1 if c else a)
                        send[d] = old.get(d, d+1 if d < dist else b)
                        assert check(V, graph, new, paths, send) < old_cost
                        totals["occupied-edge exchange"] += 1
                        totals["odd detached trees"] += len(old)

def triangle():
    for k in range(3, 10):
        for leaf, alternative in product(range(2), repeat=2):
            x = 0
            I = {0, 1, 2, 3}
            p = list(range(4, 2**k + 2))
            h = len(p) // 2
            a, b = p[h-1:h+1]
            G = path_edges(p) | {edge(x, a), edge(x, b),
                                 edge(p[0], 1), edge(p[-1], 2), (1, 2)}
            if leaf:
                G.add((0, 1))
            if alternative:
                G.add(edge(p[0], 3))
            links = {p[0]: 1, p[-1]: 2}
            V = I | set(p)
            cost = check(V, G, I, [p], links)
            q = p[1:h] + [x] + p[h:]
            assert q[h-1:h+1] == [x, b]
            J = (I - {x}) | {p[0]}
            send = {q[0]: p[0], q[-1]: 2}
            assert check(V, G, J, [q], send) == cost
            left, right = q[:h-1], q[h+1:]
            send[left[-1]] = x
            send[right[0]] = b
            check(V, G, J | {x, b}, [left, right], send)
            totals["triangle exchanges"] += 1


def compositions(h):
    if not h:
        yield []
    j = 1
    while j <= h:
        for suffix in compositions(h-j):
            yield [j] + suffix
        j *= 2


def split():
    for k in range(2, 6):
        n = 2**k - 2
        p = list(range(4, 4 + n))
        # The end targets can be in one component or in different ones.
        # Extra 2-path closes the two arrivals independently of that choice.
        for joined in [False, True]:
            I = {0, 1}
            links = {2: 0, 3: 1, p[0]: 0, p[-1]: 1}
            G = path_edges(p) | {(2, 3)} | {edge(x, y) for x, y in links.items()}
            if joined:
                G.add((0, 1))
            V = set(range(n + 4))
            check(V, G, I, [p, [2, 3]], links)
            for comp in compositions(2**(k-1)):
                if len(comp) < 2:
                    continue
                cuts = set()
                i = 0
                for z in comp[:-1]:
                    i += z
                    cuts.update(p[2*i-2:2*i])
                J = I | cuts
                if forest(J, G) is None:
                    totals["cyclic composition"] += 1
                    continue
                paths = [[2, 3]]
                send = {2: 0, 3: 1}
                i = 0
                for z in comp:
                    j = i + 2*z-2
                    if j > i:
                        paths.append(p[i:j])
                        send[p[i]] = p[i-1] if i else 0
                        send[p[j-1]] = p[j] if j < n else 1
                    i = j + 2
                check(V, G, J, paths, send)
                totals["split composition"] += 1


if __name__ == "__main__":
    swaps()
    triangle()
    split()
    for name in sorted(totals):
        print(name, totals[name])
    print("All exchanges checked")
