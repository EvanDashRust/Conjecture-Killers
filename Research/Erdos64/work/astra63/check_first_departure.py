"""Differential tests of the finite screen. No regional output is assumed."""
from itertools import combinations, permutations, product
from random import Random
import first_departure as f


def build(n, pairs):
    adj = [0]*n
    for a, b in pairs:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    return tuple(adj)


def check_scanner():
    total = step = 0
    for n in range(1, 7):
        E = tuple(combinations(range(n), 2))
        square_masks = set()
        for quad in combinations(range(n), 4):
            for x in permutations(quad):
                pairs = [tuple(sorted((a, b))) for a, b in zip(x, x[1:]+x[:1])]
                square_masks.add(sum(1 << E.index(e) for e in pairs))
        candidates = set()
        for q in range(1 << len(E)):
            total += 1
            if any(q & x == x for x in square_masks):
                continue
            adj = build(n, (e for i, e in enumerate(E) if q >> i & 1))
            d = [bin(x).count("1") for x in adj]
            if min(d) >= 2 and d.count(2) <= 2:
                r = d.count(2)
                if all(x == 2 for x in d[:r]):
                    candidates.add((adj, r))
        assert set(f.catalog_graphs(n)) == candidates
        # Independent differential test before and after adding one edge.
        for q in range(1 << len(E)):
            for i, (a, b) in enumerate(E):
                if q & (1 << i):
                    continue
                mask = q | (1 << i)
                exp = any(mask & x == x and x & (1 << i) for x in square_masks)
                adj = build(n, (e for j, e in enumerate(E) if q >> j & 1))
                assert any(f.dyadic(k+1) for k in f.menu(adj, a, b)) == exp
                step += 1
    print("All graph masks", total, "edge-insertion tests", step)
    assert f.screen(7, 1, 3)["status"] == "clear_through_limit_only"
    print("Seven-site screen clear through supplied limit only")


def check_markers():
    cases = 0
    # Topology fixtures independent of dyadic exclusion. Split one edge
    # of K4-st by a private connected component, retaining s and t.
    base = {(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)}
    for u, v in sorted(base):
        for length in range(1, 7):
            chain = [u] + list(range(4, 4+length)) + [v]
            adj = build(4+length, (base-{(u, v)}) | set(zip(chain, chain[1:])))
            assert (build(4+length, base), 15) in set(f.possible_openings(adj))
            assert 1 not in f.menu(adj)
            cases += 1
    # Six interior clique sites give distinct trivial high targets on
    # every Hamilton cycle. The two marker ends must still be bivalent.
    adj = build(8, set(combinations(range(2, 8), 2)) |
                {(0, 2), (0, 3), (1, 4), (1, 5)})
    assert not f.sparse_access(adj, 255, 3) and f.sparse_access(adj, 255, 7)
    assert f.classify(adj, range(3, 10), 1, 3) == "linkage"
    assert f.classify(adj, range(3, 10), 1, 7) == "no_departure"
    assert f.classify(adj, (1, 3), 1, 3) == "singleton"
    assert f.classify(adj, (3, 4, 5, 6, 7, 8, 9, 21), 1, 5) == "gap"
    print("Private opening fixtures", cases, "branch classifications 4")


def check_exact():
    rng = Random(64047)
    for n in range(3, 9):
        E = list(combinations(range(n), 2))
        for _ in range(80):
            chosen = {e for e in E if rng.randrange(3)}
            adj = build(n, chosen)
            raw = set()
            for k in range(n-1):
                for order in permutations(range(2, n), k):
                    path = (0,) + order + (1,)
                    if all(tuple(sorted(e)) in chosen for e in zip(path, path[1:])):
                        raw.add(k+1)
                        break
            assert f.menu(adj) == raw
            addition = build(n+1, chosen | {(0, n), (1, n)})
            at_cap = {mask.bit_count() for mask in f.cycles(addition, (2 << n)-1)
                      if mask >> n & 1}
            assert at_cap == {d+2 for d in raw}
    print("Terminal path and fresh-cap comparisons", 6*80)


def check_joins():
    # Compare against literal two-sided leads and identifications. These
    # are synthetic menu/size fixtures, not asserted physical candidates.
    rng = Random(6448)
    survivors = [0]*4
    for trial in range(2500):
        n = rng.randint(6, 50)
        e = rng.randint(n+1, 2*n)
        L = frozenset(rng.sample(range(2, 16), rng.randint(3, 10)))
        records = {}
        for _ in range(rng.randint(1, 9)):
            shift = rng.randint(-2, 2)
            S = frozenset(x+shift for x in rng.sample(sorted(L), rng.randint(1, len(L)))
                          if x+shift > 0)
            if S:
                key = (n+rng.randint(-2, 2), e+rng.randint(-2, 2))
                records[S] = min(key, records.get(S, key))
        expected = set()
        for left, right in product((0, 1), repeat=2):
            old = (n-(1-left)-(1-right), e+left+right)
            old_prices = {left+x+right for x in L}
            match = False
            for S, (m, fcount) in records.items():
                for i, j in product((0, 1), repeat=2):
                    new = (m-(1-i)-(1-j), fcount+i+j)
                    if new < old and all(i+x+j in old_prices for x in S):
                        match = True
            if not match:
                expected.add(left+right)
        got = f.unblocked_joins((n, e), L, records)
        assert got == sorted(expected)
        survivors[len(got)] += 1
    assert all(survivors)
    # There is no raw subset here. Opposite shifts cover all three costs.
    assert f.unblocked_joins((10, 15), frozenset((5, 9)),
                             {frozenset((4, 8)): (8, 13),
                              frozenset((6, 10)): (10, 15)}) == []
    print("Two-sided join checks 2500, outcomes by surviving cost count", survivors)


def check_bounds():
    count = 0
    for j in (2, 4, 17, 256, 10**4):
        for A in (1, 4, 50, 10**4):
            J = 141+(j-1).bit_length()
            F = A*(4+2*J+936)
            for M in (3, 1023, 1024, 65536, F**4, F**4+1, 2**1024):
                assert ((M-1).bit_length())**4 <= 6**4*M
                # Exact threshold implication at integer M with square
                # root avoided by squaring only positive quantities.
                if M <= 3*A or (M-3*A)**2 <= (A*(1+2*J+156*(M-1).bit_length()))**2*M:
                    assert M <= F**4
                count += 1
    slots = 0
    for P in (1, 3, 127, 10**5):
        for q in range(1, 120):
            for joins in range(q+2):
                assert (3*q-joins)*(P+2) >= q*P+joins
                slots += 1
    print("Finite threshold checks", count, "slope checks", slots)


if __name__ == "__main__":
    check_scanner()
    check_markers()
    check_exact()
    check_joins()
    check_bounds()
    print("No invocation of the outer regional search or claim of closure.")
