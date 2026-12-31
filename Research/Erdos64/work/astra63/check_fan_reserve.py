"""Finite path checks for fan_reserve.md section 3.

Use disjoint abstract marker-route segments only. An ear has a private
middle vertex, as does the pivot link. The proof also permits a direct
edge, since deleting that middle vertex cannot introduce a repeated site.
"""
from itertools import combinations

END = "v"
arms = {a: [a + str(i) for i in range(13)] + [END] for a in "XYZ"}
C = {a[0] for a in arms.values()} | {"other"}
F = set.union(*(set(a) for a in arms.values()))
X, Y, Z = arms.values()
early, late = X[2:5], X[8:11]
M = X[6]


def arc(A, a, b):
    i, j = A.index(a), A.index(b)
    return A[i:j + 1] if i <= j else A[j:i + 1][::-1]


def join(*parts):
    out = parts[0]
    for part in parts[1:]:
        assert out[-1] == part[0]
        out = out + part[1:]
    return out


def R(a, b):
    return [a, "reserve", b]


def active(path):
    return any(group in (path[i:i + len(group)], path[i:i + len(group)][::-1])
               for group in (early, late) for i in range(len(path)))


def trial(a, b, n):
    if b in C and a not in C:
        a, b = b, a
    for A in arms.values():
        if a in A and b in A:
            if A.index(a) > A.index(b):
                a, b = b, a
            shortcut = join(arc(A, A[0], a), R(a, b), arc(A, b, END))
            if A != X or active(shortcut):
                return join(shortcut, (X if A != X else Y)[::-1])
            return join(arc(X, X[0], a), R(a, b), arc(X, b, M),
                        [M, "link", n], arc(Y, n, Y[0]))
    if a in C:
        if b in X:
            if X.index(b) >= X.index(M):
                return join(arc(X, X[0], b), R(b, a))
            return join(R(a, b), arc(X, b, END), (Y if Y[0] != a else Z)[::-1])
        B = Y if b in Y else Z
        if a != X[0]:
            return join(R(a, b), arc(B, b, END), X[::-1])
        if B == Y:
            return join(R(a, b), arc(Y, b, n), [n, "link", M],
                        arc(X, M, END), Z[::-1])
        return join(R(a, b), arc(Z, b, END), arc(X, END, M),
                    [M, "link", n], arc(Y, n, Y[0]))
    if b in X:
        a, b = b, a
    if a in X:
        B, W = (Y, Z) if b in Y else (Z, Y)
        if X.index(a) >= X.index(M):
            return join(arc(X, X[0], a), R(a, b), arc(B, b, B[0]))
        return join(arc(B, B[0], b), R(b, a), arc(X, a, END), W[::-1])
    A, B = (Y, Z) if a in Y else (Z, Y)
    return join(arc(A, A[0], a), R(a, b), arc(B, b, END), X[::-1])


count = 0
for n in Y[1:-1]:
    for a, b in combinations(sorted((F | C) - set(early + late)), 2):
        if {a, b} <= C | {END}:
            continue
        route = trial(a, b, n)
        assert len(route) == len(set(route)), (a, b, n, route)
        assert route[0] in C and route[-1] in C and C.isdisjoint(route[1:-1])
        assert "reserve" in route and active(route)
        count += 1
print("distinct abstract reserve-end and pivot combinations checked", count)
