"""Test simultaneous full-turn routing. Python 3.10+, no dependencies."""
from collections import Counter
from itertools import combinations, product
from random import Random

assert __debug__


def graph(n, E):
    G = [set() for _ in range(n)]
    for i, j in E:
        assert i != j and j not in G[i]
        G[i].add(j)
        G[j].add(i)
    return G


def connected_after(G, k):
    V = set(range(len(G)))
    for S in combinations(range(len(G)), k):
        remain = V.difference(S)
        seen = set()
        todo = [min(remain)]
        while todo:
            x = todo.pop()
            if x not in seen:
                seen.add(x)
                todo.extend(G[x] & remain - seen)
        if seen != remain:
            return False
    return True


def cap(G, T):
    K = [set(row) for row in G]
    K.append(set(T))
    for v in T:
        K[v].add(len(G))
    return K


def routes(G, s, t):
    pending = [(s,)]
    while pending:
        P = pending.pop()
        if P[-1] == t:
            yield P
        else:
            pending.extend(P+(v,) for v in G[P[-1]] - set(P))


def split(P, side):
    # The three sites include the entry, even on an exit-to-exit turn.
    idx = [i for i, v in enumerate(P) if v in side]
    if len(idx) < 2 or idx[-1] - idx[0] + 1 != len(idx):
        return None
    return idx[0], idx[-1]


def verify(G, s, t, sides):
    for P in routes(G, s, t):
        spans = [split(P, S) for S in sides]
        if not all(spans):
            continue
        if not any(x in (P[l], P[r]) for x, (l,r) in zip((2,3), spans)):
            continue
        # Replace either inside section by BOTH possible triangle routes.
        pairs = sorted(zip(spans, sides))
        lengths = []
        for bits in product((0,1), repeat=2):
            path = []
            start = 0
            for ((i,j), S), bit in zip(pairs, bits):
                path.extend(P[start:i+1])
                if bit:
                    path.extend(S - {P[i],P[j]})
                start = j
            path.extend(P[start:])
            assert len(path) == len(set(path))
            assert all(b in G[a] for a,b in zip(path, path[1:]))
            lengths.append(len(path) - 1)
        assert len(set(lengths)) == 3
        return True
    return False


def check(n, pairs, stats):
    # Outer logical graph on 0..n-1; 0,1 are labels, 2,3 entries.
    W = [{v, n+2*i, n+2*i+1} for i,v in enumerate([2,3])]
    E = pairs[:]
    for i,S in enumerate(W):
        E.extend(combinations(S,2))
        E.extend([(0, n+2*i), (1, n+2*i+1)])
    G = graph(n+4, E)
    if not connected_after(G, 1):
        return
    for T in combinations([0,1]+list(range(4,n)), 3):
        if not connected_after(cap(G,T),2):
            continue
        stats["capped triples"] += 1
        for s,t in combinations(T,2):
            assert verify(G,s,t,W), (n, E, T, s,t)
            stats["outer pairs sharing " + str(len({s,t}&{0,1})) + " labels"] += 1
            stats["independent substitutions"] += 4


def four_sites(stats):
    E = [(x, i+2) for i in range(4) for x in (0,1)]
    sides = []
    for i in range(4):
        v = 6+3*i
        sides.append({v+1, v+2})
        E.extend([(v,v+1),(v,v+2),(v+1,v+2),(v,i+2),(v+1,0),(v+2,1)])
    G = graph(18,E)
    assert connected_after(G,1) and connected_after(cap(G,[2,3,4,5]),2)
    for P in routes(G,2,3):
        assert not all(S & set(P) for S in sides[2:])
        stats["four-site control paths"] += 1


if __name__ == "__main__":
    stats = Counter()
    rng = Random(640715)
    for n in range(5,9):
        E = list(combinations(range(n), 2))
        masks = (range(1 << len(E)) if n == 5 else
                 [rng.getrandbits(len(E)) for _ in range(100)])
        for mask in masks:
            check(n, [e for j,e in enumerate(E) if mask >> j & 1], stats)
    four_sites(stats)
    for i in range(3):
        assert stats["outer pairs sharing " + str(i) + " labels"]
    for key in sorted(stats):
        print(key, stats[key])
    print("PASS topology and independent substitutions only")
