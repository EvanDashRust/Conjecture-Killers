"""Replay the H7B extension using literal paths and independent winding-word geometry."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import sys

from verify_odd_winding import (E7, E15, allowed, anchored, local_power, paths,
                                signatures, usable)

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "parity"))
from verify_h15_certificate import verify_states

B = ((0,3), (0,6), (1,4), (1,6), (2,5), (2,6), (3,4), (3,5), (4,5))
B_EDGES = tuple(e for e in B if 6 not in e)
GRAPHS = {"A7": (E7, E7), "B7": (B, B_EDGES), "H15": (E15, ((5,6),))}


def local_rigidity():
    data = json.loads((ROOT / "parity/nilpotent_B7_dyadic.json").read_text())
    chords = list(map(tuple, data["chords"]))
    tree = tuple(e for e in B if e not in chords)
    assert len(tree) == 6 and all(list(paths(tree, 0, i)) for i in range(7))
    rows = []
    for cert in data["certificates"]:
        arms = cert["paths"]
        assert cert["kind"] == "theta" and len(arms) == 3
        assert len({p[0] for p in arms}) == len({p[-1] for p in arms}) == 1
        assert sum(len(p)-1 for p in arms) == 8
        coord = []
        for arm in arms:
            assert len(arm) == len(set(arm)) and len(arm) >= 2
            hops = list(zip(arm, arm[1:]))
            assert all(tuple(sorted(z)) in B for z in hops)
            coord.append([hops.count(e)-hops.count(e[::-1]) for e in chords])
        for a,b in combinations(arms, 2):
            assert set(a[1:-1]).isdisjoint(b[1:-1])
            assert not (len(a) == len(b) == 2 and a == b)
        x, y = [[a-b for a,b in zip(row, coord[0])] for row in coord[1:]]
        row = [x[i]*y[j]-x[j]*y[i] for i,j in combinations(range(3), 2)]
        assert row == cert["wedge"]
        rows.append(row)
    assert rows == [[1,0,0], [-1,1,0], [1,0,-1]]
    # e0 = row0, e1 = row0+row1, e2 = row0-row2.
    for i, coeffs in enumerate(((1,0,0), (1,1,0), (1,0,-1))):
        assert [sum(a*row[j] for a,row in zip(coeffs, rows)) for j in range(3)] == [
            int(j == i) for j in range(3)]
    certificate = json.loads((ROOT / "constructions/b7_abelian_kernel/b7_checked_combinations.json").read_text())
    adj = [set() for _ in range(7)]
    for u,v in B:
        adj[u].add(v)
        adj[v].add(u)
    assert verify_states(certificate, adj, B[6:]) == {"leaf":7, 8:1, 16:4}
    assert {tuple(s["edge"]) for s in certificate["states"] if "edge" in s} == set(B_EDGES)
    for e in (None, *B_EDGES):
        F = tuple(f for f in B if f != e)
        turns = [sorted({len(p) for p in paths(F, i, j)}) for i,j in combinations(range(3), 2)]
        scores = [r[-1]-2*r[0] for r in turns]
        assert all(b-a <= 3 for r in turns for a,b in zip(r,r[1:]))
        assert min(scores) >= -1
        assert sum(scores) == (3 if e is None else 1 if e[0] < 3 else 2)
    print("Three literal charge-eight theta rows span Z^3; abelian certificate and all port-turn scores verified.")


def add(*sets):
    return {sum(t) for t in product(*sets)}


def power(values):
    return any(v >= 4 and v & (v-1) == 0 for v in values)


def endpoint_types():
    out = defaultdict(list)
    for name, (E, edges) in GRAPHS.items():
        for e, s in product(edges, range(3)):
            F = tuple(f for f in E if e != f)
            cs = list(paths(F, *e))
            W = frozenset(map(len, cs))
            R = frozenset((len(c), len(p)-1) for c in cs for p in anchored(E, c, s))
            T = frozenset(add(*({len(p)-1 for p in paths(F,s,t)} for t in e)))
            out[(W,R,T)].append((name, *e, s))
    return out


def conjugate_test(A, B, r, s):
    _, rooted, _ = A
    W, _, T = B
    at = {c+2*h for c,h in rooted}
    mid = range(1+4*r+2*s, 2+7*r+7*s)
    for extra in ({0}, W):
        connector = add(mid, mid, {t+1 for t in T}, extra)
        if power(add(at, at, {2*i for i in connector})):
            return True
    return False


def check():
    local_rigidity()
    full = endpoint_types()
    # These physical pairs uniquely determine the entire possible failure sets,
    # up to the order in which the two endpoint types are visited.
    Bs = frozenset({("B7", i, i+3, i) for i in range(3)})
    A1 = frozenset({("A7", 0, 5, 0), ("A7", 0, 6, 0), ("A7", 3, 4, 0)})
    A2 = frozenset({("A7", 1, 3, 1), ("A7", 1, 5, 1), ("A7", 2, 4, 2), ("A7", 2, 6, 2)})
    nc = set()
    for A,B in combinations_with_replacement(full,2):
        for r in range(4):
            for s in range(r+1):
                if not (conjugate_test(A,B,r,s) or conjugate_test(B,A,r,s)):
                    nc.add((frozenset((frozenset(full[A]), frozenset(full[B]))),r,s))
    assert nc == {(frozenset((A1,Bs)),0,0), (frozenset((Bs,)),0,0), (frozenset((Bs,)),3,0)}
    types = defaultdict(list)
    for (w, rooted, _), cases in full.items():
        types[w,rooted].extend(cases)
    models = signatures()
    options = [(usable(Z),m,n) for Z,m,n in models]
    bad = set()
    hist = Counter()
    for (u,a),(v,b) in combinations_with_replacement(types,2):
        viable = {moves for moves,m,n in options if not local_power(u,m) and not local_power(v,n)}
        for r in range(4):
            for s in range(r+1):
                allowed_moves = allowed(a,b,r,s)
                if any(allowed_moves.isdisjoint(moves) for moves in viable):
                    bad.add((frozenset((frozenset(types[u,a]),frozenset(types[v,b]))),r,s))
                hist[r+1] += len(viable)
    assert bad == {(frozenset((A2,Bs)),0,0)}
    print(f"{len(full)} noncommuting types, {len(types)} commuting types, {len(models)} odd signatures, "
          f"{dict(hist)} compressed commuting comparisons; all exception sets verified.")


if __name__ == "__main__":
    assert __debug__
    check()
