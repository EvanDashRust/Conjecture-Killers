"""Search for a finite list of exact alternating-cycle constraints."""
import itertools
import json
from pathlib import Path
from fractions import Fraction
import z3 as z

N = 10
X = [z.Real(f"x{i}") for i in range(N)]
Y = [z.Real(f"y{i}") for i in range(N)]
P = [z.Real(f"p{i}") for i in range(N)]
M = z.Real("M")
H = 3*M/10 + 10
U = X+Y
out = Path(__file__).with_name("shared_ten_orders.json")


def basic():
    s = z.SolverFor("QF_LRA")
    s.add(M >= 50)
    for i in range(N):
        s.add(X[i] >= i*M/10, X[i] <= i*M/10 + 1,
              P[i] >= 0, Y[i] >= 0, Y[i] < M)
        d = Y[i] - X[i]
        s.add(z.Or(z.And(H+P[i] <= d, d <= M-H-P[i]),
                   z.And(H+P[i] <= -d, -d <= M-H-P[i])))
        s.add(*[Y[i] != x for x in X])
    return s


def active(seq, start):
    # Connectivity after contracting each of the disjoint ears.
    edges = [(seq[j] % N, seq[(j+1) % len(seq)] % N)
             for j in range(start, len(seq), 2)]
    seen = {edges[0][0]}
    for _ in edges:
        for a, b in edges:
            if a in seen or b in seen:
                seen.update([a, b])
    return len(seen) == len(edges)


def bound(seq, start, points, prices, circumference):
    omitted = 1-start
    return (sum(points[seq[(j+1) % len(seq)]]-points[seq[j]]
                for j in range(omitted, len(seq), 2))
            + omitted*circumference - sum(prices[i] for i in seq if i < N))


def search():
    s = basic()
    seen = []
    for _ in range(300):
        state = s.check()
        if state == z.unsat:
            out.write_text(json.dumps(seen, separators=(",",":"))+"\n", encoding="utf-8")
            print("generated", len(seen))
            return
        assert state == z.sat
        model = s.model()
        get = lambda a: model.eval(a).as_fraction()
        m, h = get(M), get(H)
        u, p = list(map(get, U)), list(map(get, P))
        old = len(seen)
        for k in (2, 3):
            for inds in itertools.combinations(range(N), k):
                seq = sorted([j for i in inds for j in [i,i+N]], key=lambda j:u[j])
                if len({u[j] for j in seq}) != 2*k:
                    continue
                for start in (0,1):
                    if not active(seq, start):
                        continue
                    saving = bound(seq, start, u, p, m)
                    if saving >= h or 0 <= saving <= 1:
                        continue
                    test = z.And(*[U[j] < U[l] for j,l in zip(seq, seq[1:])])
                    a = bound(seq, start, U, P, M)
                    s.add(z.Implies(test, z.Or(z.And(0 <= a, a <= 1), a >= H)))
                    seen.append([seq, start])
        assert len(seen) > old, "feasible relaxation"
    raise RuntimeError("order limit")


if __name__ == "__main__":
    search()
