"""Local degree and price controls for the one-active-success argument."""
from collections import Counter

from check_live_cap import adjacencies, edges, reach


def dyadic(n):
    return n >= 4 and not n & (n-1)


def merger_counts():
    counts = Counter()
    for n in range(3, 7):
        full = (1 << n) - 1
        for a in adjacencies(n):
            if reach(a, 0, full) != full:
                continue
            if any(a[v].bit_count() < 3 for v in range(3, n)):
                continue
            if a[0] & 2 or a[0] & a[1]:
                continue
            if a[0].bit_count() + a[1].bit_count() < 3:
                continue
            if not reach(a, 0, full ^ 2) & 4:
                continue  # w is accessible from x before the contact
            pruned = a[2].bit_count() == 1
            keep = full ^ (4 if pruned else 0)
            assert reach(a, 0, keep) == keep
            out = Counter()
            for x, y in edges(a, keep):
                x = 0 if x == 1 else x
                y = 0 if y == 1 else y
                assert x != y
                out[tuple(sorted((x, y)))] += 1
            assert max(out.values()) == 1
            degrees = Counter(y for e in out for y in e)
            assert len(degrees) == keep.bit_count() - 1
            assert min(degrees.values()) >= 2
            assert sum(v == 2 for v in degrees.values()) <= 1
            counts["prune" if pruned else "merge"] += 1
    print("Finite degree checks", dict(sorted(counts.items())))


def visible_path():
    # Check bare path degree implications for all d on all short paths K=0...w.
    survivors = []
    for w in range(1, 22):
        for d in range(1, w+1):
            if 1 + int(w == d) < 2:
                continue  # w must have two G incidences
            if any(2 + int(v == d) < 3 for v in range(1, w)):
                continue
            survivors.append((w, d))
    assert survivors == [(1, 1)]
    print("Single-exit visible path survivors (depth w, depth d)", survivors)


def ruler():
    p = {i: i & -i for i in range(1, 513)}
    pairs = 0
    for j, q in p.items():
        for i in range(1, j):
            assert not dyadic(q+p[i]+2*(j-i))
            pairs += 1
    assert all(p[2*i] == 2*p[i] for i in range(1, 257))
    violations = 0
    for i in range(2, 130, 2):
        for c in range(1, 256, 4):
            d = (512-c-1)//2
            assert d > 0 and d % 2 and p[i+d] == 1
            assert c + p[i+d] + 2*d == 512
            violations += 1
    print("Ruler pairs passing the baseline test", pairs)
    print("Additional prices 1 mod 4 yield physical power hits", violations)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    merger_counts()
    visible_path()
    ruler()
