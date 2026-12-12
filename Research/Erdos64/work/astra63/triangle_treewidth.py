"""Treewidth-five triangle-free closure. No third-party modules required.

Run with Python 3.10+ and no arguments. The optional width-six trial
has a state budget and makes no assertion on reaching the budget.
"""
from argparse import ArgumentParser
from collections import defaultdict
from functools import cache
from itertools import combinations, permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "outputs"))
from VerifyTreewidthFour import Profiles


def matchings(ends):
    if not ends:
        yield ()
        return
    for j in range(1, len(ends)):
        for rest in matchings(ends[1:j] + ends[j + 1:]):
            yield ((ends[0], ends[j]),) + rest


class Row(dict):
    """Compute one relabeling or one table of matching unions lazily."""

    def __init__(self, lookup):
        self.lookup = lookup

    def __missing__(self, key):
        self[key] = result = self.lookup(key)
        return result

    def get(self, key):
        return self[key]


class TriangleProfiles(Profiles):
    def __init__(self, width, limit, girth):
        n = self.n = width + 1
        self.limit, self.mask, self.cubic = limit, (2 << limit) - 1, False
        powers = {n for n in (4, 8, 16, 32) if n <= limit}
        self.targets = tuple(sorted(set(range(3, girth)) | powers))
        self.ident = tuple(range(n))
        self.perms = tuple(permutations(self.ident))
        self.shapes = []
        for k in range(2, n + 1, 2):
            for ends in combinations(self.ident, k):
                free = [v for v in self.ident if v not in ends]
                for pairs in matchings(ends):
                    for count in range(len(free) + 1):
                        for inner in combinations(free, count):
                            self.shapes.append((pairs, sum(1 << v for v in inner)))
        self.ids = {shape: i for i, shape in enumerate(self.shapes)}
        self.moves = {}
        for p in self.perms:
            inv = tuple(p.index(x) for x in self.ident)
            self.moves[p] = Row(lambda i, inv=inv: self.relabel(i, inv))
        self.proj = [[None if any(x in edge for edge in pairs)
                      else self.ids[pairs, mask & ~(1 << x)]
                      for pairs, mask in self.shapes] for x in self.ident]

        # A cycle requires identical endpoint sets. The inherited union
        # routine checks internal vertices and tests for exactly one cycle.
        same = defaultdict(list)
        for i, (pairs, mask) in enumerate(self.shapes):
            same[tuple(sorted(x for edge in pairs for x in edge))].append(i)
        self.closes = {}
        for group in same.values():
            for i in group:
                self.closes[i] = [j for j in group
                                  if self.union(self.shapes[i], self.shapes[j]) == "cycle"]
        self.combine = [Row(lambda j, a=a: self.ids.get(self.union(a, self.shapes[j])))
                        for a in self.shapes]

    def relabel(self, i, inv):
        pairs, mask = self.shapes[i]
        edges = tuple(sorted(tuple(sorted((inv[a], inv[b]))) for a, b in pairs))
        inner = sum(1 << inv[v] for v in self.ident if mask >> v & 1)
        return self.ids[edges, inner]

    def canon(self, ds, fs):
        # Refine degrees by the multiset of incident one-path masks.
        # Permute each remaining tie class. Isolates are interchangeable.
        colors = defaultdict(list)
        for u, d in enumerate(ds):
            incident = tuple(sorted(fs.get(self.ids[((min(u,v), max(u,v)),), 0], 0)
                                    for v in self.ident if v != u))
            colors[d, incident].append(u)
        groups = [permutations(group) if d else (tuple(group),)
                  for (d, _), group in sorted(colors.items())]
        orders = (sum(groups, ()) for groups in product(*groups))
        data = min(tuple(sorted((self.moves[p][i], v) for i, v in fs.items()))
                   for p in orders)
        return tuple(sorted(ds)), data

    @cache
    def variants(self, state):
        # Adjacent transpositions generate every possible placement.
        swaps = [self.ident[:i] + (i + 1, i) + self.ident[i + 2:]
                 for i in range(self.n - 1)]
        seen, todo = {state}, [state]
        while todo:
            ds, fs = todo.pop()
            for p in swaps:
                data = tuple(sorted((self.moves[p][i], m) for i, m in fs))
                variant = tuple(ds[v] for v in p), data
                if variant not in seen:
                    seen.add(variant)
                    todo.append(variant)
        return [(self.codes(s)[0], s) for s in sorted(seen)]


def verify(width, limit, girth, budget):
    p = TriangleProfiles(width, limit, girth)
    empty = ((0,) * p.n, ())
    ids, states = {empty: 0}, [empty]
    factors = {}
    derivations = defaultdict(set)
    joins = valid = 0

    def add(state, parents):
        if state not in ids:
            if budget and len(states) >= budget:
                raise SystemExit(f"UNRESOLVED at {budget} states")
            ids[state] = len(states)
            states.append(state)
        derivations[ids[state]].add(parents)

    def combine(i, f):
        nonlocal joins, valid
        joins += 1
        blocked = p.codes(states[i])[1]
        for present, variant in p.variants(states[f]):
            if not blocked & present:
                valid += 1
                add(p.canon(*p.join(states[i], variant)), (i, f))

    # Every state is visited once. A newly discovered factor is also
    # tested against every already processed nonempty state.
    for i, state in enumerate(states):
        if i and all(d in (0, 3) for d in state[0]):
            raise SystemExit(f"ACCEPTING at state {i}")
        for new in p.factors(state):
            add(new, (i,))
            f = ids[new]
            if f not in factors:
                factors[f] = None
                for old in range(1, i):
                    combine(old, f)
        if i:
            for f in factors:
                combine(i, f)
    assert joins == (len(states) - 1) * len(factors)
    print("CLOSED", "width", width, "excluded", p.targets,
          "shapes", len(p.shapes), "states", len(states),
          "factors", len(factors), "joins", joins, "legal placements", valid)

    if width == 5 and girth == 4 and limit == 16:
        tests = 0
        for ds, rows in states[1:]:
            # -1 permits no internal bag vertex, otherwise exclude this endpoint too.
            for x in range(-1, p.n):
                allowed = 0
                for i, lengths in rows:
                    pairs, inside = p.shapes[i]
                    if (len(pairs) == 1 and x not in pairs[0]
                            and not (inside & ~allowed)
                            and any(lengths & (1 << d) for d in (2, 4))):
                        break
                else:
                    raise ValueError(("no private power link", ds, x))
                tests += 1
        print("private power links", tests)

    active = set()

    @cache
    def interior(i):
        if i in active:
            raise ValueError("cyclic derivation, no order bound certified")
        active.add(i)
        value = max((sum(interior(j) for j in parents) + (len(parents) == 1)
                     for parents in derivations[i]), default=0)
        active.remove(i)
        return value

    maxima = defaultdict(int)
    for i, (degrees, _) in enumerate(states):
        used = sum(d > 0 for d in degrees)
        maxima[used] = max(maxima[used], used + interior(i))
    print("maximum order by positive-degree boundary size", sorted(maxima.items()))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, choices=(4, 5, 6), default=5)
    parser.add_argument("--limit", type=int, choices=(8, 16, 32), default=16)
    parser.add_argument("--girth", type=int, choices=(4, 5, 6, 7, 8), default=4)
    parser.add_argument("--budget", type=int, default=160)
    args = parser.parse_args()
    verify(args.width, args.limit, args.girth, args.budget)
