"""Test necessary arithmetic conditions on a four-expanded-stem rooted diamond."""
import argparse
import json
from itertools import combinations
import z3


def powers(bound):
    p = 4
    while p <= bound:
        yield p
        p *= 2


def probe(h, j, *, cubic=False, tetrahedra=False):
    # One variable per raw length, not per tuple of four chosen paths.
    mins = (h, h, j, j)
    sets = [{x: z3.Bool(f'p{i}_{x}') for x in range(a, 2*a+3)}
            for i, a in enumerate(mins)]
    solver = z3.Solver()
    for i, (a, menu) in enumerate(zip(mins, sets)):
        solver.add(menu[a], z3.Or(menu[2*a+1], menu[2*a+2]))
        ds = list(powers(2*a+8))
        # Fuse nonadjacent ports at distance >=3, or close by one fresh edge.
        for q in ([0] if a >= 3 else []) + ([1] if a >= 2 else []) + [2]:
            solver.add(z3.Or([menu[D-q] for D in ds if D-q in menu]))
        solver.add(z3.Or([menu[D-q] for D in ds for q in (3,4) if D-q in menu]))
        if cubic and a >= 4:
            solver.add(z3.Or([menu[D+1] for D in ds if D+1 in menu]))
    for i,k in [(0,3),(1,2)]:
        solver.add(z3.Or(z3.Not(sets[i][2*mins[i]+2]), z3.Not(sets[k][2*mins[k]+2])))
    sums = {}
    for i,k in combinations(range(4), 2):
        buckets = {}
        for a, u in sets[i].items():
            for b, v in sets[k].items():
                buckets.setdefault(a+b, []).append(z3.And(u,v))
        sums[i,k] = {n:z3.Bool(f's{i}_{k}_{n}') for n in buckets}
        for n, terms in buckets.items():
            solver.add(sums[i,k][n] == z3.Or(terms))
        table = sums[i,k]
        ds = list(powers(max(table)+8))
        # Unit and fused ring joins and one bivalent hinge, repaired by triangle.
        shifts = [1,2,3]
        if max(mins[i], mins[k]) >= 2:
            shifts.append(0)
        if mins[i] == mins[k]:
            shifts.append(4)
        if (i,k) in [(0,1),(2,3)]:
            shifts.append(6)
            for D in ds:
                if D-5 in table:
                    solver.add(z3.Not(table[D-5]))
        for q in shifts:
            solver.add(z3.Or([table[D-q] for D in ds if D-q in table]))
        if tetrahedra:
            # Any two distinct children may replace incident edges of K4.
            # At each interface either retain the unit join or fuse the port.
            for p in range(3):
                for q in range(3):
                    parts = ((sets[i],p+2),(sets[i],p+3),(sets[k],q+2),
                             (sets[k],q+3),(table,p+q+1),(table,p+q+2))
                    solver.add(z3.Or([vals[D-r] for vals,r in parts
                                      for D in powers(max(vals)+r) if D-r in vals]))
    left, right = sums[0,1], sums[2,3]
    for i,k,l in combinations(range(4), 3):
        ab, c = sums[i,k], sets[l]
        for q in range(5):
            solver.add(z3.Or([z3.And(v,c[D-q-a])
                for D in powers(max(ab)+max(c)+q)
                for a,v in ab.items() if D-q-a in c]))
    for q in range(7):
        solver.add(z3.Or([z3.And(v,right[D-q-a])
            for D in powers(max(left)+max(right)+q)
            for a,v in left.items() if D-q-a in right]))
    for D in powers(max(left)+max(right)+8):
        for n, v in left.items():
            if D-8-n in right:
                solver.add(z3.Or(z3.Not(v), z3.Not(right[D-8-n])))
    if solver.check() == z3.unsat:
        return None
    model = solver.model()
    return [[x for x, v in menu.items() if z3.is_true(model.eval(v))] for menu in sets]


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('h', type=int)
    p.add_argument('j', type=int)
    p.add_argument('--cubic', action='store_true')
    p.add_argument('--tetrahedra', action='store_true')
    args = p.parse_args()
    print(json.dumps(probe(args.h, args.j, cubic=args.cubic, tetrahedra=args.tetrahedra)))
