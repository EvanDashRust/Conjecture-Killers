"""A permanently active apex and a triangle-free ordinary graph of treewidth four.

Use Python 3.10+ with no arguments. Ordinary vertices must attain degree
three when forgotten. The apex has no degree test and may be isolated.
Triangles through it are allowed. Exclude cycles of lengths 4, 8 and 16.

A partial graph has a bag of five ordinary slots and one apex. There
are no edges with both ends in the bag. The inherited table logic is
as in outputs/VerifyTreewidthFour.py, here with up to three paths and
only permutations fixing the apex. Even if its unused degree field
ties with an ordinary degree, slot 5 is never moved or forgotten.
The path table still treats it as an actual vertex.

One ordinary root bag may be designated as exceptional. Delete edges
contained in that bag with the apex before recording the graph. Only
vertices outside the bag must be forgotten. With no exceptions use an
empty ordinary root. With one ordinary exception use a singleton root.
The closure has no nonempty construction with at most one ordinary
slot of positive degree. Thus, for those two choices of root, no
ordinary vertex outside it is possible.

Join and forget checks generate the entire finite closure. Alongside
it, retain every predecessor rule including rules leading to previously
seen states. Report the maximum number of ordinary vertices forgotten
behind one root bag, checking acyclicity of the rule dependencies.
"""
from collections import defaultdict
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "outputs"))
from VerifyTreewidthFour import Profiles

Z = 5
ORD = tuple(range(Z))
BAG = ORD + (Z,)


def matchings(ends):
    if not ends:
        yield ()
    else:
        for j in range(1, len(ends)):
            for rest in matchings(ends[1:j] + ends[j + 1:]):
                yield ((ends[0], ends[j]),) + rest


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


class ApexProfiles(Profiles):
    def __init__(self):
        self.n, self.cubic = len(BAG), False
        self.targets = (4, 8, 16)
        self.limit = self.targets[-1]
        self.mask = (2 << self.limit) - 1
        self.perms = tuple(p + (Z,) for p in permutations(ORD))
        self.shapes = []
        for size in (2, 4, 6):
            for ends in combinations(BAG, size):
                free = [a for a in BAG if a not in ends]
                for pairs in matchings(ends):
                    for k in range(len(free) + 1):
                        for internal in combinations(free, k):
                            self.shapes.append((pairs, sum(1 << i for i in internal)))
        self.ids = {shape: i for i, shape in enumerate(self.shapes)}
        self.moves = {}
        for p in self.perms:
            inv = tuple(p.index(i) for i in BAG)
            self.moves[p] = tuple(self.ids[
                tuple(sorted(tuple(sorted((inv[x], inv[y]))) for x, y in pairs)),
                sum(1 << inv[i] for i in bits(mask))
            ] for pairs, mask in self.shapes)
        self.proj = [
            [None if any(x in pair for pair in pairs)
             else self.ids[pairs, mask & ~(1 << x)] for pairs, mask in self.shapes]
            for x in ORD
        ]
        self.closes = defaultdict(list)
        self.combine = defaultdict(dict)
        for i, a in enumerate(self.shapes):
            for j, b in enumerate(self.shapes):
                c = self.union(a, b)
                if c == 'cycle':
                    self.closes[i].append(j)
                elif c is not None:
                    self.combine[i][j] = self.ids[c]

    @cache
    def ordinary_orders(self, degrees):
        # Both the degrees and the full path table use a permutation
        # of the five ordinary slots. The apex never participates in
        # a tie, even when several ordinary degrees have reached 3.
        target = tuple(sorted(degrees[:-1]))
        return tuple(p for p in self.perms if p[Z] == Z
                     and tuple(degrees[p[i]] for i in ORD) == target)

    def canon(self, ds, fs):
        # 3 is a constant placeholder, not a lower bound at the apex.
        assert ds[Z] == 3
        best = min(tuple(sorted((self.moves[p][i], v) for i, v in fs.items()))
                   for p in self.ordinary_orders(ds))
        return tuple(sorted(ds[:-1])) + (3,), best

    def factors(self, state):
        degrees, table = state
        paths = dict(table)
        forbidden = self.codes(state)[1]
        for x in ORD:
            # An ordinary triangle is completed when its second vertex
            # is forgotten and the last edge xy is added. The earlier
            # x-to-y path of length two has its middle vertex outside
            # the bag, hence ordinary. No join of two edge-free bags
            # can make a triangle. An edge xZ has no triangle test.
            neighbors = []
            for y in ORD:
                if x != y:
                    shape = self.ids[((tuple(sorted((x, y))),), 0)]
                    if not paths.get(shape, 0) & (1 << 2):
                        neighbors.append(y)
            neighbors.append(Z)
            for k in range(3 - degrees[x], len(neighbors) + 1):
                for chosen in combinations(neighbors, k):
                    star = self.star(x, chosen)
                    if forbidden & self.codes(star)[0]:
                        continue
                    ds, fs = self.join(state, star)
                    reduced = {}
                    for i, mask in fs.items():
                        j = self.proj[x][i]
                        if j is not None:
                            reduced[j] = reduced.get(j, 0) | mask
                    yield self.canon(tuple(0 if a == x else ds[a] for a in BAG), reduced)

    def placements(self, state):
        ds, table = state
        seen = set()
        for p in self.perms:
            assert p[Z] == Z
            row = tuple(sorted((self.moves[p][i], mask) for i, mask in table))
            placed = tuple(ds[a] for a in p), row
            if placed not in seen:
                seen.add(placed)
                yield placed


