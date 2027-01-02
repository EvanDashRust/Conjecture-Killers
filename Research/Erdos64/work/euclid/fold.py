"""Exact Pass 867 search on an explicit open test. No assumption of minimality.

Input is JSON {"labels": k, "vertices": n, "edges": [[u,v],...]}.
Use distinct integer physical sites 0..n-1, with labels 0..k-1.
Boundary-only edges are ignored. An input with an old dyadic is rejected.
An UNSAT answer means no legal fold in this test, not a graph exclusion.
"""
from dataclasses import dataclass
from itertools import combinations, product
import argparse
import json
from pathlib import Path

from pysat.card import CardEnc
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver


def powcycle(p):
    return p >= 4 and not p & (p - 1)


def bits(mask):
    while mask:
        x = mask & -mask
        yield x.bit_length() - 1
        mask ^= x


def edge(g, i, j):
    assert i != j and 0 <= i < len(g) and 0 <= j < len(g)
    g[i] |= 1 << j
    g[j] |= 1 << i


def graph(n, edges):
    a = [0] * n
    for i, j in edges:
        assert not (a[i] >> j & 1), "edge duplicated"
        edge(a, i, j)
    return tuple(a)


def edges(g):
    return [(i, j) for i, m in enumerate(g) for j in bits(m) if j > i]


def components(g, mask):
    while mask:
        todo = mask & -mask
        c = 0
        while todo:
            a = todo & -todo
            todo ^= a
            c |= a
            todo |= g[a.bit_length() - 1] & mask & ~c
        yield c
        mask ^= c


def cycle(g, active=None):
    """Independent DFS, return one actual dyadic simple cycle if present."""
    active = (1 << len(g)) - 1 if active is None else active

    def walk(s, p, avail):
        u = p[-1]
        if powcycle(len(p)) and g[u] >> s & 1:
            return p
        for v in bits(g[u] & avail):
            hit = walk(s, p + (v,), avail ^ (1 << v))
            if hit:
                return hit
        return None

    for s in bits(active):
        active ^= 1 << s
        hit = walk(s, (s,), active)
        if hit:
            return hit
    return None


@dataclass(frozen=True)
class PathRecord:
    child: int
    path: tuple
    inside: int

    @property
    def price(self):
        return len(self.path) - 1

    @property
    def pair(self):
        return self.path[0], self.path[-1]


def proper(g, k, parts):
    """Every simple, distinct-label path with nonempty ordinary interior."""
    for child, part in enumerate(parts):
        for a in range(k):
            def walk(p, seen):
                v = p[-1]
                for b in bits(g[v] & ((1 << k) - 1)):
                    if b > a:
                        yield PathRecord(child, p + (b,), seen)
                for w in bits(g[v] & part & ~seen):
                    yield from walk(p + (w,), seen | (1 << w))
            for v in bits(g[a] & part):
                yield from walk((a, v), 1 << v)


@dataclass(frozen=True)
class Rule:
    kind: str
    paths: tuple

    @property
    def children(self):
        return sum(1 << i for i in {p.child for p in self.paths})

    @property
    def labels(self):
        return set(x for p in self.paths for x in p.pair)

    def fails(self, color):
        diffs = [color[p.pair[0]] != color[p.pair[1]] for p in self.paths]
        return all(diffs) if self.kind == "sum" else not diffs[0]

    def data(self):
        return {"kind": self.kind, "paths": [list(p.path) for p in self.paths]}


def rules(paths):
    """Deduplicate Boolean clauses only after finding a physical witness."""
    seen = set()
    by_price = {}
    for p in paths:
        if p.price == 2 or powcycle(p.price):
            key = (p.child, p.pair, p.price == 2)
            if key not in seen:
                seen.add(key)
                yield Rule("conflict" if p.price == 2 else "power", (p,))
        d = 4
        while d <= 2 * p.price:
            for q in by_price.get(d - p.price, ()):
                if p.inside & q.inside:
                    continue
                key = tuple(sorted(((p.child, p.pair), (q.child, q.pair))))
                if key not in seen:
                    seen.add(key)
                    yield Rule("sum", (p, q))
            d *= 2
        by_price.setdefault(p.price, []).append(p)


