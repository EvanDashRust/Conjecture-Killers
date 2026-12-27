"""Exact enumeration for the finite auxiliary-coverage obstruction.
Two counting methods: simple path search and subset dynamic programming.
Python 3.10+ with assertions enabled.
"""
from collections import Counter

assert __debug__
N = 19
S, T = 1, 18
CHORDS = ((1, 12), (2, 8), (3, 17), (6, 8), (8, 14), (13, 18))
E = [(i, i+1) for i in range(18)] + [(0, 18)] + list(CHORDS)
G = [set() for _ in range(N)]
for i, j in E:
    assert i != j and j not in G[i]
    G[i].add(j)
    G[j].add(i)


def walks(x, deleted=frozenset(), edge=None):
    pending = [(x,)]
    while pending:
        P = pending.pop()
        yield P
        v = P[-1]
        for u in G[v] - set(P) - deleted:
            if edge != tuple(sorted((u, v))):
                pending.append(P + (u,))


def dynamic(x, allowed, edge=None):
    # Weight of a state is the number of distinct orders producing it.
    count = Counter()
    layer = Counter({(1 << x, x): 1})
    adj = [sum(1 << j for j in G[i] if j in allowed and
               tuple(sorted((i, j))) != edge) for i in range(N)]
    n = 0
    while layer:
        following = Counter()
        for (mask, v), weight in layer.items():
            count[v, n] += weight
            residual = adj[v] & ~mask
            while residual:
                b = residual & -residual
                residual ^= b
                following[mask | b, b.bit_length() - 1] += weight
        layer = following
        n += 1
    return count


def cycles():
    # Least start vertex and one of the two traversal directions.
    a = Counter()
    b = Counter()
    for i in range(N):
        for P in walks(i, set(range(i))):
            if len(P) >= 3 and P[-1] in G[i] and P[1] < P[-1]:
                a[len(P)] += 1
        for (j, d), number in dynamic(i, set(range(i, N))).items():
            if d >= 2 and j in G[i]:
                b[d+1] += number
    assert all(b[L] == 2 * a[L] for L in a.keys() | b.keys())
    assert set(a) == set(range(3, N+1)) - {4, 8, 16}
    return a


def main():
    c = cycles()
    print("cycle counts", sorted(c.items()))
    assert len(G[0]) == 2 and len(G[S]) == len(G[T]) == 3
    assert [i for i in range(N) if len(G[i]) > 3] == [8]
    assert len(G[8]) == 5
    low = [v for v in range(1, N) if len(G[v]) < 3]
    print("additional bivalents", low)
    assert len(low) == 8
    V = set(range(1, N))
    for i in V:
        assert {P[-1] for P in walks(min(V-{i}), {i, 0})} == V-{i}
    X = V - {S, T}
    B = [e for e in E if 0 not in e]
    for edge in [None] + B:
        reaches = []
        for x in (S, T):
            dp = dynamic(x, V, edge)
            dfs = Counter((P[-1], len(P)-1) for P in walks(x, {0}, edge))
            assert dp == dfs
            reaches.append({v for v, d in dp if d in (2, 6, 14)} & X)
            if edge is None:
                assert reaches[-1] == X
                lengths = sorted(d for v, d in dp if v == S+T-x)
                assert lengths == sorted(set(range(3, 18)) - {6, 14})
                assert all(dp[v, 14] or dynamic(S+T-x, V)[v, 14] for v in X)
        assert reaches[0] | reaches[1] == X
    print("terminal spectrum", lengths)
    print("both sources reach every auxiliary site", len(X))
    print("one-edge deletions preserving union coverage", len(B))
    for r in (2, 6, 14):
        L, R = [[P for P in walks(x, {0}) if len(P)-1 == r and P[-1] in X]
                for x in (S, T)]
        both = {P[-1] for P in L} & {P[-1] for P in R}
        union = {P[-1] for P in L+R}
        disjoint = 0
        for P in L:
            for Q in R:
                if set(P) & set(Q):
                    continue
                disjoint += 1
                assert not (G[P[-1]] & G[Q[-1]] - set(P) - set(Q) - {0})
        print("price", r, "both", len(both), "either", len(union),
              "disjoint pairs", disjoint)
    print("PASS fixed graph only")


if __name__ == "__main__":
    main()
