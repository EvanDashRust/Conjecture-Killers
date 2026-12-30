"""Direct finite checks for the capped-decoration arguments.

These test arithmetic, path disjointness and shortening only. They
are not a finite exclusion test for physical counterexamples.
"""
from itertools import combinations, product
from math import gcd
from random import Random


def paths(graph, start, end, forbidden=()):
    used = set(forbidden)
    path = []

    def dfs(x):
        path.append(x)
        used.add(x)
        if x == end:
            yield tuple(path)
        else:
            for y in graph[x]:
                if y not in used:
                    yield from dfs(y)
        used.remove(x)
        path.pop()

    yield from dfs(start)


def check_prefixes():
    count = 0
    for n in range(3, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            graph = [set() for _ in range(n)]
            for i, (x, y) in enumerate(edges):
                if mask >> i & 1:
                    graph[x].add(y)
                    graph[y].add(x)
            full = list(paths(graph, 0, n - 1))
            if not full:
                continue
            seen = {tuple(sorted(pair)) for p in full for pair in zip(p, p[1:])}
            if len(seen) != mask.bit_count():
                continue
            D = max(len(p) - 1 for p in full)
            for z in range(1, n - 1):
                lengths = {len(p) - 1 for p in paths(graph, 0, z, [n - 1])}
                for H in range(1, 6):
                    for p in lengths:
                        assert p <= 4 * D * D
                        assert any(s <= 4 * H * D and (p-s) % H == 0
                                   for s in lengths)
                        count += 1
    return count


def check_physical():
    rng = Random(16431)
    count = 0
    for pair_count in range(1, 7):
        n = 2 * pair_count + 3
        i, k, j = 0, n - 2, n - 1
        # Two possible fresh feet per side are consecutive inside a hull.
        # A chosen proper crossing avoids all extra feet, in either order.
        for trial in range(5):
            x = [4*r + rng.randrange(2) for r in range(n)]
            y = [50*n - 4*r - rng.randrange(2) for r in range(n)]
            price = [rng.randint(3, 12) for r in range(n)]
            tips = [[x[r]] + [(r, u) for u in range(1, price[r])] + [y[r]]
                    for r in range(n)]
            for a, b in product(range(price[i] + 1), range(price[j] + 1)):
                for mask in range(1 << pair_count):
                    # Terminal spokes both cost two, ending at the common z.
                    v = ["z", "start"] + list(reversed(tips[i][:a+1]))
                    last = x[i]
                    gains = 0
                    for r in range(pair_count):
                        if not (mask >> r & 1):
                            continue
                        u, w = 2*r + 1, 2*r + 2
                        v.extend(range(last+1, x[u]))
                        v.extend(tips[u])
                        v.extend(range(y[u]-1, y[w], -1))
                        v.extend(reversed(tips[w]))
                        last = x[w]
                        gains += price[u] + price[w] + y[u] - y[w] - x[w] + x[u]
                    v.extend(range(last+1, x[k]))
                    v.extend(tips[k])
                    v.extend(range(y[k]-1, y[j], -1))
                    v.extend(reversed(tips[j][b:]))
                    v.append("finish")
                    assert len(v) == len(set(v))
                    base = a + 4 + x[k] - x[i] + price[k] + y[k] - y[j] + price[j] - b
                    assert len(v) == base + gains
                    count += 1
    return count


def check_residues():
    count = 0
    for g in range(3, 81):
        two_part = g & -g
        for p, e in product(range(g), range(10)):
            Q = 1 << e
            if 2 * Q % two_part:
                continue
            # Common residues of x,y,p and both prefix and arm prices.
            alpha = (3*p + 1) % g
            beta = p + 7*g - alpha
            a, a2 = Q + 5*g, Q + 7*g
            baseline = alpha + a + 9*g + (p + 5*g) + 3*g + beta + a2
            R = [p + 8*g, p + 10*g, p + 11*g]
            S = {0} | {u + w - 2*g for u, w in product(R, repeat=2)}
            d = gcd(*S)
            assert d == gcd(g, 2*p)
            assert (baseline - 2*Q) % d == 0
            for start in (10, 30, 100):
                assert any((2**k - baseline) % d == 0 for k in range(start, start+d))
            count += 1
    return count


def check_normalization():
    rng = Random(12773)
    count = 0
    for d, r in product(range(1, 16), (4, 6, 8, 12)):
        for _ in range(15):
            D = 8 * d * r * r
            gains = [D + x*d for x in rng.sample(range(8*r), r)]
            groups = {sum(x) for x in combinations(gains, r//2)}
            assert len(groups) >= r*r//4 + 1
            assert max(groups) - min(groups) <= D//2
            spare = {0, D-3*d, 2*D-2*d, 2*D+d}
            assert gcd(*spare) == d
            mixed = {a+b for a, b in product(groups, spare)}
            low = min(mixed)
            assert low % d == 0
            normalized = {(x-low)//d for x in mixed}
            assert min(normalized) == 0 and max(normalized) <= 15*D
            assert gcd(*normalized) == 1
            count += 1
    return count


def check_savings():
    """Nested alternative with a long winding prefix to the middle.

    Two successive reversals are independently optional. Zero-sum
    batches model the vine saving steps with a prescribed residue.
    """
    count = 0
    for g in range(1, 41):
        D = 200*g+1
        # First and last edges are compulsory. Two nested turns have
        # coordinate extremes y_odd = D-(2j+1), x_even = 2j+2.
        changes = [2*(D-4*j-3) for j in range(D//4)]
        prefix = D//2 + sum(changes)
        Q = 1 << (prefix-1).bit_length()
        # A fixed final arrival price makes the starting length a power.
        terminal = Q - prefix
        remaining = changes[:]
        reached = [0]
        while sum(remaining) + D//2 > 4*g*D:
            at = {0: 0}
            total = 0
            for j, x in enumerate(remaining[:g], 1):
                total += x
                if total % g in at:
                    first = at[total % g]
                    step = sum(remaining[first:j])
                    del remaining[first:j]
                    assert 0 < step <= 2*g*D and step % g == 0
                    reached.append(reached[-1]+step)
                    break
                at[total % g] = j
            else:
                raise AssertionError("no reduction")
        for p in range(g):
            d = gcd(g, 2*p)
            B0 = 2*p+6*g
            assert B0 % d == 0
            for u in (D, 2*D, D*g, 15*D*g):
                delta = next(s for s in reached if s >= u+B0)
                available = delta-B0
                assert available % d == 0 and u <= available <= u+2*g*D
                assert prefix-delta+terminal+Q+B0+available == 2*Q
                count += 1
    return count


if __name__ == "__main__":
    for check in (check_prefixes, check_physical, check_residues,
                  check_normalization, check_savings):
        print(check.__name__, check())
