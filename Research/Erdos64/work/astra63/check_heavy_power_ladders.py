"""Finite controls for the order geometry in heavy_power_ladders.md."""
from itertools import permutations, product


def paired_permutation(u):
    # Encodes a fixed-point-free involution on a circle, positions 0..2k-1.
    if not u:
        yield {}
        return
    for i in u[1:]:
        for f in paired_permutation([j for j in u[1:] if j != i]):
            yield {**f, u[0]: i, i: u[0]}


def orders(n):
    v = list(range(n))
    edges = {(i, (i + 1) % n) for i in v}
    for f in paired_permutation(v):
        kept = {(a, b) for (a, b) in edges if
                (f[a], f[b]) in edges or (f[b], f[a]) in edges}
        if kept == edges:
            direct = all((f[i] + 1) % n == f[(i + 1) % n] for i in v)
            if direct:
                assert all(f[i] == (i + n // 2) % n for i in v)
            else:
                assert any(f[i] == (i + 1) % n for i in v)
            continue
        parts = set()
        for a, b in edges - kept:
            w = [b]
            while (w[-1], (w[-1] + 1) % n) in kept:
                w.append((w[-1] + 1) % n)
            parts.add(tuple(w))
        for w in parts:
            t = tuple(f[i] for i in w)
            assert t in parts or t[::-1] in parts
            if t[::-1] == w:
                assert any(f[i] == (i + 1) % n for i in w)


def connectors(n):
    v = list(range(n))
    for f in paired_permutation(v):
        for flags in product([0, 1], repeat=n // 2):
            switched = {}
            # Each switch interchanges two old windows by crossed strands or caps.
            for s, i in zip(flags, sorted(i for i in v if i < f[i])):
                for t in range(2):
                    x, y = 2*i+t, 2*f[i]+(t ^ s)
                    switched[x], switched[y] = y, x
            components = []
            used = set()
            for i in v:
                if i in used:
                    continue
                now = 2*i + 1
                comp = []
                while True:
                    label = ((now - 1) % (2*n)) // 2
                    assert label not in used
                    comp.append(label)
                    used.add(label)
                    now = switched[(now + (1 if now % 2 else -1)) % (2*n)]
                    if now == 2*i+1:
                        break
                components.append(comp)
            short = sum(len(c) == 1 for c in components)
            bad = sum(len(c) for c in components if len(c) != 2)
            assert bad <= short + 3 * (n - 2*len(components) + short)
            for c in components:
                if len(c) == 1:
                    assert f[c[0]] == (c[0] + 1) % n
                elif len(c) == 2:
                    i, j = c
                    assert {f[i], f[(i+1) % n]} == {j, (j+1) % n}


def close_at(a, b, c):
    return abs(a - b) <= c


def mixed():
    # Replace D^.2,E^.2 by u,v, spans by the weaker 100*(u^3,v^3).
    count = 0
    for u, v in product([2, 3, 10, 51, 100, 1000, 10000], repeat=2):
        x = 0
        for other in [1, min(u, v)]:
            for d, e in product([1, -1], repeat=2):
                for y in [d*100*u**3, d*100*v**3, d*max(100*u**3,100*v**3)]:
                    for t in [1, u, v, 8*u, 8*v]:
                        for yy in [y + e*t, e*t, other + e*t]:
                            if abs(y) < 100*u**3 or abs(yy-other) < 100*v**3:
                                continue
                            if not (close_at(yy, x, 8*u) or close_at(yy, y, u)):
                                continue
                            if not (close_at(y, other, 8*v) or close_at(y, yy, v)):
                                continue
                            assert abs(yy-y) <= min(u, v)
                            assert abs(yy - x) > u + 8*v
                            assert abs(y - other) > v + 8*u
                            count += 1
    return count


def monotone():
    # A nonmonotone triple contains both two-rung choices.
    total = 0
    for n in range(3, 9):
        for p in permutations(range(n)):
            if p == tuple(range(n)) or p == tuple(reversed(range(n))):
                continue
            j = next(j for j in range(1,n-1) if
                     (p[j-1] < p[j]) != (p[j] < p[j+1]))
            assert any(p[i] < p[i+1] for i in [j-1, j])
            assert any(p[i] > p[i+1] for i in [j-1, j])
            total += 1
    return total


if __name__ == "__main__":
    assert __debug__
    for n in range(4, 13, 2):
        orders(n)
    print("cyclic involution orders through", n)
    for n in range(2, 11, 2):
        connectors(n)
    print("two-connector tests through", n, "windows")
    print("separated mixed scales", mixed())
    print("nonmonotone lists", monotone())
