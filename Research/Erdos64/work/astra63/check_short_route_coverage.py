"""Test two elementary claims on arbitrary short-path unions.

Enumerate all labeled graphs through six vertices, fixing terminal labels
by symmetry. No asymptotic statement is certified here.
"""
from itertools import combinations


def lists(adj, s, t):
    def step(P):
        if P[-1] == t:
            yield P
            return
        for v in sorted(adj[P[-1]]):
            if v not in P:
                yield from step(P+(v,))
    yield from step((s,))


def edges(P):
    return set(tuple(sorted(pair)) for pair in zip(P,P[1:]))


def main():
    cases = accesses = closures = multiple = 0
    for n in range(2,7):
        E = list(combinations(range(n), 2))
        for mask in range(1 << len(E)):
            G = [set() for _ in range(n)]
            for i, (x,y) in enumerate(E):
                if mask >> i & 1:
                    G[x].add(y)
                    G[y].add(x)
            choices = list(lists(G, 0, n-1))
            if not choices:
                continue
            profiles = {P:edges(P) for P in choices}
            for a in sorted({len(P)-1 for P in choices}):
                low = [P for P in choices if len(P) <= a+1]
                old = {P for P in low}
                allowed = set.union(*(profiles[P] for P in low))
                forced = set.intersection(*(profiles[P] for P in low))
                V = set.union(*(set(P) for P in low))
                for P in choices:
                    if profiles[P] <= allowed:
                        assert forced <= profiles[P]
                        multiple += int(P not in old)
                cases += 1
                W = [set() for _ in range(n)]
                for i,j in allowed:
                    W[i].add(j)
                    W[j].add(i)
                for x,y in combinations(sorted(V), 2):
                    if any(x in P and y in P for P in low):
                        accesses += 1
                        continue
                    found = False
                    for u,v in ((x,y),(y,x)):
                        for A in lists(W,0,u):
                            for B in lists(W,v,n-1):
                                if len(A)+len(B)-2 > a or set(A) & set(B):
                                    continue
                                found = True
                                if v in G[u]:
                                    assert A+B in choices
                                    assert len(A+B)-1 <= a+1
                                    closures += 1
                                break
                            if found:
                                break
                        if found:
                            break
                    assert found
                    accesses += 1
    print("unions",cases,"extra routes covered by bridge checks",multiple)
    print("access pairs",accesses,"new adjacencies tested",closures)


if __name__ == "__main__":
    assert __debug__
    main()
