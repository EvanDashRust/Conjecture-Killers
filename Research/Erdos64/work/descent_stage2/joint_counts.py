"""Find integral primal/dual stub counts for the pentagon plus singleton.

Use the symmetric boundary S: terminal i misses the rim edge (-i,1-i)
in cyclic coordinates 0..4. L and R use identical counts. Opposite cyclic
rotations on the two sides commute with the physical incidence model.
"""
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'parity' / 'lp_deps'))


def edge(i, j):
    return tuple(sorted((i, j)))


def p(i):
    return edge(5, i % 5)


def q(i):
    return edge(6, i % 5)


def r(i):
    return edge(i % 5, (i + 1) % 5)


h = (5, 6)
edges = sorted({e for i in range(5) for e in (p(i), q(i), r(i))} | {h})
faces = [tuple(sorted((edge(i,j), edge(j,k), edge(i,k))))
         for i,j,k in combinations(range(7), 3)
         if all(e in edges for e in (edge(i,j), edge(j,k), edge(i,k)))]


def rot(e, k):
    return edge(*(v if v >= 5 else (v + k) % 5 for v in e))


def counts():
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    pairs = [(i,j) for i in range(16) for j in range(i+1,16)]
    orbit_columns = []
    orbits = []
    seen = set()
    for e in edges:
        for t in faces:
            orbit = sorted({(rot(e,k), tuple(sorted(rot(f,-k) for f in t))) for k in range(5)})
            if orbit[0] in seen:
                continue
            seen.add(orbit[0])
            hist = Counter((edges.index(a), edges.index(b)) for a, face in orbit for b in face)
            orbit_columns.append([hist[i,j] - hist[j,i] for i,j in pairs])
            orbits.append(orbit)
    # Choose terminal completion faces: top on the rim, one meridian for h.
    # Choosing full vertex types first lets us nominate a terminal thereafter.
    missing = Counter((edges.index(p(i)), edges.index(r(-i))) for i in range(5))
    missing[edges.index(h), edges.index(h)] += 1
    rhs = np.array([missing[i,j] - missing[j,i] for i,j in pairs])
    # A terminal of unit type needs a face through its specified missing edge.
    # Cyclic symmetry permits imposing one of each rim orbit to cover all 5.
    # The singleton needs one of the five faces on h; choose one after solving.
    lower = np.zeros(len(orbits))
    for k, orbit in enumerate(orbits):
        if any(a == p(0) and r(0) in t and p(0) in t for a,t in orbit):
            lower[k] = 1
        if any(a == h and h in t for a,t in orbit):
            lower[k] = 1
    # Demand all three face orbits and leave enough exchangeable stubs to wire.
    cover = np.array([[sum(1 for a,t in orbit if t == face) for orbit in orbits] for face in faces])
    opt = milp(np.ones(len(orbits)), integrality=np.ones(len(orbits)),
               bounds=Bounds(lower, np.full(len(orbits), np.inf)),
               constraints=[LinearConstraint(np.array(orbit_columns).T, rhs, rhs),
                            LinearConstraint(cover, 3, np.inf)],
               options={'time_limit': 20, 'mip_rel_gap': .15})
    if opt.x is None:
        raise RuntimeError(opt.message)
    weights = np.rint(opt.x).astype(int)
    assert (np.array(orbit_columns).T @ weights == rhs).all()
    data = [(edges.index(a), faces.index(t)) for n, orbit in zip(weights, orbits) for a,t in orbit for _ in range(n)]
    print(f'feasible counts: {len(data)} vertices per side, {len(orbits)} variables')
    (HERE / 'joint_counts.json').write_text(json.dumps(data))


if __name__ == '__main__':
    counts()
