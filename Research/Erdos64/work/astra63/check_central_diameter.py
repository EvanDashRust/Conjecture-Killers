"""Controls for central_diameter.md and priced_light_bridges.md.

Check the pruning and quotient count on random valid incidence trees.
Use shorter level periods to exercise nonempty deletions, and check the
actual constants separately. No assumption that the abstract trees have
physical dyadic-free realizations. Python 3.10+, standard library.
"""

from collections import Counter, defaultdict, deque
from random import Random


def random_incidence(rng, n):
    # Begin with a tree on contact and branching sites. Interior nodes
    # are independently actual sites or central blocks. Insert site
    # nodes between adjacent blocks and chain nodes between sites.
    g = [{1}, {0}]
    for _ in range(n):
        old = rng.choice([v for v, N in enumerate(g) if len(N) == 1])
        for _ in range(rng.randint(2, 5)):
            g[old].add(len(g))
            g.append({old})
    leaves = {u for u, nbr in enumerate(g) if len(nbr) == 1}
    blocks = {u for u, nbr in enumerate(g) if len(nbr) > 1 and rng.randrange(2)}
    edges = [(u, v) for u, nbr in enumerate(g) for v in nbr if u < v]
    # Central nodes can be consecutive in the unexpanded tree.
    # Sometimes leave a chain between central and ordinary nodes too.
    for u, v in edges:
        seq = [u]
        if u in blocks and v in blocks and rng.randrange(3) == 0:
            seq.append(len(g))
            g.append(set())
        elif (u in blocks) == (v in blocks) or u in leaves or v in leaves or rng.randrange(2):
            if u in blocks:
                seq.append(len(g))
                g.append(set())
            blocks.add(len(g))
            seq.append(len(g))
            g.append(set())
            if v in blocks:
                seq.append(len(g))
                g.append(set())
        seq.append(v)
        g[u].remove(v)
        g[v].remove(u)
        for x, y in zip(seq, seq[1:]):
            g[x].add(y)
            g[y].add(x)
    V = set(range(len(g))) - blocks
    assert leaves == {v for v in V if len(g[v]) == 1}
    assert all(len(g[c]) >= 2 and g[c] <= V for c in blocks)
    assert all(g[x] <= blocks and (len(g[x]) != 2 or
               any(len(g[c]) >= 3 for c in g[x])) for x in V)
    assert sum(map(len, g)) == 2 * (len(g) - 1)
    assert len(V) <= 5 * len(leaves)
    assert sum(len(g[c]) for c in blocks) <= 10 * len(leaves)
    return g, leaves, blocks


def components(g, ban):
    label = {}
    pieces = []
    for i in range(len(g)):
        if i in ban or i in label:
            continue
        seen, todo = {i}, [i]
        while todo:
            v = todo.pop()
            more = g[v] - ban - seen
            todo.extend(more)
            seen.update(more)
        label.update(dict.fromkeys(seen, len(pieces)))
        pieces.append(seen)
    return label, pieces


def diameter(g, vertices):
    def far(v):
        todo = deque([v])
        dist = {v: 0}
        while todo:
            x = todo.popleft()
            for y in g[x] & vertices:
                if y not in dist:
                    dist[y] = 1 + dist[x]
                    todo.append(y)
        assert len(dist) == len(vertices)
        return x, dist[x]
    return far(far(min(vertices))[0])[1]


def check_one(rng, i, counts):
    g, T, B = random_incidence(rng, 1 + i % 26)
    period = rng.randint(2, 7)
    # Tree bipartition allows using ordinary distance from a site to
    # recover block depth by rounding up half the number of edges.
    root = rng.choice(sorted(T))
    level = {root: 0}
    todo = [root]
    while todo:
        v = todo.pop()
        for w in g[v] - set(level):
            level[w] = level[v] + 1
            todo.append(w)
    assert len(level) == len(g)
    parts = [set() for _ in range(period)]
    for c in B:
        assert level[c] % 2
        parts[((level[c]+1)//2) % period].add(c)

    def cost(removed):
        return sum(len(g[c]) for c in removed)

    ban = set(min(parts, key=cost))
    bands = [set() for _ in range(period)]
    for c in B - ban:
        if len(g[c]) == 2:
            bands[rng.randrange(period)].add(c)
    ban.update(min(bands, key=cost))
    E = cost(ban)
    assert period*E <= 20*len(T)
    _, trees = components(g, ban)
    assert all(diameter(g, W) <= 4*period+2 for W in trees)

    choices = {c for c in B - ban if len(g[c]) == 2}
    links = {c for c in choices if g[c] & T or rng.randrange(3) == 1}
    # Try returning a few more candidate links to the light graph.
    for c in rng.sample(sorted(links), min(5, len(links))):
        labels, _ = components(g, ban | (links - {c}))
        if len({labels[t] for t in T}) == len(T):
            links.remove(c)
    labels, trees = components(g, ban | links)
    assert all(len(t & T) <= 1 for t in trees)
    assert len(T) <= len(trees) <= 1 + E + len(links)
    assert 2*(E+len(links)) >= len(T)
    # Identify precisely the components at terminal occurrences.
    homes = {labels[t] for t in T}
    def at(v):
        return -1 if labels[v] in homes else labels[v]
    graph = defaultdict(set)
    for c in links:
        x, y = map(at, g[c])
        graph[x].add(y)
        graph[y].add(x)
        counts["loops"] += x == y
    # Enumerate simple paths also in the presence of loops and parallels.
    q = set(graph)
    stack = [(node, {node}) for node in q]
    longest = 0
    while stack:
        v, used = stack.pop()
        longest = max(longest, len(used))
        for w in graph[v] - used:
            stack.append((w, used | {w}))
    assert longest <= 4*period+8
    counts['trees'] += 1
    counts['cut_nodes'] += len(ban)
    counts['central_cut'] += sum(len(g[c]) >= 3 for c in ban)
    counts['site_occurrences'] += len(T)
    counts['shared_central_site'] += sum(
        sum(len(g[c]) >= 3 for c in g[x]) >= 2 for x in set(range(len(g))) - B)
    counts['links'] += len(links)
    counts['max_quotient_path'] = max(counts['max_quotient_path'], longest)


def budget():
    R = 100000
    assert (R//2-11940)*3200 > 1192*R
    assert 20*3200 < R
    samples = 0
    for T in range(2, 10001):
        E = 20*T//R
        if T <= 2*(596*(2+E)+E):
            assert E == 0 and T < 3200
            samples += 1
    print("Full constants, feasible aggregate T with empty deletions", samples)
    # A large central block has at least three directions. After division
    # by its total incidence B, the extreme right-hand side is at B=3.
    assert (R//2 - 11940) * 2700 * 3 > (1192 + 597*3)*R
    print("Uncut incidence comparison T <= 2700 B")
    # A costed bridge used on either type of cut pays its own load.
    for d in range(1, 2000):
        for hits in (1, 2):
            assert 2*d + 1 > hits*d
    print("Weighted bridge checks", 2*1999)


def main():
    rng = Random(64355)
    counts = Counter()
    for i in range(2400):
        check_one(rng, i, counts)
    assert counts['central_cut'] and counts['shared_central_site'] and counts['loops']
    print("Incidence checks", dict(sorted(counts.items())))
    budget()


if __name__ == '__main__':
    assert __debug__
    main()
