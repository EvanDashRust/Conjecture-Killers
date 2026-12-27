"""Independent tests for the terminal hexagon fans. Standard Python.

This version uses no forced-star shortcut and no mixed-star age cap.
It generates individual exits as a binary compatibility problem, then
tests physical cycles by the seam graph's binary cycle space.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product


def dist(a, b=0):
    return 3 - abs((a-b) % 6 - 3)


def powers_for(mask):
    return [p for p in (4, 8, 16, 32, 64, 128, 256, 512) if (mask >> p) & 1]


def extend(mask, costs):
    out = 0
    for length in costs:
        out |= mask << length
    return out


@lru_cache(None)
def hit_counts(h, a, b):
    assert 0 <= a and 0 <= b and a+b <= h
    m = 1
    for n, costs in ((h-a-b, (2, 6)), (a, (3, 5)), (b, (4,))):
        for _ in range(n):
            m = extend(m, costs)
    return bool(powers_for(m))


def hit(angles):
    return hit_counts(len(angles), angles.count(2), angles.count(3))


def star_templates():
    """One representative per terminal grouping and center dihedral orbit."""
    ordinary = (1, 2, 4, 5)
    for count in range(1, 5):
        for u in combinations(ordinary, count):
            for tail in permutations(range(1, 6), count-1):
                if tail and tail[0] > 3:
                    continue
                w = (0,)+tail
                if any(hit((dist(x, y), dist(s, t))) for (x, s), (y, t)
                       in combinations(zip(u, w), 2)):
                    continue
                exits = tuple(a for a in range(6) if a not in w
                              and any(dist(x)+dist(a, s) == 3 for x, s in zip(u, w)))
                assert exits
                yield (u, w, exits)


def templates():
    catalogue = sorted(star_templates())+[((v,), (), (v,)) for v in (1, 2, 4, 5)]

    def grow(rest, chosen):
        if not rest:
            yield chosen
            return
        x = min(rest)
        for star in catalogue:
            if x in star[0] and rest.issuperset(star[0]):
                yield from grow(rest.difference(star[0]), chosen + (star,))
    return grow({1, 2, 4, 5}, ())


def prefix(i, tau):
    # Among sites 1..i-1, each old pair has one 2.
    return 0 if i == 0 else (i-1)//2 + int(i % 2 == 0 and tau == 1)


AGES = 57
STATES = tuple((i, t, f) for i in range(1, AGES+1)
               for t, f in product((1, 2), range(1, 6))
               if i % 2 == 1 or t != f)


def simultaneous(A, B):
    i, t, f = A
    j, s, g = B
    if i > j:
        return simultaneous(B, A)
    if i == j:
        return None if t != s or f == g else (1, int(dist(f, g) == 2), int(dist(f, g) == 3))
    if f == t or i % 2 and j == i+1 and t == s:
        return None
    a = prefix(j, s) - prefix(i, t) - int(t == 2)
    assert 0 <= a <= j-i-1
    angles = [dist(f, t), dist(g)]
    return (j-i+1, a+angles.count(2), angles.count(3))


@lru_cache(None)
def landing_mask(extra):
    out = 0
    for idx, (i, t, f) in enumerate(STATES):
        angles = [dist(f), *extra]
        if not hit_counts(i+len(extra), prefix(i, t)+angles.count(2), angles.count(3)):
            out |= 1 << idx
    return out


@lru_cache(None)
def compatible(idx, extra):
    out = 0
    for candidate, state in enumerate(STATES):
        old = simultaneous(STATES[idx], state)
        if old is not None:
            h, a, b = old
            assert min(extra) > 0
            if not hit_counts(h+len(extra), a+extra.count(2), b+extra.count(3)):
                out |= 1 << candidate
    return out


def outcomes(groups):
    # node=(group number, departure socket)
    domains = {}
    all_ext = {}
    for n, (us, ws, ports) in enumerate(groups):
        for v in ports:
            options = (1 << len(STATES)) - 1
            for i, x in enumerate(us):
                extra = (dist(x), dist(v, ws[i])) if ws else (dist(x),)
                options &= landing_mask(tuple(sorted(extra)))
            domains[n, v] = options
    for a, b in combinations(domains, 2):
        n, v = a
        k, w = b
        if n == k:
            clauses = {(dist(v, w),)}
        else:
            first, fx, _ = groups[n]
            last, lx, _ = groups[k]
            clauses = set()
            for i, s in enumerate(first):
                for j, t in enumerate(last):
                    ex = [dist(s, t)]
                    if fx:
                        ex.append(dist(v, fx[i]))
                    if lx:
                        ex.append(dist(w, lx[j]))
                    clauses.add(tuple(sorted(ex)))
        all_ext[a, b] = all_ext[b, a] = sorted(clauses)

    def rec(free, chosen):
        if not free:
            yield chosen
            return
        v = min(free, key=lambda u: free[u].bit_count())
        mask = free[v]
        while mask:
            low = mask & -mask
            mask -= low
            idx = low.bit_length()-1
            rest = {}
            for w, candidates in free.items():
                if w == v:
                    continue
                for clause in all_ext[v, w]:
                    candidates &= compatible(idx, clause)
                if not candidates:
                    break
                rest[w] = candidates
            else:
                yield from rec(rest, {**chosen, v: STATES[idx]})
    yield from rec(domains, {})


def physical(groups, state, cutoff=21, additional=None):
    """Sockets at vertices, independent costs on compressed seam edges."""
    used = set()
    links = []
    def edge(a, b, menu=(1,)):
        assert a[0] != b[0] and a not in used and b not in used
        used.update((a, b))
        links.append((a, b, menu))

    old = {0: 0}
    for n, (us, ws, exits) in enumerate(groups):
        center = -1-n if ws else 0
        for u, w in zip(us, ws):
            edge((0, u), (center, w))
        for v in exits:
            i, t, f = state[n, v]
            assert old.setdefault(i, t) == t
            edge((center, v), (i, f))

    if additional is not None:
        j, t, f = additional
        assert old.setdefault(j, t) == t
        edge((1, 2*old[1]), (j, f))
    ages = sorted(old)
    for i, j in zip(ages, ages[1:]):
        if j-i > cutoff:
            continue
        angles = []
        for k in range(i+1, j):
            if k in old:
                a = old[k]
            elif (k + (1 if k % 2 else -1)) in old:
                a = 3 - old[k + (1 if k % 2 else -1)]
            else:
                a = 1 if k % 2 else 2
            angles.append(a)
        assert angles.count(2) == prefix(j, old[j])-prefix(i, old[i])-int(old[i] == 2)
        # Include the first seam, then a turn and seam per internal site.
        lengths = {1}
        for a in angles:
            lengths = {x+y for x in lengths for y in (1+a, 7-a)}
        edge((i, old[i]), (j, 0), sorted(lengths))
    return links


def even_supports(links):
    """Use a forest basis to enumerate nonempty even edge sets."""
    forest = {}
    basis = []
    for idx, (a, b, _) in enumerate(links):
        x, y = a[0], b[0]
        forest.setdefault(x, [])
        forest.setdefault(y, [])
        todo = [(x, 0)]
        reached = {x}
        for u, path in todo:
            if u == y:
                basis.append(path | (1 << idx))
                break
            for v, bit in forest[u]:
                if v not in reached:
                    reached.add(v)
                    todo.append((v, path | bit))
        else:
            forest[x].append((y, 1 << idx))
            forest[y].append((x, 1 << idx))
    values = [0]
    for col in basis:
        additions = [u ^ col for u in values]
        values += additions
        yield from additions


def physical_dyadic(links):
    # At a site with 2k used sockets there are exactly two complementary
    # pairings by disjoint rim arcs. For two sockets the pairing is fixed,
    # with two independent choices of arc.
    for support in even_supports(links):
        rows = {}
        prices = 1
        for e, (a, b, menu) in enumerate(links):
            if (support >> e) & 1:
                prices = extend(prices, menu)
                for u, j in (a, b):
                    rows.setdefault(u, []).append((j, e))
        fixed = []
        extra = []
        for raw in rows.values():
            row = sorted(raw)
            assert len(row) in (2, 4, 6)
            if len(row) == 2:
                (i, a), (j, b) = row
                fixed.append((a, b))
                prices = extend(prices, (j-i, 6+i-j))
            else:
                options = []
                for rotated in (row, row[1:]+row[:1]):
                    pairs = []
                    length = 0
                    for (i, a), (j, b) in zip(rotated[::2], rotated[1::2]):
                        pairs.append((a, b))
                        length += (j-i) % 6
                    options.append((pairs, length))
                extra.append(options)
        for choices in product(*extra):
            cost = sum(length for _, length in choices)
            if not powers_for(prices << cost):
                continue
            pairs = fixed + [e for local, _ in choices for e in local]
            touched = {pairs[0][0]}
            changed = True
            while changed:
                count = len(touched)
                for x, y in pairs:
                    if x in touched or y in touched:
                        touched.update((x, y))
                changed = len(touched) > count
            if len(touched) == support.bit_count():
                return True
    return False



def gap_checks():
    # A block of k old turns can leave both boundary pairs incomplete.
    # At k>=46, among t<=5 exceptional angles, the worst slack is
    # k/2-3-4*t >= 0. Every relevant even sum there is filled in steps two.
    for k in range(21, 46):
        for old in range((k-1)//2, (k+2)//2+1):
            for t in (3, 4, 5):
                for s in combinations_with_replacement((1, 2, 3), t):
                    a = old + s.count(2)
                    if a % 2 == 0:
                        assert hit_counts(k+t, a, s.count(3))

    # Single returns. Here the old block begins at age one.
    direct_even = set()
    alternate_even = set()
    for i in range(1, 47):
        for old in {(i-1)//2, i//2}:
            for t in (2, 3):
                for s in product((1, 2, 3), repeat=t):
                    a = old + s.count(2)
                    if a % 2 or hit_counts(i-1+t, a, s.count(3)):
                        continue
                    assert i < 12
                    if t == 2 and s[0] in (1, 2):
                        direct_even.add((i, old, *s))
            if i >= 2:
                for f in (1, 2, 3):
                    a = old + int(f == 2)
                    if a % 2 == 0 and not hit_counts(i, a, int(f == 3)):
                        alternate_even.add((i, old, f))
    assert direct_even == {(1, 0, 1, 3), (2, 0, 1, 1), (2, 1, 2, 3)}
    assert alternate_even == {(2, 0, 3)}
    print("Even direct ordinary misses (age, old twos, terminal angle, landing angle)",
          sorted(direct_even))
    print("Even x1-alternate misses (age, old twos, landing angle)", sorted(alternate_even))

    # For two old landings with positive separation g, the joint cycle has
    # g-1 ordinary old turns and t=4 or 5 remaining ones. Besides its two
    # unknown end angles it has a forced two and one or two ordinary angles.
    for t, expected in ((4, {3, 9}), (5, {2, 8})):
        gaps = set()
        for g in range(1, 47):
            k = g-1
            for old in range(max(0, (k-1)//2), min(k, (k+2)//2)+1):
                for x, y in product((1, 2, 3), repeat=2):
                    for sides in product((1, 2), repeat=t-3):
                        angles = (x, y, 2) + sides
                        a = old + angles.count(2)
                        if a % 2 == 0 and not hit_counts(k+t, a, angles.count(3)):
                            gaps.add(g)
        assert gaps == expected
        # Four successive ages cannot all be those distances from a fixed j.
        signed = {0} | gaps | {-x for x in gaps}
        assert all(not set(range(y, y+4)) <= signed for y in signed)
        print("Joint even misses at positive gaps, extra count", t, sorted(gaps))


def fourfold():
    admitted = 0
    for U in combinations(range(6), 4):
        for W in permutations(range(6), 4):
            if any(hit((dist(x, y), dist(a, b))) for (x, a), (y, b)
                   in combinations(zip(U, W), 2)):
                continue
            admitted += 1
            assert physical_dyadic([((0, i), (1, j), (1,)) for i, j in zip(U, W)])
    print("Fourfold links surviving two-edge test, all ruled out physically", admitted)


LABELS = (1, 2, 4, 5)



def family(row):
    # In every maximal path, even before tie-breaking, classify the
    # surviving records by their additional sockets at age one.
    ages = {i for (i, _, _) in row}
    assert max(ages) >= 2
    s = {f for i, _, f in row if i == 1}
    involvements = {t for i, t, _ in row if i == 1}
    odd = {i for v, (i, t, f) in zip(LABELS, row)
           if i >= 2 and (prefix(i, t)+int(dist(v) == 2)+int(dist(f) == 2)) % 2}
    assert odd
    if s in (set(), {5}):
        assert any(i >= 3 and i+1 in odd for i in odd)
        return 'consecutive'
    if s == {3}:
        assert involvements == {2}
        assert len(odd) == 2 and max(odd)-min(odd) == 2
        assert (2, 1, 3) in row
        return 'two apart'
    assert s == {3, 4} and involvements == {1}
    r = min(row, row[::-1])
    assert r[0] == (1, 1, 4) and r[2] == (1, 1, 3)
    assert r[3] in {(2, 2, 1), (2, 2, 5)}
    assert odd in ({2}, {5})
    assert odd != {2} or r[1] == (2, 2, 3)
    return 'short'


def direct_closure_checks(rows):
    # Alternative proof without suffix reversals or final-block preference.
    blocked = Counter(family(row) for row in rows)
    assert blocked == {'consecutive': 664, 'two apart': 212, 'short': 12}
    print("Unoptimized terminal families", sorted(blocked.items()))
    for row in rows:
        # The alternate w-v edge, if present, changes the root angle d to 3-d.
        assert any(i >= 2 and hit_counts(i+1, prefix(i, t)+int(dist(v) == 1)
                                         +int(dist(f) == 2), int(dist(f) == 3))
                   for v, (i, t, f) in zip(LABELS, row))
    print("One-step terminal seam replacement blocks a w-v alternate in every row.")
    for D in ((0, 3, 9), (0, 2, 8)):
        signed = set(D) | {-x for x in D}
        assert not any(x+1 in signed for x in signed)
        if 3 in D:
            assert not any(x+2 in signed for x in signed)

    # In the short family an old alternate at age 2 is blocked by a
    # triangle. The attachment at x2 can be at any other available socket.
    for angle in (1, 2, 3):
        middle = {1: (1, 4), 2: (0, 0), 3: (4, 3)}[angle]
        v, f = middle
        assert 3+dist(f, 2)+dist(v, 5)+angle == 8

    # For an older return, replace x1--x2 by the two-seam detour via v.
    candidates = {j for i in (2, 5) for d in (0, 3, 9)
                  for j in (i-d, i+d) if j > 2}
    assert candidates == {5, 8, 11, 14}
    for j in sorted(candidates):
        for total in {(j-1)//2, j//2}:
            for tilt, x2 in product((1, 2, 3), (1, 3)):
                if (total+int(tilt == 2)) % 2:
                    a = total-1+int(tilt == 2)
                    b = int(x2 == 3)+int(tilt == 3)
                    assert a >= 2 and a % 2 == 0
                    assert hit_counts(j+1, a, b)
    # Explicit lifted physical check for the same alternatives.
    groups = tuple(((v,), (), (v,)) for v in LABELS)
    checked = 0
    for row in rows:
        if family(row) != 'short' or row > row[::-1]:
            continue
        state = {(i, v): row[i] for i, v in enumerate(LABELS)}
        for extra in STATES:
            if extra[0] not in candidates | {2}:
                continue
            if any(simultaneous(extra, old) is None for old in row):
                continue
            assert physical_dyadic(physical(groups, state, additional=extra))
            checked += 1
    print("Short-family old alternates, lifted checks", checked)



def direct_rows():
    four = tuple(((v,), (), (v,)) for v in LABELS)
    five = tuple(((v,), (), (v,)) for v in range(1, 6))
    blocked = Counter()
    for state in outcomes(five):
        assert physical_dyadic(physical(five, state))
        blocked['five-direct'] += 1
    print("Five-direct, all ruled out physically", blocked['five-direct'])
    blocked.clear()
    survivors = set()
    unfiltered = []
    for state in outcomes(four):
        if physical_dyadic(physical(four, state)):
            blocked['physical'] += 1
            continue
        row = {x: state[i, x] for i, x in enumerate(LABELS)}
        unfiltered.append(tuple(row[x] for x in LABELS))
        # Preference for terminal block 2,1.
        if any(row[x] == (2, 1, 3) for x in (2, 4)):
            blocked['preference'] += 1
            continue
        # Reverse a suffix, finishing at a site with its opposite occupied.
        if any(i % 2 == 0 and dist(t, f)+dist(x) == 3
               and any(j == i-1 and y == 3 for j, _, y in row.values())
               for x, (i, t, f) in row.items()):
            blocked['reverse'] += 1
            continue
        # Replace the last two seams and finish at x1.
        if any(i == 2 and t == 2 and dist(t, f) == 1 and row[b] == (1, 1, 4)
               and dist(a, b) == 2
               for a, (i, t, f) in row.items() for b in LABELS):
            blocked['replace'] += 1
            continue
        values = tuple(row[x] for x in LABELS)
        survivors.add(min(values, values[::-1]))
        blocked['remain'] += 1
    print("Four-direct filters in preference-first order", sorted(blocked.items()))
    direct_closure_checks(unfiltered)
    return survivors


def last_cases(survivors):
    # Tuple entries are (age, tau, landing socket).
    near1 = {((1, 1, 4), (5, t, 3), (1, 1, 3), (2, 2, 5)) for t in (1, 2)}
    pattern = {((l+2, 1, 3), (l+1, 1, 4), (l, 2, 5), (l+3, 2, 3))
               for l in range(1, AGES-2, 4)}
    assert near1 | pattern == survivors
    print("Terminal rows through age cap, up to reflection", len(survivors))

    # For the near row with t1=1 the odd age-five landing restricts a
    # return via the x1 alternate socket to gaps 0,3,9 from age 5.
    # The extra age-two even digon has also been included.
    groups = tuple(((u,), (), (u,)) for u in LABELS)
    checks = 0
    for row in sorted(near1):
        state = {(i, u): row[i] for i, u in enumerate(LABELS)}
        t5 = row[1][1]
        for j in (2, 5, 8, 14):
            for t, f in product((1, 2), range(1, 6)):
                if j == 2 and (t != 2 or f == 5):
                    continue
                if j == 5 and (t != t5 or f == 3):
                    continue
                if j % 2 == 0 and f == t:
                    continue
                assert physical_dyadic(physical(groups, state, additional=(j, t, f)))
                checks += 1
    print("Near family x1-to-old closures, all excluded", checks)


def all_tests():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    gap_checks()
    fourfold()
    groupings = list(templates())
    assert len(groupings) == 111
    print("Fresh center types", len(list(star_templates())), "groupings", len(groupings))
    count = 0
    for groups in groupings:
        if any(ws for _, ws, _ in groups):
            for state in outcomes(groups):
                assert physical_dyadic(physical(groups, state))
                count += 1
    print("Fresh placements, all ruled out physically", count)
    last_cases(direct_rows())
    print("All independent assertions passed.")


if __name__ == '__main__':
    all_tests()
