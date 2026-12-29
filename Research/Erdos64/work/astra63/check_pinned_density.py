"""Finite, synthetic checks accompanying pinned_density.md. Python 3.10+."""

from functools import lru_cache
from itertools import combinations_with_replacement, product


def profiles(m):
    """Retain all witness and crossing patterns on m unpinned groups.

    The last bucket pools the pinned groups. Capping entries at three
    preserves every comparison to 0, 1 and 2 in both directions of a cut.
    An entry 3 can stand for an arbitrarily large contact count.
    """
    result = set()
    for row in product(range(4), repeat=m + 1):
        if sum(row) < 4 and max(row) < 3:
            continue
        witness = crossing = 0
        for s in range(1, 1 << m):
            inside = sum(row[i] for i in range(m) if s >> i & 1)
            outside = sum(row) - inside
            if 1 <= outside <= 2:
                witness |= 1 << s
            if inside and outside:
                crossing |= 1 << s
        result.add((witness, crossing))
    return sorted(result)


def check_owners(m, max_h):
    types = profiles(m)
    cases = valid = retired = 0
    all_subsets = (1 << (1 << m)) - 2
    for h in range(1, max_h + 1):
        for rows in combinations_with_replacement(types, h):
            cases += 1
            witnesses = once = twice = thrice = 0
            for w, c in rows:
                witnesses |= w
                thrice |= twice & c
                twice |= once & c
                once |= c
            if witnesses != all_subsets or thrice != all_subsets:
                continue
            valid += 1
            assert h >= m + 1

            @lru_cache(None)
            def all_mergers(groups, used):
                nonlocal retired
                assert len(groups) + used.bit_count() == m
                witnesses = []
                for s in groups:
                    w = sum(1 << i for i, row in enumerate(rows)
                            if row[0] >> s & 1)
                    assert w and not (w & used)
                    witnesses.append(w)
                possible = False
                for i, x in enumerate(witnesses):
                    for j in range(i):
                        common = x & witnesses[j]
                        for k in range(h):
                            if common >> k & 1:
                                possible = True
                                retired += 1
                                other = [g for a, g in enumerate(groups)
                                         if a != i and a != j]
                                other.append(groups[i] | groups[j])
                                all_mergers(tuple(sorted(other)), used | (1 << k))
                if not possible:
                    assert h - used.bit_count() - len(groups) >= 1

            all_mergers(tuple(1 << i for i in range(m)), 0)
    assert valid
    print("owner patterns", m, max_h, len(types), cases, valid, retired)


def check_ledger():
    cases = 0
    for h in range(13):
        for c in range(1, h + 2):
            for mu in range(13):
                if h == 0 and mu == 0:
                    continue
                for g in range(5):
                    for b in range(max(0, 3*h - 4) + 1):
                        u = b + 2*mu - 2*c + 4 - g
                        if u < 0:
                            continue
                        assert 2*h - c + mu + 1 >= h + mu
                        for K in (1, 2, 101):
                            a = min(c, mu)
                            triples = (K + 2)*h if h >= 2 else 0
                            t = 3*triples + 3*u + b + g + 2*a if h else 0
                            n = h + b + u + t + 2
                            assert n <= (25 + 3*K)*(h + mu)
                            for d in range(2, 7-g):
                                S = n - 4*h + 2*c - 2*mu - d
                                assert n - S >= 2*(h + mu)
                                cases += 1
    print("arithmetic upper envelopes", cases)


def check_seven():
    # A triangle basis of the K4 cycle space. Odd-parity nonzero vectors
    # are triangles and the three even-parity nonzero vectors are squares.
    lines = {(i, j, i ^ j) for i in range(1, 8) for j in range(i+1, 8)
             if j < i ^ j}
    assert len(lines) == 7
    valid = 0
    for tail in product((2, 4, 8, 16, 32), repeat=7):
        D = (0,) + tail
        if any(sorted(D[i] for i in line)[1] != max(D[i] for i in line)
               for line in lines):
            continue
        valid += 1
        assert sum(D[i] * (1 if i.bit_count() % 2 else -1)
                   for i in range(1, 8)) >= min(tail)
    print("seven-cycle phase profiles", 5**7, valid)


if __name__ == "__main__":
    for m in (1, 2, 3):
        check_owners(m, 5 if m < 3 else 4)
    check_ledger()
    check_seven()
