"""Local endpoint controls for radial_hex.md.

The two finite assertions are the balanced rings of three and four cells
and the two extension tests at the 13-site junction. Neither assertion
requires an ambient order cutoff.
"""
from collections import Counter
from itertools import product
import networkx as nx

T = Counter()
TARGET = {3, 4, 5, 8, 16}


def options(theta):
    # Incoming and outgoing endpoint bits, internal cost, unused arm used.
    if theta:
        return [(i, j, 2 + 3*(i ^ j), i ^ j) for i, j in product((0, 1), repeat=2)]
    return [(0, 0, 1, 0), (1, 1, 3, 1)]


def price(choice, b):
    return sum(row[2] + (row[1] ^ choice[(i+1) % len(b)][0] ^ b[i])
               for i, row in enumerate(choice))


def power(x):
    return x >= 4 and (x & (x-1)) == 0


def small_rings():
    for k in (3, 4):
        for theta in product((0, 1), repeat=k):
            for b in product((0, 1), repeat=k):
                if (k + sum(theta) + sum(b)) % 2:
                    continue
                T[f"balanced_{k}"] += 1
                for choice in product(*(options(t) for t in theta)):
                    # Impose both potential opposite conflicts even
                    # when a chord is absent.
                    if k == 4 and any(choice[i][3] and choice[i+2][3] for i in (0, 1)):
                        continue
                    if power(price(choice, b)):
                        break
                else:
                    raise AssertionError((k, theta, b))


def fill_hexes():
    # The analytical binary-block proof permits at most two separated
    # blocks of ones and one prescribed zero, fixed here at index 0.
    for k in range(5, 15):
        for b in product((0, 1), repeat=k):
            m = k + sum(b)
            if m % 2:
                continue
            T["larger_hex_controls"] += 1
            reachable = {m}
            for i in range(k):
                for j in range(i + 1, k):
                    gain = 2*(j-i+1-b[i]-b[j])
                    reachable.add(m+gain)
                    if i >= 2:
                        # Add the singleton [1,1] before this block.
                        reachable.add(m + gain + 2*(2-b[0]-b[1]))
            assert any(power(v) for v in reachable)


def junction():
    g = nx.Graph((0, v) for v in range(1, 4))
    for i in range(3):
        nx.add_path(g, [1+i, 4+3*i, 5+3*i, 6+3*i, 1+(i+1) % 3])
    return g


def valid(h):
    return max(dict(h.degree()).values()) <= 3 and all(
        len(c) not in TARGET for c in nx.simple_cycles(h, length_bound=16)
    )


def returns(g, x, y, first_new):
    # Keep edge xy, add any simple complementary path of five
    # edges from x to y, in order of first appearance for new sites.
    def extend(h, path):
        if len(path) == 6:
            T["literal_candidates"] += 1
            if valid(h):
                yield tuple(path)
            return
        a = path[-1]
        targets = [y] if len(path) == 5 else [v for v in h if v != y] + [len(h)]
        for v in targets:
            if v in path or (len(path) == 1 and first_new and g.has_edge(a, v)):
                continue
            if not h.has_edge(a, v) and (h.degree(a) == 3 or (v in h and h.degree(v) == 3)):
                continue
            z = h.copy()
            z.add_edge(a, v)
            yield from extend(z, path + [v])
    return set(extend(g, [x]))


def junction_tests():
    g = junction()
    assert valid(g)
    first = returns(g, 4, 5, False)
    first = {p for p in first if not g.has_edge(5, p[-2])}
    T["junction_first"] = len(first)
    assert first == {(4, 13, 8, 9, 14, 5)}
    nx.add_path(g, next(iter(first)))
    final = set()
    for y in g[6]:
        final.update(returns(g, 6, y, True))
    T["junction_final"] = len(final)
    assert not final


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use active assertions")
    small_rings()
    fill_hexes()
    junction_tests()
    for key in sorted(T):
        print(key, T[key])
