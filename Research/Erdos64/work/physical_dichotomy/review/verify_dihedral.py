"""Replay literal physical circles over the given 40-vertex substrate, without cycle search."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import json


BASE = Path(__file__).resolve().parents[1]
S3 = tuple(permutations(range(3)))
ID = S3[0]


def after(q, p):
    return tuple(q[i] for i in p)


def inverse(p):
    return tuple(p.index(i) for i in range(3))


def conj(p, h):
    return after(h, after(p, inverse(h)))


def load(name):
    return json.loads((BASE / name).read_text())


def actual_routes():
    record = load("completion_results.json")[-1]["result"]
    T = defaultdict(set)
    for u, v in record["T"]:
        T[u].add(v)
        T[v].add(u)
        assert record["color"][u] != record["color"][v]
    k = record["shape"]["k"]
    assert k == 10
    branch = {v for v, ns in T.items() if len(ns) == 3}
    assert branch == set(range(20))
    routes = {}
    for u in branch:
        for first in T[u]:
            route = [u, first]
            while route[-1] not in branch:
                nxt, = T[route[-1]] - {route[-2]}
                route.append(nxt)
            assert (u, route[-1]) not in routes
            routes[u, route[-1]] = tuple(route)
    seed = record["shape"]["seed"]
    columns = []
    for i in range(k):
        j = (i + 1) % k
        col = (routes[i, k+i], routes[i, j], routes[k+i, k+j])
        assert [len(p)-1 for p in col] == seed[i % len(seed)]
        columns.append(col)
    assert sum(len(p)-1 for c in columns for p in c) == len(record["T"])
    return columns


def patch(columns, start, faces):
    # Local label order is upper/lower branch in successive columns.
    result = {}
    for i in range(faces + 1):
        rung, top, bottom = columns[(start+i) % len(columns)]
        for a, b, path, twist in [(2*i, 2*i+1, rung, None),
                                  (2*i, 2*i+2, top, None),
                                  (2*i+1, 2*i+3, bottom, i)]:
            if b < 2 * (faces+1):
                result[a, b] = path, twist
    return result


def check_s3(columns):
    recs = load("dihedral_full.json")["positive_windows"]
    assert len(recs) == 27
    covered = defaultdict(set)
    by_length = Counter()
    for rec in recs:
        j = rec["j"]
        word = tuple(S3[t] for t in rec["word"])
        links = patch(columns, j, len(word))
        # Replay all six conjugations of the voltages and sheet states.
        for h in S3:
            letters = tuple(conj(p, h) for p in word)
            assert all(p != ID for p in letters)
            steps = [(v, conj(S3[s], h)) for v, s in rec["path"]]
            assert steps[0] == steps[-1]
            physical = []
            for (v, s), (w, t) in zip(steps, steps[1:]):
                forward = v < w
                path, twist = links[min(v,w), max(v,w)]
                g = ID if twist is None else letters[twist]
                lower, higher = (s,t) if forward else (t,s)
                assert after(g, lower) == higher
                arc = [(p, lower) for p in path[:-1]] + [(path[-1], higher)]
                physical.extend((arc if forward else arc[::-1])[:-1])
            assert len(physical) == len(set(physical)) == rec["length"]
            assert rec["length"] in (16,32)
            covered[j, len(word)].add(letters)
        by_length[rec["length"]] += 1
    # Direct three-letter coverage. A prefix or suffix of two witnessed faces suffices.
    survivors = {}
    for j in range(5):
        survivors[j] = [w for w in product(S3[1:], repeat=3)
                        if w not in covered[j,3] and w[:2] not in covered[j,2]
                        and w[1:] not in covered[(j+1) % 5,2]]
    assert [len(survivors[j]) for j in range(5)] == [3,0,3,0,3]
    print(f"S3: {len(recs)} literal routes, {len(recs)*6} conjugate replays; "
          f"length counts {dict(sorted(by_length.items()))}; all 125 triples at column 1 covered.")


def check_cyclic3(columns):
    covered = defaultdict(set)
    windows = load("ternary_lift.json")["windows"]
    for rec in windows:
        j, word = rec["start"], tuple(rec["flux"])
        assert all(t in (1,2) for t in word)
        links = patch(columns, j, len(word))
        edges = set()
        names = {}
        for (a, b), (path, twist) in links.items():
            for s in range(3):
                end = (s + (0 if twist is None else word[twist])) % 3
                arc = [(v,s) for v in path[:-1]] + [(path[-1],end)]
                for u, v in zip(arc,arc[1:]):
                    edges.add(frozenset((u,v)))
                names[a//2,a%2,s] = arc[0]
                names[b//2,b%2,end] = arc[-1]
                typ = 2 if b == a+1 else 3 + a%2
                for t, v in enumerate(arc[1:-1],1):
                    names[a//2,typ,s,t] = v
        route = [names[tuple(x)] for x in rec["cycle"]]
        assert len(route) == len(set(route)) == 16
        assert all(frozenset((u,v)) in edges for u,v in zip(route, route[1:]+route[:1]))
        covered[j, len(word)].add(word)
    assert len(windows) == 12
    assert all(w in covered[1,3] or w[:2] in covered[1,2] or w[1:] in covered[2,2]
               for w in product((1,2),repeat=3))
    print("C3: 12 literal physical C16s; all eight triples at column 1 covered.")


def check_abelian(columns):
    nodes = load("abelian_window.json")["nodes"].values()
    links = patch(columns,1,3)
    cases = []
    for node in nodes:
        if "walk" not in node:
            continue
        rel = node["rel"]
        # Coordinates x,y,z for the three positive bottom rails. In the final
        # two cases eliminate z by z = sign*x, a valid substitution in any group.
        sign = None if not rel else -rel[0][2]
        assert not rel or rel == [[1,0,-sign]] and sign in (-1,1)
        cases.append(sign)
        generators = [(1,0,0),(0,1,0),(0,0,1) if sign is None else (sign,0,0)]
        sheet = (0,0,0)
        visits = defaultdict(list)
        walk = node["walk"]
        assert walk[0] == walk[-1]
        length = 0
        for a,b in zip(walk,walk[1:]):
            path, twist = links[min(a,b),max(a,b)]
            delta = (0,0,0) if twist is None else generators[twist]
            direct = a < b
            end = tuple(s+(d if direct else -d) for s,d in zip(sheet,delta))
            low, high = (sheet,end) if direct else (end,sheet)
            arc = [(v,low) for v in path[:-1]] + [(path[-1],high)]
            for v, coords in (arc if direct else arc[::-1])[:-1]:
                visits[v].append(coords)
                length += 1
            sheet = end
        assert sheet == (0,0,0) and length == node["length"]
        allowed = {(1,0,0)} if sign is not None else {(1,0,0),(0,0,1),(1,0,1),(1,0,-1)}
        differences = set()
        for states in visits.values():
            for s,t in combinations(states,2):
                d = tuple(a-b for a,b in zip(s,t))
                differences.add(max(d, tuple(-x for x in d)))
        assert differences <= allowed
        assert length == (32 if sign is None else 16)
    assert sorted(node["length"] for node in nodes if "walk" in node) == [16,16,32]
    assert len(cases) == 3 and set(cases) == {None,1,-1}
    print("Abelian: three literal walks close; every repeated physical vertex has the claimed nonzero difference.")


if __name__ == "__main__":
    columns = actual_routes()
    check_s3(columns)
    check_cyclic3(columns)
    check_abelian(columns)
