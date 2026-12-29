"""Finite checks for the shortcut through a block chain. Python 3, no packages."""
from itertools import combinations, permutations
from random import Random


def edge(x, y):
    assert x != y
    return min(x, y), max(x, y)


def edge_set(vertices):
    return {edge(x, y) for x, y in zip(vertices, vertices[1:])}


def check(parts, contacts, shortest, alternatives, Q):
    # Blocks on chain, their two joints, selected shortest paths, other test route.
    assert len(parts) + 1 == len(contacts)
    assert (Q[0], Q[-1]) == (contacts[0], contacts[-1])
    assert len(Q) == len(set(Q))
    hit = [bool(set(Q) & p) for p in parts]
    assert sum(hit) <= 2*len(Q)
    runs = {}
    route = set()
    i = 0
    fixed = 0
    while i < len(parts):
        if hit[i]:
            e = edge_set(shortest[i])
            fixed += len(e)
            route |= e
            i += 1
            continue
        start = i
        path = [contacts[i]]
        while i < len(parts) and not hit[i]:
            path.extend(alternatives[i][1:])
            i += 1
        key = edge(contacts[start], contacts[i])
        assert key not in route and not set(path) & set(Q)
        runs[key] = path
        route.add(key)
    assert len(runs) <= sum(hit) + 1
    E = route ^ edge_set(Q)
    assert set(runs) <= E and len(E)-len(runs) <= fixed + len(Q)-1
    nbr = {}
    for a, b in E:
        nbr.setdefault(a, set()).add(b)
        nbr.setdefault(b, set()).add(a)
    assert all(len(S) % 2 == 0 for S in nbr.values())
    copies = []
    while E:
        a, b = min(E)
        walk = [a]
        while b not in walk:
            walk.append(b)
            b = min(nbr[b]-{walk[-2]})
        circuit = walk[walk.index(b):]+[b]
        assert len(circuit) >= 4
        lift = [b]
        for x, y in zip(circuit, circuit[1:]):
            f = edge(x, y)
            E.remove(f)
            nbr[x].remove(y)
            nbr[y].remove(x)
            H = runs.get(f, [x, y])
            if H[0] != x:
                H = H[::-1]
            assert (H[0], H[-1]) == (x, y)
            lift.extend(H[1:])
        assert len(lift) >= 4 and lift[0] == lift[-1]
        assert len(set(lift[:-1])) == len(lift)-1
        copies.extend(edge_set(lift))
    true = edge_set(Q)
    for i in range(len(parts)):
        true ^= edge_set(shortest[i] if hit[i] else alternatives[i])
    assert len(set(copies)) == len(copies) and true == set(copies)
    return len(runs), len(copies)


def family(spec):
    parts, choices, varied = [], [], []
    contacts = [0]
    t = 1
    for s in spec:
        # Each nonbridge block is a cycle with the joint edge as one option.
        a = contacts[-1]
        b = t + s - 2
        v = [a] + list(range(t, b+1))
        t = b + 1
        parts.append(set(v))
        contacts.append(b)
        choices.append([a, b])
        varied.append(v)
    return parts, contacts, choices, varied


for spec in ((2,2,2,2,2,2), (3,2,2,3), (2,4,2,2), (3,3,3), (2,2,3,2,2,2)):
    args = family(spec)
    n = args[1][-1]
    V = (*range(1, n), n+1)
    count = runs = copies = 0
    for k in range(len(V)+1):
        for W in permutations(V, k):
            r, c = check(*args, [0, *W, n])
            count += 1
            runs += r
            copies += c
    print("chain", spec, "shortcut orders", count, "runs", runs, "lifted edges", copies)

rng = Random(6471)
count = runs = copies = peak = 0
for _ in range(3000):
    args = family([rng.choice((2, 2, 3, 4, 5)) for _ in range(rng.randint(10, 60))])
    n = args[1][-1]
    V = (*range(1, n), n+1, n+2)
    W = rng.sample(V, rng.randint(0, len(V)//2))
    r, c = check(*args, [0, *W, n])
    count += 1
    runs += r
    peak = max(peak, r)
    copies += c
print("seeded chains", count, "runs", runs, "peak runs", peak, "lifted edges", copies)
