"""Test physical prices under nested zero- and one-edge interfaces.

The small layers intentionally have dyadics. They test identities only.
Run with check_rigid_connector.py available. Python 3.10+, assertions on.
"""
from itertools import combinations, product
from collections import Counter
from check_rigid_connector import edge, from_edges, kconn, paths, cycles

assert __debug__


def pair(x, y):
    return tuple(sorted((x, y)))


def edges(p, close=False):
    result = {pair(a, b) for a, b in zip(p, p[1:])}
    if close:
        result.add(pair(p[-1], p[0]))
    return result


def make_layer(n, E, g):
    assert kconn(from_edges(n, E), set(range(n)), 3)
    e = (0, 1)
    G = from_edges(n, E-{e})
    assert len(G[0]) == len(G[1]) == 2
    assert set(e).isdisjoint(g)
    # Possible prices with the child omitted, or one formal traversal.
    routes = list(paths(G, *e))
    circles = list(cycles(G))
    upper = {len(p)-1 for p in routes if g not in edges(p)}
    through = {len(p)-2 for p in routes if g in edges(p)}
    lower = {len(p)-1 for p in circles if g in edges(p, True)}
    local = {len(p) for p in circles if g not in edges(p, True)}
    assert upper and lower and through
    return n, E-{e, g}, g, (upper, through, lower, local)


def layers():
    yield make_layer(4, set(combinations(range(4), 2)), (2, 3))
    rim = {(0, 1), (1, 2), (2, 3), (0, 3)}
    wheel = rim | {(i, 4) for i in range(4)}
    yield make_layer(5, wheel, (2, 4))
    yield make_layer(5, wheel, (2, 3))
    # Incoming label 01, outgoing label 23 and edge 45 form a cut.
    prism = {(0, 1), (2, 3), (4, 5)}
    for parity in (0, 1):
        prism.update(combinations(range(parity, 6, 2), 2))
    yield make_layer(6, prism, (2, 3))


def nested(steps, costs):
    # Starting body is a diamond with its bivalent ports at 0 and 1.
    G = from_edges(4, set(combinations(range(4), 2))-{(0, 1)})
    terminals = {2, 3}
    circuits = {3, 4}
    cs = []  # earlier end caps, transported to the current upper boundary
    cap_test = set()
    odd = ties = 0
    for (n, E, (x, y), (upper, through, lower, local)), (a, b) in zip(steps, costs):
        # Union the actual vertices of the two pieces only at zero joins.
        out = from_edges(n, E)
        lab = {}
        for k in range(len(G)):
            if k == 0 and not a:
                lab[k] = x
            elif k == 1 and not b:
                lab[k] = y
            else:
                lab[k] = len(out)
                out.append(set())
        for i, row in enumerate(G):
            for j in row:
                if i < j:
                    edge(out, lab[i], lab[j])
        if a:
            edge(out, x, lab[0])
        if b:
            edge(out, y, lab[1])
        G = out
        assert min(map(len, G[2:])) >= 3 and len(G[0]) == len(G[1]) == 2
        advances = {a+b+t for t in through}
        assert min(advances) >= 1
        odd += int(all(t % 2 for t in advances))
        ties += int(a+b == 0)
        circuits |= local | {a+b+t+v for t in lower for v in terminals}
        cap_test |= {a+b+t+v for t in lower for v in cs}
        cs = list(upper | {t+v for t in advances for v in cs})
        terminals = upper | {t+v for t in advances for v in terminals}
    actual = {len(p) for p in cycles(G)}
    assert cap_test <= actual and circuits == actual
    assert terminals == {len(p)-1 for p in paths(G, 0, 1)}
    return len(cap_test), odd, ties, max(map(len, G))

def main():
    library = list(layers())
    choices = list(product((0, 1), repeat=2))
    counts = Counter()
    for depth in (2, 3):
        for ids in product(range(len(library)), repeat=depth):
            if depth == 3 and ids[1] != (ids[0]+ids[-1]) % len(library):
                continue
            steps = [library[i] for i in ids]
            for costs in product(choices, repeat=depth):
                cap, odd, zeros, high = nested(steps, costs)
                counts["depth " + str(depth)] += 1
                counts["two-end cycle prices across instances"] += cap
                counts["odd-only through layers"] += odd
                counts["double identifications"] += zeros
                counts["maximum degree above three"] += int(high > 3)
    for key in sorted(counts):
        print(key, counts[key])
    print("PASS nested terminal and cycle formulas, synthetic graphs only")


if __name__ == "__main__":
    main()
