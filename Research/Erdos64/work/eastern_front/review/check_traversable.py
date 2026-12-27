"""Finite checks for TraversableArms.md. No external packages.

Arithmetic checks are exhaustive after subtracting the two stated lower
bounds on Q. All coefficients of C, P, O, u, rho and n_c are positive.
At a listed cutoff value, increasing that count further cannot create a
new exception. Each projected route is checked as a physical simple path
on explicit interior vertices. The arguments for arbitrary groups are
given in the written proof.
"""
from itertools import product


def double_exceptions():
    exceptions = set()
    for tau, r, delta, d in product([1, 2], range(3), range(3), range(3)):
        if r > 1+2*delta or (tau == 2 and r):
            continue
        for C, P, O, u, rho, nc in product(range(12), range(6), range(5),
                                          range(3), range(2), range(3)):
            if tau == 2 and nc or d == 0 and C == 0:
                continue
            clean = tau == r == 1 and nc == 0
            extra = d == 0 or d == 1 and clean and delta == 0
            b = 4 - d
            if clean and delta == 0 and d == 2 and O == 0 and C <= 1:
                b = 1
            q5 = (3*C+14-16*tau+5*d+54*delta-27*r+7*P+10*O+
                  23*u+24*nc+44*rho+5*clean+24*extra)
            q3 = (11*C+14-8*tau+5*d+54*delta-27*r+15*P+26*O+
                  23*u+16*nc+44*rho-8*b+5*clean)
            if max(q5, q3) < 0:
                if C == 11 or P == 5 or O == 4 or u == 2 or rho or nc == 2:
                    raise ValueError("cutoff reached")
                if delta or rho or u or nc or O:
                    raise ValueError("unexpected exception")
                exceptions.add((tau, r, d, C, P))
    expected = {(1, 1, 2, 0, 0), (1, 1, 2, 1, 0), (2, 0, 1, 0, 0),
                (2, 0, 1, 0, 1), (2, 0, 1, 1, 0), (2, 0, 2, 0, 0)}
    if exceptions != expected:
        raise ValueError(exceptions)
    print("double exceptions (tau,r,d,C,P)", sorted(exceptions))


def single_cases():
    checked = 0
    for d, C, P, O, u, rho in product(range(3), range(3), range(5),
                                       range(3), range(3), range(2)):
        if not d and not C:
            continue
        if 19*C+26*O+11*P+19*u+36*rho+11*(d == 0) >= 20+7*d:
            continue
        if rho or C == 2 or P == 4 or O == 2 or u == 2 or not d:
            raise ValueError("cutoff reached")
        target = 42*C+22+5*d+32*(P+2*O+u)
        if C:
            if O or u or P > 1 or P and d != 2:
                raise ValueError("missing case")
            bounds = [(19, 6)] if P else [(14-i, 2+i) for i in range(3)]+[
                (11, 5), (13, 2), (7, 5)]
        elif O:
            if P or u:
                raise ValueError("missing case")
            bounds = [(13+3*d, 4)]
        elif u:
            bounds = [(14 if P else 7, 3+P)]
        elif P:
            bounds = [(6+4*P, 2)]
        else:
            bounds = [(6-i, i) for i in range(3)]
        if any(4*a+5*X > target for a, X in bounds):
            raise ValueError(d, C, P, O, u, target, bounds)
        checked += 1
    print("single parameter tuples requiring the chain arguments", checked)


def route_check(j):
    edges = set()

    def path(*vertices):
        edges.update(frozenset(pair) for pair in zip(vertices, vertices[1:]))

    path("s", "z", 1, 2, 3, 4, 5, 6)
    path("v", 3)
    path("v", j)
    path("v", "c1", "c2", "c3", "c4", "v")
    free = {"s", 5, "c1"}
    pairs = set()
    for seq in [("s", "z", 1, 2, 3, 4, 5), ("s", "z", 1, 2, 3, "v", "c1"),
                (5, j, "v", "c4", "c3", "c2", "c1")]:
        if len(seq) != len(set(seq)) or len(seq) != 7:
            raise ValueError("not a simple six-edge path")
        if not all(frozenset(uv) in edges for uv in zip(seq, seq[1:])):
            raise ValueError("missing edge")
        pair = frozenset([seq[0], seq[-1]])
        if not pair <= free:
            raise ValueError("wrong terminal")
        pairs.add(pair)
    if len(pairs) != 3:
        raise ValueError("missing pair")
    print("clean path triad, second contact", j, "verified")


if __name__ == "__main__":
    single_cases()
    double_exceptions()
    for j in [4, 6]:
        route_check(j)
