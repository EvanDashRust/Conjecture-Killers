"""Random incidence profiles with exact eligibility tests at gamma=1/2."""
from decimal import Decimal as D, getcontext
from random import Random

getcontext().prec = 40
rng = Random(514)
TOL = D("1e-30")


def checked(sizes, rows, b):
    n = sum(sizes)
    # A row is the set of labels met by that component. At every proper
    # nonempty collection the tested exterior exceeds b*sqrt(mass).
    for subset in range(1, 2**len(rows)-1):
        active = [i for i in range(len(rows)) if subset >> i & 1]
        k = len(set.union(*(rows[i] for i in active)))
        if k*k*n <= b*b*sum(sizes[i] for i in active):
            return False
    m = [sum(x in row for row in rows) for x in range(b)]
    assert all(m)
    x = [D(s)/n for s in sizes]
    for num in [1, 3, 5, 12, 16]:
        p = D(num)/16
        left = sum(1-(1-p)**k for k in m) / b
        right = p*sum(t/(p+(1-p)*t).sqrt() for t in x)
        assert left + TOL >= right
        assert right + TOL >= p/(p+max(x)).sqrt()
    root2 = D(2).sqrt()
    entropy = -sum(t*t.ln() for t in x)
    assert sum(D(k).sqrt() for k in m)/b + TOL >= entropy/(4*root2)
    rhs = sum(t.sqrt().sqrt()**3 for t in x) - 1
    assert sum(D(k).sqrt().sqrt()**3 for k in m)/b + TOL >= 3*rhs/(4*root2)
    assert D(sum(m))/b + TOL >= sum(t.sqrt() for t in x)
    return True


def run():
    assert not checked([2, 2, 2], [{0}, {0, 1}, {1}], 2)
    accepted = 0
    for _ in range(1800):
        q = rng.randrange(2, 8)
        b = rng.randrange(2, 16)
        sizes = [rng.randrange(1, 301) for _ in range(q)]
        rows = [set() for i in range(q)]
        for j in range(b):
            for i in rng.sample(range(q), rng.randrange(1, q+1)):
                rows[i].add(j)
        accepted += checked(sizes, rows, b)
    assert accepted >= 100
    print("Exact nonempty-subcollection tests on 1800 incidence profiles")
    print(accepted, "accepted with entropy, fractional and full moment checks")
    print("Conditional expectations checked at", 5*accepted, "sampling probabilities")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
