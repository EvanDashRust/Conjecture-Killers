"""Finite tail of the 43/5 estimate. Python 3.10+, standard library only."""
from collections import Counter
from itertools import combinations


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


def positions(n, cyc, start, length, step=1):
    if length >= n or (not cyc and not 0 <= start + step*length < n):
        return None
    return sum(1 << ((start + step*i) % n) for i in range(length+1))


def triples(n, cyc, mask):
    """Maximum packing of eligible linear or circular triples."""
    best = 0
    for origin in range(3 if cyc else 1):
        k = j = 0
        while j+2 < n:
            if (mask >> ((origin+j) % n)) & (mask >> ((origin+j+2) % n)) & 1:
                k += 1
                j += 3
            else:
                j += 1
        best = max(best, k)
    return best


def has_distance(n, cyc, mask, step):
    if step >= n:
        return False
    return bool(mask & ((mask >> step) | ((mask << (n-step)) if cyc else 0)))


def via_owner(n, cyc, A, V):
    """An eight-edge route through the owner. The two rail gaps sum to 4."""
    legs = [[] for _ in range(5)]
    for i in bits(V):
        for d in range(5):
            for step in (-1, 1):
                arc = positions(n, cyc, i, d, step)
                if arc and (A >> ((i+step*d) % n)) & 1:
                    legs[d].append(arc)
    for d in range(3):
        for x in legs[d]:
            for y in legs[4-d]:
                if not x & y:
                    yield x | y


def enough_eights(n,cyc,A,V,g):
    # All direct length-eight intervals, then one route via the owner.
    direct = [positions(n,cyc,i,6) for i in bits(A)
              if (A >> ((i+6) % n)) & 1]
    direct = [x for x in direct if x]
    if g == 0:
        return direct or any(via_owner(n,cyc,A,V))
    return any(not x & y for x in direct
               for y in direct + list(via_owner(n,cyc,A,V)))


def candidate_rows():
    """All tuples surviving the general bound on an owned component."""
    for cyc in (False, True):
        b = 0 if cyc else 2
        for d in range(b+1):
            for g in (0, 1):
                for f in range(3):
                    if d == 2 and f == 0:
                        continue
                    for u in range(18):
                        # U = T + f2. M <= f+1+g, improved to M<=f
                        # if both endpoints are dual and g=0.
                        cap = f + 1 + g - int(d == 2 and not g)
                        maximum = 2*u + 2*d + 3*cap + 2 - 2*b
                        for s in range(5 if cyc else 2, maximum+1, 3):
                            if cyc and not (s & (s-1)):
                                continue
                            if 4*s > 14 - 6*b + 9*u + 18*f + 15*g:
                                yield cyc, s, d, u, f, g


def check_row(cyc, s, d, u, f, g):
    b = 0 if cyc else 2
    occupied = s + b - d - u
    count = Counter()
    if not 0 <= occupied <= s:
        return count
    full = (1 << s)-1
    ends = 0 if cyc else 1 | (1 << (s-1))
    for empty in combinations(range(s), s-occupied):
        B = full ^ sum(1 << i for i in empty)
        count["supports"] += 1
        M = triples(s, cyc, B)
        if M > f+1+g:
            continue
        for dual_positions in combinations(bits(B & ends), d):
            dual = sum(1 << i for i in dual_positions)
            free_sites = B & ~dual
            choice = free_sites
            while True:
                V = choice | dual
                A = (B ^ V) | dual
                count["colors"] += 1
                if (V.bit_count() >= 2
                        and not any(has_distance(s, cyc, V, k) for k in (2, 6, 14))
                        and triples(s, cyc, A) <= f
                        and (d != 2 or 1 + triples(s, cyc, A & ~ends) <= f)
                        and not enough_eights(s,cyc,A,V,g)):
                    raise AssertionError(("unexcluded", cyc, s, d, u, f, g, B, V, A))
                if not choice:
                    break
                choice = (choice-1) & free_sites
    return count


if __name__ == "__main__":
    total = Counter()
    rows = list(candidate_rows())
    print("shape s d U f g | supports colors")
    for row in rows:
        count = check_row(*row)
        total.update(count)
        print("C" if row[0] else "P", *row[1:], "|", count["supports"],
              count["colors"], flush=True)
    print(len(rows), "residual rows,", total["supports"], "supports,",
          total["colors"], "colors. No surviving violations.")
