"""Tiny numerical projection and preliminary support checks.

The constant-width projection forgets all (F) data and most gauge tests.
Its depth is not a bound for actual physical poles.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import networkx as nx
import z3


counts = Counter()


def support_test():
    for g in nx.graph_atlas_g():
        if not g or not nx.is_connected(g):
            continue
        support = None
        for n in range(3, len(g)+1):
            for subset in combinations(g, n):
                h = g.subgraph(subset)
                if min(dict(h.degree).values()) >= 2 and sum(h.degree(v) == 2 for v in h) <= 2:
                    support = h
                    break
            if support is not None:
                break
        if support is None:
            continue
        h = support
        bad = {v for v in h if h.degree(v) == 2}
        if len(bad) != 2:
            continue
        assert nx.is_connected(h)
        counts["two_defect_supports"] += 1
        for n in range(1, len(h)-2):
            for subset in combinations(set(h)-bad, n):
                boundary = set().union(*(set(h[x]) for x in subset))-set(subset)
                assert len(boundary) >= 3
                counts["support_cuts"] += 1


def arithmetic():
    for c in [1, 2, 10**8, 10**100]:
        for e in [0, 1, 50, 10**4]:
            L = 10**4*(c+1)+1
            m = L*(1+e)+1
            lower, upper = m-c*(1+e), 2*m+(c+1)*(1+e)
            assert lower > 0 and F(upper, lower) < F(201, 100)
            for t in [100*lower, 1000*lower+1, 10**9*lower]:
                k = F(37*t, 10*lower).__ceil__()
                assert 10*k*lower >= 37*t and 2*k*upper <= 15*t
                counts["rounded_auxiliary_gauges"] += 1


def small_stationary_projection(depth, width=3):
    # G0={1}. Repetitions supply offsets 1 through depth. A single
    # closure cost per node weakens the full closure requirements.
    s = z3.Solver()
    internal = range(1, 1 << depth)
    vertices = range(1, 2 << depth)
    win = range(-depth, depth+1)
    R = {(i, p, r): z3.Bool(f'r_{i}_{p}_{r}') for i in vertices
         for p in range(2) for r in win}
    unit = {}
    spent = {1: z3.IntVal(0)}
    options = []
    for mask in range(1, 1 << width):
        a = [k+1 for k in range(width) if mask >> k & 1]
        e = a[-1]-2*a[0]+2
        if e >= 0:
            options.append((a, e, any(x+1 in a for x in a)))
    for i in vertices:
        for r in range(1, depth+1):
            s.add(z3.Or(R[i, 0, r], R[i, 1, r]))
        if i not in internal:
            continue
        if width <= depth:
            for p in range(2):
                s.add(z3.Or([R[i, p, r] for r in range(-width, width+1)]))
        closure = z3.Int(f'c_{i}')
        s.add(0 <= closure, closure <= width)
        for l in win:
            for r in win:
                if 0 <= l+r <= width:
                    for p in range(2):
                        s.add(z3.Or(closure != l+r, z3.Not(R[2*i,p,l]),
                                    z3.Not(R[2*i+1,p,r])))
        for v in [2*i, 2*i+1]:
            tag = z3.Int(f'm_{v}')
            s.add(0 <= tag, tag < len(options))
            spent[v] = spent[i]+z3.Sum([z3.If(tag == j, e, 0) for j, (_, e, _) in enumerate(options)])
            s.add(spent[v] <= 2*(v.bit_length()-1)+2)
            unit[v] = z3.Or([tag == j for j, (_, _, ok) in enumerate(options) if ok])
            for a in range(1, width+1):
                used = z3.Or([tag == j for j, (m, _, _) in enumerate(options) if a in m])
                for p in range(2):
                    for r in win:
                        if r-a in win:
                            s.add(z3.Implies(z3.And(used,R[v,p,r]), R[i,p,r-a]))
    for i in internal:
        if 8*i+7 in vertices:
            s.add(z3.Or([unit[v] for k in (2,4,8) for v in range(k*i,k*(i+1))]))
    return str(s.check())


if __name__ == "__main__":
    assert __debug__
    support_test()
    arithmetic()
    for key, value in sorted(counts.items()):
        print(key, value)
    for j in range(1, 6):
        result = small_stationary_projection(j)
        assert result == ("sat" if j < 5 else "unsat")
        print("synthetic width 3 depth", j, result)
        if result == "unsat":
            break
    print("PASS. Restricted numerical checks only. No physical cutoff inferred.")