class Test:
    def __init__(self, g, k, validate=True):
        self.k = k
        self.g = tuple(m & ~((1 << k) - 1) if i < k else m for i, m in enumerate(g))
        assert 0 < k < len(g)
        if validate:
            hit = cycle(self.g)
            if hit:
                raise ValueError(f"already dyadic {hit}")
        self.parts = tuple(components(self.g, ((1 << len(g)) - 1) ^ ((1 << k) - 1)))
        self.contacts = tuple(sum(1 << x for x in range(k) if self.g[x] & part)
                              for part in self.parts)
        self.paths = tuple(sorted(proper(self.g, k, self.parts), key=lambda p: p.price))
        self.rules = tuple(rules(self.paths))

    def labels(self, family):
        z = 0
        for i in bits(family):
            z |= self.contacts[i]
        return z

    def active_rules(self, family):
        return [r for r in self.rules if r.children & ~family == 0]

    def quotient(self, family, color):
        """Construct the actual quotient. Reject collisions before simplification."""
        mask = sum(self.parts[i] for i in bits(family))
        osites = list(bits(mask))
        numbering = {x: j + 2 for j, x in enumerate(osites)}
        out = [0] * (len(osites) + 2)
        for v in osites:
            i = numbering[v]
            for x in bits(self.g[v]):
                if x >= self.k and x < v:
                    continue
                j = color[x] if x < self.k else numbering[x]
                if out[i] >> j & 1:
                    return None
                edge(out, i, j)
        for v in osites:
            assert out[numbering[v]].bit_count() == self.g[v].bit_count()
        return tuple(out)

    def cnf(self, family=None, maximum=None):
        pool = IDPool()
        clauses = CNF()
        s = [pool.id(("select", j)) for j in range(len(self.parts))]
        b = [pool.id(("black", x)) for x in range(self.k)]
        w = [pool.id(("white", x)) for x in range(self.k)]
        for x in range(self.k):
            live = [s[j] for j, m in enumerate(self.contacts) if m >> x & 1]
            clauses.extend([[-b[x]] + live, [-w[x]] + live, [-b[x], -w[x]]])
            for j in live:
                clauses.append([-j, b[x], w[x]])
        if family is not None:
            clauses.extend([[v if family >> i & 1 else -v] for i, v in enumerate(s)])
        if maximum is not None and len(s) > maximum:
            clauses.extend(CardEnc.atmost(s, maximum, vpool=pool))
        for group in (b, w):
            if self.k < 3:
                clauses.append([])
            else:
                clauses.extend(CardEnc.atleast(group, 3, vpool=pool))
        for r in self.rules:
            guard = [-s[j] for j in bits(r.children)]
            if r.kind == "sum":
                for flips in product((False, True), repeat=2):
                    clause = guard.copy()
                    for p, flip in zip(r.paths, flips):
                        x, y = p.pair[::(-1 if flip else 1)]
                        clause.extend([-b[x], -w[y]])
                    clauses.append(clause)
            else:
                x, y = r.paths[0].pair
                clauses.extend([guard + [-b[x], -b[y]], guard + [-w[x], -w[y]]])
        mapping = {str(v): list(pool.obj(v)) for v in s + b + w}
        return clauses, s, b, mapping

    def solve(self, family=None, maximum=None, save=None):
        cnf, s, b, mapping = self.cnf(family, maximum)
        if save:
            Path(str(save) + ".cnf").write_text(cnf.to_dimacs().rstrip() + "\n", newline="\n")
            Path(str(save) + ".map.json").write_text(json.dumps(mapping, indent=2) + "\n", newline="\n")
        with Solver(name="g4", bootstrap_with=cnf, with_proof=bool(save)) as oracle:
            if not oracle.solve():
                if save:
                    proof = oracle.get_proof()
                    Path(str(save) + ".drat").write_text("".join(p + "\n" for p in proof), newline="\n")
                return None
            model = set(oracle.get_model())
        choice = sum(1 << i for i, v in enumerate(s) if v in model)
        color = {x: int(b[x] in model) for x in bits(self.labels(choice))}
        assert min(list(color.values()).count(c) for c in (0, 1)) >= 3
        folded = self.quotient(choice, color)
        assert folded and cycle(folded) is None
        return {"family": list(bits(choice)), "color": color, "edges": edges(folded),
                "degrees": [m.bit_count() for m in folded]}

    def minimal_core(self, family):
        """Deletion-minimal path-rule core relative to the quota. Brute force."""
        used = list(bits(self.labels(family)))
        assert len(used) >= 6
        colors = []
        for n in range(3, len(used) - 2):
            for others in combinations(used[1:], n - 1):
                colors.append({x: int(x in others or x == used[0]) for x in used})
        active = self.active_rules(family)
        rejected = [sum(1 << i for i, c in enumerate(colors) if r.fails(c)) for r in active]
        full = (1 << len(colors)) - 1
        keep = list(range(len(active)))

        def covers(indices):
            seen = 0
            for j in indices:
                seen |= rejected[j]
            return seen == full

        if not covers(keep):
            return None
        for i in reversed(range(len(active))):
            sub = [j for j in keep if i != j]
            if covers(sub):
                keep = sub
        assert covers(keep)
        assert all(not covers([j for j in keep if i != j]) for i in keep)
        return [active[j].data() for j in keep]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("instance")
    p.add_argument("--family", type=int, help="bitmask in least-ordinary-site order")
    p.add_argument("--save", help="file prefix for DIMACS, variable map and UNSAT proof")
    args = p.parse_args()
    data = json.loads(Path(args.instance).read_text())
    test = Test(graph(data["vertices"], data["edges"]), data["labels"])
    result = test.solve(family=args.family, save=args.save)
    print(json.dumps({"sat": result is not None, "model": result}, sort_keys=True))
    if result is None and args.family is not None and test.labels(args.family).bit_count() >= 6:
        print(json.dumps(test.minimal_core(args.family), sort_keys=True))