def verify():
    p = ApexProfiles()
    empty = ((0,) * Z + (3,), ())
    states, ids = [empty], {empty: 0}
    derivations = defaultdict(set)
    factors = set()
    variants = []
    joins = legal = 0

    def add(state, parents):
        # Empty is a seed only. A nontrivial derivation of it would
        # also be a completed graph, including a final edge to Z.
        if all(d in (0, 3) for d in state[0][:-1]):
            raise ValueError("accepting ordinary graph", state, parents)
        if state not in ids:
            ids[state] = len(states)
            states.append(state)
        derivations[ids[state]].add(parents)
        return ids[state]

    def combine(i, f, placed):
        nonlocal legal
        legal += 1
        after = p.canon(*p.join(states[i], placed))
        add(after, (i, f))

    # A placement is incompatible with a previous state iff they
    # share a feature (shape, total length) in the placement's presence
    # mask and the state's forbidden mask. Inverted bit sets perform
    # all these tests at once, in both directions.
    forbidden_by = defaultdict(int)
    present_in = defaultdict(int)
    for i, state in enumerate(states):
        for new in p.factors(state):
            f = add(new, (i,))
            if f in factors:
                continue
            factors.add(f)
            # All earlier states except the empty identity.
            joins += max(0, i - 1)
            for placed in p.placements(new):
                available = (1 << i) - 1 if i else 0
                available &= ~1
                index = 1 << len(variants)
                variants.append((f, placed))
                for shape, mask in placed[1]:
                    for length in bits(mask):
                        feature = shape * (p.limit + 1) + length
                        available &= ~forbidden_by[feature]
                        present_in[feature] |= index
                for old in bits(available):
                    combine(old, f, placed)
        if not i:
            continue
        # This nonempty state against all factors processed so far.
        joins += len(factors)
        available = (1 << len(variants)) - 1
        for feature in bits(p.codes(state)[1]):
            available &= ~present_in[feature]
            forbidden_by[feature] |= 1 << i
        for variant in bits(available):
            combine(i, *variants[variant])

    assert joins == (len(states) - 1) * len(factors)
    print("CLOSED", "targets", p.targets, "shapes", len(p.shapes),
          "states", len(states), "factors", len(factors), "joins", joins,
          "placements", len(variants), "legal", legal)

    active = set()

    @cache
    def interior(i):
        if i in active:
            raise ValueError("cyclic derivation", i)
        active.add(i)
        if i and not derivations[i]:
            raise ValueError("missing predecessor", i)
        value = max((sum(interior(j) for j in rule) + (len(rule) == 1)
                     for rule in derivations[i]), default=0)
        active.remove(i)
        return value

    maxima = defaultdict(int)
    for i, (ds, _) in enumerate(states):
        count = sum(d > 0 for d in ds[:-1])
        maxima[count] = max(maxima[count], interior(i) + count)
    if 1 in maxima:
        raise ValueError("one nonisolated ordinary root site")
    print("acyclic rules", sum(map(len, derivations.values())))
    print("ordinary order by nonisolated ordinary slots", sorted(maxima.items()))
    print("ordinary order including unused root slots", max(
        size + Z - count for count, size in maxima.items()))


if __name__ == "__main__":
    verify()
