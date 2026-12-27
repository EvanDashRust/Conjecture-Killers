"""Finite replay for the routes and local costs in SecondWitness.md.

All sites have their physical cubic neighbors plus the required high stubs.
Apart from o and u the high stubs here get separate names. Identifying
some of the remaining stubs outside a given path is immaterial, since
coincident ends on any single proposed path would be a forbidden cycle.
"""
from collections import defaultdict
from itertools import combinations


def rail(letter, size):
    return [f"{letter}{i+1}" for i in range(size)]


clean = "c0 c1 c2 c3".split()


def graph(s, other=3):
    g = defaultdict(set)

    def edges(*ls):
        for a, b in zip(ls, ls[1:]):
            g[a].add(b)
            g[b].add(a)

    edges("o", *clean, "o")
    if s == 0:
        edges(*rail("d", 5))
        edges("d2", "o", "d3")
    else:
        edges("b", "a", "z", "w", "A", "B")
        edges("z", *rail("x", s))
        edges("w", *rail("y", other))
        edges("x1", "o", "y1")
    return g


def check_path(g, path, n):
    assert len(path) == len(set(path)) == n
    assert all(b in g[a] for a, b in zip(path, path[1:])), path


def check_interiors(g, *labels):
    """Each label lists the possible routes, as strings."""
    used = set()
    for label in labels:
        sites = set()
        for route in label:
            seq = route.split()
            check_path(g, seq, 7)
            assert not used.intersection(seq)
            sites.update(seq)
        used.update(sites)


def conflicts(g):
    out = set()

    def dfs(seq):
        if len(seq) in (3, 7):
            out.add(frozenset([seq[0], seq[-1]]))
        if len(seq) < 7:
            for v in g[seq[-1]]:
                if v not in seq:
                    dfs(seq+[v])

    for v in g:
        dfs([v])
    return out


def quartet(g, contacts):
    # The terminals correspond to u, P, C', S in the proof.
    assert {"c0", "a", "x3", "x4"} <= contacts
    coords = {v: "u" for v in contacts}
    assert all(v not in coords for v in ("b", "c1", "y3"))
    coords.update({"b": "P", "c1": "C", "y3": "S"})
    pairs = ("c0 o y1 w z a b", "c1 c0 o x1 z a b", "x3 x2 x1 o c3 c2 c1",
             "c1 c2 c3 o y1 y2 y3", "a z x1 o y1 y2 y3", "b a z w y1 y2 y3")
    check_interiors(g, pairs)
    pairset = {frozenset([coords[p.split()[i]] for i in (0, -1)]) for p in pairs}
    assert pairset == set(map(frozenset, combinations("uPCS", 2)))
    match = [pairs[3], "b a z x1 x2 x3 x4"]
    check_interiors(g, [match[0]], [match[1]])
    assert {coords[p.split()[i]] for i in (0, -1) for p in match} == set("uPCS")


def test_case(g, s, sites, degree2):
    # Orient the clean path with c0 at u when one of the two ends meets u.
    contacts = set(sites)
    r_e = len((contacts & degree2) - set(clean))
    K = 2 if s == 0 else s//3 + 2
    charged = int(not s)
    delete_owner = False
    routes = []
    if s == 0:
        assert contacts == {"c0", "d5"}
        routes = ["c1 c2 c3"]
        delete_owner = True
    elif "c0" not in contacts:
        assert contacts <= {"c1", "c2", "x2", "y2", "x5", "x6"}
        routes = ["c0 o c3"]
        delete_owner = True
        if s == 6:
            routes.append("x4 x5 x6")
    else:
        assert contacts <= {"c0", "c1", "a", "A", "x3", "y3", "x4", "x6"}
        routes = ["c0 c1 c2" if "c1" in contacts else "c1 c2 c3", "y1 y2 y3"]
        if "c1" in contacts:
            assert contacts == {"c0", "c1", "x6"}
        if s == 3:
            assert not {"x3", "y3"} <= contacts
            routes.append("x1 x2 x3")
        elif "c1" in contacts:
            routes.extend(["x1 x2 x3", "x4 x5 x6"])
        elif "x6" in contacts:
            assert "x4" not in contacts
            routes.append("x2 x3 x4")
            if "a" not in contacts:
                routes.append("x1 z a")
            if len(contacts) > 2:
                routes.append("c0 u x6")
        elif "y3" in contacts:
            assert not {"a", "x3"} & contacts
            routes.extend(["x1 z a", "x3 x4 x5"])
        elif {"x3", "x4"} <= contacts:
            if "a" in contacts:
                quartet(g, contacts)
                return "quartet"
            routes.append("x1 z a")
        else:
            if "x3" not in contacts:
                routes.append("x1 x2 x3")
            if "x4" not in contacts:
                routes.append("x4 x5 x6")

    # Verify each three-vertex interior and outer-site availability.
    G = {v: set(ns) for v, ns in g.items()}
    G["u"] = contacts
    for v in contacts:
        G[v].add("u")
    used = set()
    for route in routes:
        p = route.split()
        check_path(G, p, 3)
        assert not used.intersection(p)
        used.update(p)
        if "o" in p:
            assert delete_owner
        if "u" in p:
            assert len(contacts) > 2
        for v in (p[0], p[2]):
            fresh = 3-len(G[v])
            assert fresh >= 0
            assert fresh or ("o" in G[v] and not delete_owner)
    r_f = K-len(routes)-2*delete_owner+charged
    assert r_e+r_f <= 1, (s, contacts, r_e, r_f)
    return "ordinary"


def run(s):
    g = graph(s)
    candidates = sorted(v for v in g if v != "o" and len(g[v]) < 3)
    degree2 = {v for v in g if v != "o" and len(g[v]-{"o"}) == 1}
    bad = conflicts(g)
    results = {"ordinary": 0, "quartet": 0}
    for count in range(2, len(candidates)+1):
        for sites in combinations(candidates, count):
            if not (set(sites) & set(clean)) or not (set(sites) - set(clean)):
                continue
            if "c3" in sites:  # reflect in the clean path
                continue
            if any(frozenset(pair) in bad for pair in combinations(sites, 2)):
                continue
            outcome = test_case(g, s, sites, degree2)
            results[outcome] += 1
    print("case", s, results)


if __name__ == "__main__":
    check_interiors(graph(9), ["c0 c1 c2 c3 o x1 x2"], ["b a z w y1 y2 y3"],
                    ["x3 x4 x5 x6 x7 x8 x9"])
    check_interiors(graph(6, 6), ["a z x1 x2 x3 x4 x5"],
                    ["c2 c3 o y1 w A B", "c2 c3 o y1 y2 y3 y4", "B A w y1 y2 y3 y4"])
    for size in (0, 3, 6):
        run(size)
