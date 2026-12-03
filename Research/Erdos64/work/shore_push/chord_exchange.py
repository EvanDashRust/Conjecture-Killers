"""Symbolic two-copy test for separated theta contacts on two physical rails.

Every edge except the unit chord has its own formal length. Equality of
two two-sums is therefore tested on its exact edge multiplicities. The
models are local switch templates, not genuine least-counterexample shores.
"""
from collections import defaultdict
from itertools import combinations_with_replacement, permutations, product


def systems(order_a, order_b, rung_p, rung_q):
    edges = []

    def path(sites):
        edges.extend(zip(sites, sites[1:]))

    for tag, pos in [('p', rung_p), ('q', rung_q)]:
        sites = [tag + str(i) for i in range(3)]
        sites.insert(pos, tag + 'w')
        path([tag + 'L', *sites, tag + 'R'])
    for tag, rail, order in [('a', 'p', order_a), ('b', 'q', order_b)]:
        path(['u', *(tag + str(i) for i in order), 'v'])
        edges.extend((tag + str(i), rail + str(i)) for i in range(3))
    edges.append(('pw', 'qw'))
    edges.append(('pR', 'qR'))
    marked = len(edges) - 1
    edges.append(('u', 'v'))
    chord = len(edges) - 1
    graph = defaultdict(list)
    for i, (u, v) in enumerate(edges):
        graph[u].append((v, i))
        graph[v].append((u, i))
    result = []

    def walk(v, used, chosen):
        if v == 'qL':
            if marked in chosen:
                # Digits in base three can be added twice without carries.
                code = sum(3**i for i in chosen if i != chord)
                result.append((code, int(chord in chosen)))
            return
        for w, i in graph[v]:
            if w not in used:
                walk(w, used | {w}, chosen + (i,))

    walk('pL', {'pL'}, ())
    return result


def has_two_copy_exchange(menu):
    without = [code for code, use in menu if not use]
    with_chord = [code for code, use in menu if use]
    double = {a + b for a, b in combinations_with_replacement(with_chord, 2)}
    return any(a + b in double for a, b in combinations_with_replacement(without, 2))


if __name__ == '__main__':
    orders = list(permutations(range(3)))
    for p, q in product(range(4), repeat=2):
        yes = lost = 0
        counts = []
        for a, b in product(orders, repeat=2):
            routes = systems(a, b, p, q)
            yes += has_two_copy_exchange(routes)
            lost += not any(use for _, use in routes)
            counts.append(len(routes))
        print(p, q, 'exchange', yes, '/36; no chord used', lost,
              'route range', min(counts), max(counts))
