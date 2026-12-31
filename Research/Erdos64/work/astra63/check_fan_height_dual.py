"""Small interval and cut controls. No one-defect theorem is tested here."""

from itertools import combinations
from random import Random

rng = Random(641355)


def check_access():
    size = rng.randrange(10, 120)
    # Reverse indexing covers suffixes as well.
    sparse = sorted(rng.sample(range(1, size), rng.randrange(1, min(9, size))))
    records = []
    for i in range(90):
        x = rng.randrange(1, size)
        seen = [s for s in sparse if s < x and rng.getrandbits(1)]
        if seen:
            part = sum((v < x) + (v <= x) for v in sparse)
            records.append((part, min(seen), x, seen))
    used = 0
    for part in set(t[0] for t in records):
        group = sorted((t for t in records if t[0] == part), key=lambda t: t[1])
        for _, a, x, own in group[2:]:
            for _, b, y, _ in group[:2]:
                assert b <= a < x and b < y
                route = list(range(b + 1)) + list(range(y, x+1 if y <= x else x-1,
                                                        1 if y <= x else -1))
                assert len(route) == len(set(route)) and route[-1] == x
                hits = set(route) & set(own)
                assert not hits or hits == {a} == {b}
                used += 1
    return used


def check_order():
    # Three dual rails with disjoint occupied intervals separated by one.
    # Assign each record a staircase of between one and three touching
    # intervals in dual position. Keep only rows disjoint on each color.
    booked = [[], [], []]
    retained = []
    for j in range(70):
        pivot = rng.randrange(700)
        s = rng.randrange(1, 10)
        colors = rng.sample(range(3), rng.randrange(1, 4))
        row = []
        for a in colors:
            left = pivot + rng.randint(-s, s)
            right = left + rng.randrange(12)
            row.append((a, left, right))
            pivot = right
        if any(max(l - s, x) <= min(r + s, y)
               for a, l, r in row for x, y in booked[a]):
            continue
        for a, l, r in row:
            booked[a].append((l-s, r+s))
        retained.append((min(l-s for a, l, r in row), max(r+s for a, l, r in row), s))
    end = [-1000] * 3
    weight = [0, 0, 0]
    for l, r, s in sorted(retained):
        assert min(end) < l
        a = end.index(min(end))
        weight[a] += s
        end[a] = r
    assert 3*max(weight) >= sum(weight)
    return len(retained), int(min(weight) > 0)


def check_bridges():
    # Every possible special segment is represented by its terminal edge
    # for this connectivity calculation.
    n = rng.randrange(5, 10)
    edges = {(i, i+1) for i in range(n-1)}
    edges.update(e for e in combinations(range(n), 2) if rng.random() < 0.17)
    special = {e for e in sorted(edges) if rng.random() < 0.6}
    todo = [(0, {0}, set())]
    menus = []
    while todo:
        x, visited, paid = todo.pop()
        if x == n-1:
            menus.append(paid)
            continue
        for e in edges:
            if x in e:
                y = sum(e) - x
                if y not in visited:
                    todo.append((y, visited | {y}, paid | ({e} if e in special else set())))
    keep = min(menus, key=len)
    assert all(p == keep for p in menus if p.issubset(keep))
    return len(keep)


if __name__ == "__main__":
    print("Helper bypasses", sum(check_access() for _ in range(1000)))
    orders = [check_order() for _ in range(1000)]
    print("Ordered rows", sum(row[0] for row in orders),
          "examples needing three colors", sum(row[1] for row in orders))
    kept = sum(check_bridges() for _ in range(1000))
    print("Minimum-link graph samples", 1000, "compulsory bridges", kept)
