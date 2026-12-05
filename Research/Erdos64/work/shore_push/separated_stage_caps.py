"""Test two distinct raw donor substitutions at a spatially isolated stage."""
import argparse
from itertools import product
import z3

from critical_fork_caps import templates


def test(scale, order):
    lengths = range(scale + 1, 2*scale + 4)
    powers = [2**j for j in range(2, (4*scale+order+20).bit_length())]
    menus = [{v: z3.Bool(f'm{i}_{v}') for v in lengths} for i in range(2)]
    solver = z3.Solver()
    singles, pairs = {}, {}

    def single(i, q):
        if (i, q) not in singles:
            singles[i, q] = z3.Or([menus[i][d-q] for d in powers if d-q in lengths])
        return singles[i, q]

    def pair(q):
        if q not in pairs:
            pairs[q] = z3.Or([z3.And(menus[0][a], menus[1][d-q-a])
                              for a, d in product(lengths, powers) if d-q-a in lengths])
        return pairs[q]

    for i in range(2):
        for a in (scale+1, 2*scale-2, 2*scale, 2*scale+2, 2*scale+3):
            solver.add(menus[i][a])
        for shifts in ((-2,), (-1,), (0,), (1, 2), (3, 4, 5, 6)):
            solver.add(z3.Or([single(i, q) for q in shifts]))
    solver.add(z3.Not(pair(1)))
    named = {}
    for menu, source in templates(order):
        a, b, ab = menu
        clause = z3.Or([single(0, q) for q in a] + [single(1, q) for q in b]
                       + [pair(q) for q in ab])
        name = f't{len(named)}'
        solver.assert_and_track(clause, name)
        named[name] = (menu, source)
    res = solver.check()
    print('scale', scale, 'maximum cubic template order', order, 'distinct clauses', len(named), res)
    if res == z3.unsat:
        for i in solver.unsat_core():
            print(named[str(i)])
    elif res == z3.sat:
        model = solver.model()
        print([[v for v in lengths if z3.is_true(model.eval(m[v]))] for m in menus])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--scale', type=int, default=32)
    parser.add_argument('--order', type=int, default=8)
    args = parser.parse_args()
    test(args.scale, args.order)
