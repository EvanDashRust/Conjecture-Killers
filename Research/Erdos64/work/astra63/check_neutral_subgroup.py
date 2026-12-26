"""Independent finite controls for neutral_subgroup.md.

The modular searches are exact in the printed ranges. Tagged paths model
physical joins and repeated references. They test the local disjointness and
price identities, without claiming that any asymptotic input must occur.
"""
from itertools import combinations, product
from math import gcd
from random import Random

rng = Random(641226)


def subsets(n):
    for k in range(1, n + 1):
        yield from combinations(range(n), k)


def sums(A, B, mod):
    return {(a + b) % mod for a in A for b in B}


def increments(R, beta, mod):
    return {(r - beta) % mod for r in R}


def orbit(g):
    seen = {}
    x = 1
    while x not in seen:
        seen[x] = len(seen)
        x = (x * 2) % g
    return {y for y in seen if seen[y] >= seen[x]}


def passes(D, g):
    O = orbit(g)
    S = sums(D, D, g)
    return all(sums([2 * h], S, g) & O for h in range(g))


def primary():
    sets = choices = worst = 0
    for f in range(1, 13):
        for R in subsets(f):
            sets += 1
            # Different lifts at each residue. The first has a second
            # representative at exactly the prescribed fixed difference.
            T = [r + f * (2 + i*i) for i, r in enumerate(R)]
            T.append(T[0] + f)
            d = gcd(*(u - T[0] for u in T))
            for a in [0] + [r + f for r in R]:
                choices += 1
                assert a <= min(T)
                g = gcd(d, (4 if a else 2) * T[0])
                shifted = [u + a for u in T]
                S = sums(shifted, shifted, f) | {0}
                assert gcd(f, *S) == g
                reached = {0}
                steps = 0
                while len(reached) < f // g:
                    next_set = sums(reached, S, f)
                    assert len(next_set) > len(reached)
                    reached = next_set
                    steps += 1
                assert reached == set(range(0, f, g))
                assert steps <= f - 1
                worst = max(worst, steps)
    print("primary residue sets", sets, "direct or reference choices", choices,
          "largest required pair count", worst)


def heterogeneous():
    # Check growth of every proper set U containing zero against every
    # distinct pair sumset from two menus with common lower residue and g.
    menus = roots = 0
    for f in range(1, 9):
        classes = {}
        for R in subsets(f):
            for rho in R:
                g = gcd(f, 2*rho, *(r-rho for r in R))
                classes.setdefault((rho, g), []).append(R)
        for (_, g), group in classes.items():
            G = set(range(0, f, g))
            possible = {frozenset(sums(R, S, f) | {0})
                        for R, S in product(group, repeat=2)}
            proper = [set(U) for U in subsets(f)
                      if 0 in U and set(U) < G]
            for S in possible:
                assert gcd(f, *S) == g
                for U in proper:
                    assert U < sums(U, S, f) <= G
                    roots += 1
            menus += len(possible)
    print("heterogeneous pair sumsets", menus, "strict growth checks", roots)


def reference_classes():
    # One globally cheapest reference per label and class across all scales.
    classes = {}
    for i in range(24000):
        f = rng.choice((3, 4, 5, 6, 10, 12))
        label = rng.randrange(10)
        b = rng.randrange(5, 20)
        t = (1 << b) + rng.randrange(16)
        T = [t, t+f] + [t + rng.randrange(1, 5*f) for _ in range(rng.randrange(6))]
        d = gcd(*(u - t for u in T))
        classes.setdefault((f, label, d, t % d), []).append((i, T))
    compared = split_scales = 0
    for (f, _, d, residue), records in classes.items():
        source, reserve = min(records, key=lambda x: min(x[1]))
        a = min(reserve)
        for i, T in records:
            if i == source:
                continue
            assert a <= min(T) and a % d == residue
            assert max(T) <= max(T)+a <= 2*max(T)
            check = gcd(f, *(u+v+2*a for u in T for v in T))
            assert check == gcd(d, 4*T[0])
            compared += 1
            split_scales += a.bit_length() < min(T).bit_length()
    print("global references", len(classes), "other records", compared,
          "strictly larger floors", split_scales)
    assert len(classes) + compared == 24000


