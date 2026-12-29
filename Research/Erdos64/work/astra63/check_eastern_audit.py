"""Independent checks for Eastern FullDuals and RandomLoss (fb78a85).

Python 3.10+, standard library. No imports from the proof's programs.
Use --masks FILE to compare every candidate to check_random_masks.cpp.
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import argparse


def dyadic(k):
    return k >= 4 and not k & (k - 1)


def rails(sites, width):
    """Maximum number of disjoint intervals with authorized ends."""
    if not sites:
        return 0
    last = -1
    count = 0
    for i in sorted(sites):
        if i > last and i + width - 1 in sites:
            last = i + width - 1
            count += 1
    return count


def hole_sets(n, x, d, m):
    """Enumerate marks before assigning their owners. Positions start at 0."""
    end = n + 1 - d
    marks = set()

    def visit(pos, remaining, triples, direct, next3, next7):
        if remaining > end-pos and remaining:
            return
        if pos == n:
            if not remaining and triples == m:
                yield frozenset(range(n)) - marks
            return
        if remaining and pos and pos < end:
            yield from visit(pos + 1, remaining-1, triples, direct, next3, next7)
        if pos-2 >= next3 and pos-2 in marks:
            triples += 1
            next3 = pos+1
        if pos-6 >= next7 and pos-6 in marks:
            direct += 1
            next7 = pos+1
        if triples > m or direct > d+2:
            return
        if triples + (n-next3)//3 < m:
            return
        marks.add(pos)
        yield from visit(pos+1, remaining, triples, direct, next3, next7)
        marks.remove(pos)

    yield from visit(0, x, 0, 0, 0, 0)


@lru_cache(None)
def plans(required):
    """Window orders giving the first strictly excessive eight-edge gain."""
    ans = set()
    for q in range(required+1):
        for legs in (0, 2, 3):
            if q + max(0, legs-1) != required:
                continue
            for placed in combinations(range(q+legs), legs):
                ans.add(tuple(3 if i in placed else 7 for i in range(q+legs)))
    return sorted(ans, key=lambda x: (len(x), x))


def eight_excess(free, owner, cap):
    direct = free & (free >> 6)
    leg = (free & (owner >> 2)) | (owner & (free >> 2))
    for plan in plans(cap+1):
        boundary = 0
        for kind in plan:
            allowed = (direct if kind == 7 else leg) >> boundary
            if not allowed:
                break
            boundary += (allowed & -allowed).bit_length()-1 + kind
        else:
            return True
    return False


def owner_sets(n, holes, d, cap=None):
    ends = {0, n-1} if d == 2 else {0}
    if d == 2 and dyadic(n+1):
        return
    def bits(sites):
        return sum(1 << i for i in sites)

    marked = (1 << n)-1 - bits(holes)
    dual = bits(ends)
    avoid = [bits(i for i in range(n) if dyadic(abs(i-j)+2)) for j in range(n)]
    available = marked ^ dual
    for j in ends:
        available &= ~avoid[j]

    def visit(open_sites, owners):
        if cap is not None:
            forced_free = (marked & ~(open_sites | owners)) | dual
            if eight_excess(forced_free, owners, cap):
                return
        if not open_sites:
            if owners.bit_count() >= 2:
                yield {i for i in range(n) if owners >> i & 1}
            return
        v = open_sites.bit_length()-1
        others = open_sites ^ (1 << v)
        yield from visit(others, owners)
        yield from visit(others & ~avoid[v], owners | (1 << v))

    yield from visit(available, dual)


def word(n, holes, owner, d):
    free = (set(range(n)) - holes - owner) | ({0, n-1} if d == 2 else {0})
    w = ''.join('X' if i in holes else 'D' if i in owner & free else
                'V' if i in owner else 'A' for i in range(n))
    return w, free


def eight_lower(n, free, owner):
    """Disjoint direct routes and legs. Numbers of legs cap at three."""
    edges = {i for i in free if i+6 in free}
    legs = {i for i in range(n-2) if
            (i in free and i+2 in owner) or (i in owner and i+2 in free)}
    best = 0
    # Each partial state stores the next usable site, legs and direct routes.
    frontier = {(0, 0, 0)}
    for site in sorted(legs | edges):
        more = set()
        for start, b, k in frontier:
            if start > site:
                continue
            if site in edges:
                more.add((site+7, b, k+1))
            if b < 3 and site in legs:
                more.add((site+3, b+1, k))
        frontier |= more
    for _, b, k in frontier:
        best = max(best, k + max(0, b-1))
    return best


def eight_paths(w):
    """Enumerate simple paths on seven interior vertices by graph search."""
    n = len(w)
    adj = {i: set() for i in range(n+1)}
    for i in range(n):
        if i+1 < n:
            adj[i].add(i+1)
            adj[i+1].add(i)
        if w[i] in 'DV':
            adj[n].add(i)
            adj[i].add(n)
    paths = set()
    for s, ch in enumerate(w):
        if ch not in 'AD':
            continue
        stack = [(s, frozenset([s]))]
        while stack:
            v, used = stack.pop()
            if len(used) == 7:
                if s < v < n and w[v] in 'AD':
                    paths.add((frozenset((s, v)), used))
                continue
            for z in adj[v] - used:
                stack.append((z, used | {z}))
    return sorted(paths, key=lambda p: (sorted(p[0]), sorted(p[1])))


def binary_order(w, order):
    """Check cancellation by spanning the lifted zero vector over F_2."""
    if order == 0:
        return True
    paths = eight_paths(w)
    # Nonempty supports achievable by simultaneous disjoint realizations.
    supports = set()

    def search(paths, support):
        for j, (ends, used) in enumerate(paths):
            bigger = support | ends
            supports.add(bigger)
            search([p for p in paths[j+1:] if used.isdisjoint(p[1])], bigger)

    search(paths, frozenset())
    index = {(): 0}
    basis = {}
    for state in sorted(supports, key=lambda s: (len(s), sorted(s))):
        vec = 0
        for size in range(order):
            for term in combinations(sorted(state), size):
                vec |= 1 << index.setdefault(term, len(index))
        while vec:
            if vec == 1:
                return True
            pivot = vec.bit_length()
            if pivot not in basis:
                basis[pivot] = vec
                break
            vec ^= basis[pivot]
    return False


def possible_supplier_groups(w):
    owner = [i for i, c in enumerate(w) if c in 'DV']

    def partition(holes):
        if not holes:
            yield ()
            return
        i = min(holes)
        for others in partition(holes - {i}):
            yield (frozenset([i]),) + others
        for j in sorted(holes - {i}):
            if dyadic(j-i+2):
                continue
            conflict = False
            for a, b in combinations(owner, 2):
                if max(a, i) >= min(b, j):
                    continue
                if dyadic(4 + abs(a-i) + abs(b-j)):
                    conflict = True
                    break
            if not conflict:
                for others in partition(holes - {i, j}):
                    yield (frozenset((i, j)),) + others

    return partition({i for i, c in enumerate(w) if c == 'X'})


def expected_loss(w):
    """Use direct products of integer probabilities with common denominator."""
    n = len(w)
    all_sites = frozenset(range(n))

    @lru_cache(None)
    def lost(unavailable):
        return n//3 - rails(all_sites-unavailable, 3)

    worst = Fraction()
    for groups in possible_supplier_groups(w):
        outcomes = {frozenset(): 1}
        denom = 1
        for g in groups:
            a, b = (3, 16) if len(g) == 1 else (1, 6)
            denom *= b
            outcomes = {s: value for p, count in outcomes.items()
                        for s, value in ((p, count*(b-a)), (p | g, count*a))}
        worst = max(worst, Fraction(sum(q * lost(s) for s, q in outcomes.items()), denom))
    return worst


def clean_singles(reference=None):
    stats = Counter()
    counts = Counter()
    candidates = set()
    for d in [1, 2]:
        for r, x in [(0, 2), (1, 4), (2, 4), (2, 5), (2, 6)]:
            for n in range(3+r, 7+2*x+7*(d+2), 3):
                m = n//3-x+r
                if m < 0:
                    continue
                for holes in hole_sets(n, x, d, m):
                    stats["holes"] += 1
                    for owner in owner_sets(n, holes, d, d):
                        stats["owners"] += 1
                        w, free = word(n, holes, owner, d)
                        if d == 2 and w > w[::-1]:
                            continue
                        f = max(m-2, rails(free, 3))
                        if d == 2:
                            f = max(f, 1+rails(free-owner, 3))
                        g = m+d-2-f
                        if g < 0 or eight_lower(n, free, owner) > g:
                            continue
                        candidates.add(f"{w} {f} {g}")
                        assert 0 <= g <= d
                        method = "loss"
                        if r == 0 or expected_loss(w) > Fraction(1, 3):
                            assert binary_order(w, g+1), (w, f, g)
                            method = "binary"
                        counts[r, d, x, method] += 1
            print("families checked", d, r, x, len(candidates), flush=True)
    print("RandomLoss feasible mark sets", stats["holes"],
          "owner assignments", stats["owners"])
    print("r d X loss binary")
    for r, d, x in sorted({key[:3] for key in counts}):
        print(r, d, x, counts[r, d, x, "loss"], counts[r, d, x, "binary"])
    print("RandomLoss final cases", len(candidates))
    if reference:
        expected = set(Path(reference).read_text().splitlines())
        assert expected == candidates, (len(expected-candidates),
                                        len(candidates-expected))
        print("Every C++ candidate agrees")


def has_star(w, free, owner):
    """Try all consecutive star regions, keeping full routes inside them."""
    n = len(w)
    paths = eight_paths(w)
    for lo in range(n):
        for hi in range(lo+1, n+1):
            region = set(range(lo, hi))
            available = free & region
            leaves = [v for v in available if
                      any(abs(v-u) == 2 for u in owner & region)]
            outside = rails({v for v in free if v < lo}, 3)
            outside += rails({v for v in free if v >= hi}, 3)
            need = n//3 + 1 - outside
            if len(leaves) < need:
                continue
            legal_pairs = {pair for pair, used in paths if used <= region | {n}}
            for group in combinations(leaves, need):
                if all(frozenset(pair) in legal_pairs for pair in combinations(group, 2)):
                    return True
    return False


def full_duals():
    short = {}
    stars = set()
    print("FullDuals sites masks retained binary-excluded sources stars")
    for n in range(2, 35, 3):
        c = Counter()
        for own in owner_sets(n, frozenset(), 2):
            c["owners"] += 1
            w, free = word(n, set(), own, 2)
            if w > w[::-1]:
                continue
            f = max(n//3-2, rails(free, 3), 1 + rails(free-own, 3),
                    2 if n == 5 else 0)
            g = n//3 + 1 - f
            if eight_lower(n, free, own) > g:
                continue
            c["retained"] += 1
            if binary_order(w, g+1):
                c["binary"] += 1
                continue
            assert binary_order(w, g)
            if g <= 2:
                assert f >= n//3
                short[w] = (f, g)
                c["source"] += 1
            else:
                assert g == 3 and has_star(w, free, own), w
                stars.add(w)
                c["star"] += 1
        print(n, c["owners"], c["retained"], c["binary"],
              c["source"], c["star"], flush=True)
    assert short == {"DD": (1, 0), "DAAAD": (2, 0), "DAAVD": (2, 0),
                     "DAAVVAAD": (2, 1)}
    print("FullDuals source words", *sorted(short))
    print("FullDuals required stars", len(stars))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--masks")
    parser.add_argument("--only", choices=["clean", "dual"])
    args = parser.parse_args()
    if args.only != "clean":
        full_duals()
    if args.only != "dual":
        clean_singles(args.masks)
