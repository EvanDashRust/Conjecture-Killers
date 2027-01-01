"""Checks for the tree descent. Run with python -B."""
from fractions import Fraction as F
from math import ceil
from random import Random


def leq(x, y):
    assert x <= y + 1e-10 * (1 + y), (x, y)


rng = Random(888011)
weak, paired, transitions = 0, 0, 0
for af, pf in [(F(2, 5), F(3, 2)), (F(1, 2), F(9, 5)), (F(5, 8), F(9, 4)),
               (F(3, 4), F(16, 5)), (F(7, 8), F(23, 4))]:
    rho_f = 1 - pf * (1 - af)
    eps_f = rho_f / (8 * pf)
    assert 0 < rho_f < 1
    log_R = ceil((4 * pf + 1) / (rho_f / 2 - eps_f * pf))
    # 2^(p-1)*5^p < 2^(4p). No floating point exponent checks here.
    assert 4 * pf + log_R * eps_f * pf <= log_R * rho_f / 2 - 1
    assert 4 * pf - 1 + log_R * eps_f * pf < log_R * rho_f
    a, p, eps, rho = map(float, [af, pf, eps_f, rho_f])
    J = ceil(8 / eps_f)
    for t in range(10000):
        s = rng.randrange(100, 10**6)
        m = rng.randrange(s + 1, 17 * s + 1)
        b = rng.randrange(int(m**(1 - eps)) + 1)
        x = rng.randrange(1, m // 2 + 1)
        theta = m**(-a) + b / (J * m)
        upper = min(x // 4, ceil(theta * x) - 1)
        if upper < 0:
            continue
        y = rng.randrange(upper + 1)
        assert y < theta * x and 4 * y <= x
        assert 2 * (m*m - (x+y)**2 - (m-x)**2) >= m*x
        w = (m / s)**eps
        w1 = ((x + y) / s)**eps if x + y > s else 0.25
        w2 = ((m - x) / s)**eps if m - x > s else 0.25
        leq(max(w1, w2), w * (1 - eps * x / (2 * m)))
        leq(max(w1, w2) * (b + 2 * y), w * (b + 2 * x * s**(-a)))
        leq(0.25 * 3 * b, w * b)
        leq((m**(1-eps))**p * m**(p*eps), m**p)
        weak += 1

        # Worst possible upper ratio for the geometric recurrence.
        r = 1 + rng.random() * 10000
        q = r**(rho / 2) / 2
        leq(q * 2 * (r*s)**(-rho) + s**(-rho), 2 * s**(-rho))
        leq(r**(p*eps) * q, r)
        transitions += 1
for k in range(2, 500):
    for private in range(k+1):
        old = k - private
        pairs = k * (k - 1) // 2 - old * (old - 1) // 2
        assert 2 * pairs >= private * (k - 1)
        paired += 1
print("five exponent choices, including sub-half and strict")
print("weak split inequalities", weak)
print("stage recurrences", transitions)
print("private pair payments", paired)