def secondary():
    total = good = translates = 0
    for g in range(3, 13):
        for B in subsets(g):
            D = increments(B, B[0], g)
            flag = passes(D, g)
            total += 1
            for beta in B:
                assert passes(increments(B, beta, g), g) == flag
            for t in range(g):
                U = sums(B, [t], g)
                assert increments(U, (B[0] + t) % g, g) == D
                translates += 1
            if flag:
                assert gcd(g, *D) <= 2
                W = {0}
                for _ in range(g - 1):
                    W = sums(W, D, g)
                assert {2*h % g for h in range(g)} <= W
                good += 1
    print("secondary menus", total, "passing", good, "translations", translates)
    primes = []
    for p in range(3, 100, 2):
        if len(orbit(p)) != p - 1:
            continue
        primes.append(p)
        for g in (p, 2*p):
            for delta in range(g):
                assert passes({0, delta}, g) == (delta % p != 0)
    print("tested odd primes with a full nonzero orbit", *primes)
    assert all(passes({0, j}, 4) for j in range(1, 4))
    assert not passes({0, 3}, 7)
    assert not ({0, 3, 6} & orbit(7))
    # At every sufficiently late starting exponent the next g powers
    # suffice. No discrete logarithm calculation is required.
    for g in range(1, 101):
        for k in range(8, 8 + g):
            assert {pow(2, t, g) for t in range(k, k + g)} == orbit(g)
    print("late power intervals through modulus 100 verified")


def segment(a, b):
    s = 1 if b >= a else -1
    return list(range(a, b + s, s))


def arm(a, b, price, key):
    assert price >= 1
    return [a] + [(key, k) for k in range(1, price)] + [b]


def append(W, path):
    assert W[-1] == path[0]
    W.extend(path[1:])


def primary_routes():
    count = shifted = 0
    for f in range(1, 13):
        for _ in range(24):
            n = 2*f + 2
            # Each pair can use arbitrary lifts of the offered residues.
            R = [v for v in range(f) if rng.randrange(3) == 0] or [rng.randrange(f)]
            off = rng.randrange(2)
            a = [(f + rng.choice(R) if off else 0) for _ in range(n)]
            lifts = [{r: r + f * rng.randint(2, 5) for r in R} for _ in range(n)]
            x = [2*f*i for i in range(n)]
            w = [x[-1] + f*(12 + 2*(n-i)) for i in range(n)]

            def main(i, r):
                if not off:
                    return arm(x[i], w[i], lifts[i][r], ("main", i))
                y = ("y", i)
                path = arm(x[i], y, lifts[i][r], ("main", i))
                append(path, arm(y, w[i], a[i], ("reference", i)))
                return path

            # A prefix pair, then f-1 optional late pairs. The DP
            # stores actual residue choices in order, including skipped pairs.
            base = [(0, R[0], R[0])]
            table = {0: base}
            for i in range(2, 2*f, 2):
                table2 = dict(table)
                for r, s in product(R, repeat=2):
                    c = lifts[i][r] + a[i] + lifts[i+1][s] + a[i+1]
                    for old, word in table.items():
                        table2.setdefault((old + c) % f, word + [(i, r, s)])
                table = table2
            g = gcd(f, (4 if off else 2) * R[0], *(r - R[0] for r in R))
            assert set(table) == set(range(0, f, g))
            for delta, word in table.items():
                W = [x[0]]
                for i, r, s in word:
                    append(W, segment(W[-1], x[i]))
                    append(W, main(i, r))
                    append(W, segment(w[i], w[i+1]))
                    append(W, main(i+1, s)[::-1])
                append(W, segment(W[-1], x[-1]))
                assert len(W) == len(set(W))
                assert (len(W)-1 - (x[-1]-x[0]) - 2*R[0] - a[0] - a[1]) % f == delta
                count += 1
                shifted += off
    print("primary simple routes", count, "with physical references", shifted)


