"""Literal augmented diagonal bases. All lengths count edges. No graph package."""
from collections import Counter
from itertools import combinations

v, b, s, y = range(10, 14)
spares = (3, 6, 12)
powers = (4, 8, 16, 32, 64)
bare = tuple([(i, (i+1) % 10) for i in range(10)] +
             [(0, v), (v, b), (b, 8), (v, s), (b, y)])
hubs, sat = {s, y}, {v, b}
available = tuple(range(10))
no_tip = {(0, 9), (8, 9)}


def graph(edges):
    adj = [0]*(1+max(max(a) for a in edges))
    for u, t in edges:
        adj[u] |= 1 << t
        adj[t] |= 1 << u
    return adj


def routes(adj, x, z):
    pending = [(x, 1 << x)]
    while pending:
        i, used = pending.pop()
        if i == z:
            yield used.bit_count()-1
        else:
            opts = adj[i] & ~used
            while opts:
                bit = opts & -opts
                opts -= bit
                pending.append((bit.bit_length()-1, used | bit))


def bad_hub(t, reserve=spares):
    return t == 8 or any(t+d in powers for d in reserve)


def check_step(old, new, x, z, added, reserve=spares):
    # All newly formed cycles must contain the new link.
    for d in routes(old, x, z):
        if d+added in powers:
            return 'local'
    for d in routes(new, s, y):
        if bad_hub(d, reserve):
            return 'hub'
    return None


def histories(history=(), edges=bare, counts=None):
    """All successive two-contact additions. Do not cap outdegrees."""
    yield history, edges
    adj = graph(edges)
    if len(history) >= 4:
        return
    for i, j in combinations(available+tuple(range(14, len(adj))), 2):
        if (i, j) in no_tip:
            continue
        z = len(adj)
        after = edges+((i, z), (j, z))
        reason = check_step(adj, graph(after), i, j, 2)
        if counts is not None:
            counts[len(history)+1, reason or 'ok'] += 1
        if not reason:
            yield from histories(history+((i, j),), after, counts)


def refinements(initial, reserve=spares):
    """Edges possible in the induced graph including all hub contacts."""
    g = graph(initial)
    roots = available + tuple(range(14, len(g)))
    slots = [(i, j) for i, j in combinations(roots+(s, y), 2)
             if {i, j} != hubs and not (g[i] & (1 << j))]

    def add(edges, at):
        yield edges
        adj = graph(edges)
        for k in range(at, len(slots)):
            i, j = slots[k]
            if {i, j} & {0, 8, 9} and {i, j} & hubs:
                continue
            after = edges+((i, j),)
            z = graph(after)
            # The original cells are bare. No third triangle tip at p,w or c,w.
            if z[0] & z[9] or z[8] & z[9]:
                continue
            if check_step(adj, z, i, j, 1, reserve) is not None:
                continue
            yield from add(after, k+1)
    yield from add(initial, 0)


def normalize(edges):
    # Fixed names in the literal base. Forget only addition order and parent choices.
    from itertools import permutations
    n = len(graph(edges))
    def encode(perm):
        names = tuple(range(14))+perm
        return tuple(sorted(tuple(sorted((names[i], names[j]))) for i, j in edges))
    return min(encode(p) for p in permutations(range(14, n)))


def shapes():
    found = set()
    for h, initial in histories():
        for e in refinements(initial):
            a = normalize(e)
            if a not in found:
                found.add(a)
                yield a


def slack_reduced(g):
    high = {i for i, adj in enumerate(g) if adj.bit_count() >= 4} | hubs
    return not any(g[i] & (1 << j) for i, j in combinations(sorted(high), 2))


def external_count(g):
    return sum(g[i].bit_count() == 2 for i in set(range(len(g)))-hubs)


if __name__ == "__main__":
    c = Counter()
    d = Counter()
    for e in shapes():
        g = graph(e)
        c[len(g)-14, g[s].bit_count(), g[y].bit_count()] += 1
        if slack_reduced(g):
            d[external_count(g), g[s].bit_count(), g[y].bit_count()] += 1
    print(sum(c.values()), sorted(c.items()))
    print(sum(d.values()), sorted(d.items()))