def extra_routes():
    local = remote = omitted = 0
    for g in range(3, 13):
        accepted = [set(D) for D in subsets(g) if 0 in D and passes(D, g)]
        for _ in range(15):
            D = rng.choice(accepted)
            # Each literal correction path uses a private reference. Coordinates
            # within a group are even so the requested baseline bits coincide.
            n = 2*g
            x = [10*i for i in range(n)]
            price = 4*g
            options = {0: []}
            for j in range(n):
                choices = {}
                for h, word in options.items():
                    for d in sorted(D):
                        choices.setdefault((h+d) % g, word + [d])
                options = choices
            for mode in ("opposite", "near"):
                y = ([50*n - a for a in x] if mode == "opposite"
                     else [a + 2*rng.choice((-1, 1)) for a in x])
                for goal in {2*k % g for k in range(g)}:
                    W = [-10]
                    for i, delta in enumerate(options[goal]):
                        direct = arm(x[i], ("y", i), price+delta-2, ("extra", i))
                        append(direct, arm(("y", i), y[i], 2, ("ref", i)))
                        if (mode == "opposite" and i % 2) or (mode == "near" and y[i] < x[i]):
                            direct.reverse()
                        append(W, segment(W[-1], direct[0]))
                        append(W, direct)
                    append(W, segment(W[-1], x[-1]+10))
                    assert len(W) == len(set(W))
                    if mode == "opposite":
                        expected = x[-1]+20+n*price
                    else:
                        expected = x[-1]+20+n*(price-2)
                    assert (len(W)-1-expected) % g == goal
                    local += 1

            # A logical cycle with 1 to 4 edges, one bin visit per vertex.
            # At a repeated endpoint the common reference is left out.
            for m in range(1, 5):
                for mask in range(1 << m):
                    def close(a, b):
                        W = [0]
                        for j in range(m):
                            # The substituted variable connector has fixed
                            # straight parity and a private tagged interior.
                            l, r = 4*j, 4*j + 2
                            next_l = 4*((j + 1) % m)
                            offset = 2*g * (j+1)
                            append(W, arm(l, r, 2+offset, ("connector", j)))
                            leave = a if j == 0 else 0
                            enter = b if next_l == 0 else 0
                            h, k = 1000 + 10*j, 1002 + 10*j
                            if mask >> j & 1:
                                # The two paths w -> reference site of length
                                # three are never both traversed physically.
                                w = ("shared", j)
                                append(W, arm(r, w, price-3+leave, ("out", j)))
                                append(W, arm(w, next_l, price-3+enter, ("in", j)))
                            else:
                                append(W, arm(r, h, price+leave, ("out", j)))
                                append(W, segment(h, k))
                                append(W, arm(k, next_l, price+enter, ("in", j)))
                        assert W[0] == W[-1] and len(set(W)) == len(W)-1
                        return len(W)-1

                    baseline = close(0, 0)
                    stripped = mask.bit_count()
                    assert baseline == (m*(2+2*price)+g*m*(m+1)
                                        + 2*(m-stripped) - 6*stripped)
                    assert baseline % 2 == 0
                    a, b = next((s, t) for s, t in product(D, repeat=2)
                                if (baseline + s + t) % g in orbit(g))
                    assert close(a, b) == baseline + a + b
                    remote += 1
                    omitted += stripped
    print("local correction routes", local, "remote cycles", remote,
          "omitted double references", omitted)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    primary()
    heterogeneous()
    reference_classes()
    secondary()
    primary_routes()
    extra_routes()
    print("PASS. Finite modular and local route controls only.")
