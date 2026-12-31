"""Finite checks for bounded_star_piece.md. Standard Python."""
from random import Random
from math import gcd
from collections import defaultdict

rng = Random(645950)


def shifts(bitset, opts):
    out = 0
    for x in opts:
        out |= bitset << x
    return out


def menu(r):
    while True:
        opts = {0, rng.randint(1, r)}
        for _ in range(rng.randrange(6)):
            opts.add(rng.randint(1, r))
        if gcd(*opts) in (1, 2):
            return sorted(opts)


def bank():
    checks = allocations = steps = 0
    for r in range(2, 22):
        for trial in range(12):
            menus = [menu(r) for _ in range(6*r*r+50)]
            if trial == 0:
                menus = [[0, 2]]*len(menus)
            if trial == 1 and r >= 6:
                menus = [[0, r-2, r-1, r]]*len(menus)
            if trial == 2 and r >= 10:
                menus = [[0, 6, 10]]*len(menus)
            changes = defaultdict(list)
            deltas = []
            for i, opts in enumerate(menus):
                d = {a-b for a in opts for b in opts if a > b}
                deltas.append(d)
                for x in d:
                    changes[x].append(i)
            good = [d for d in deltas if min(len(changes[x]) for x in d) >= 5*r]
            assert good
            d = good[0]
            h = max(d)
            remaining = set(range(len(menus)))
            active = 1

            def assign(x, count):
                nonlocal active, allocations
                indices = [i for i in changes[x] if i in remaining][:count]
                assert len(indices) == count
                for i in indices:
                    assert x in deltas[i]
                    remaining.remove(i)
                    active = shifts(active, [0, x])
                    allocations += 1

            curr = h
            for x in sorted(d, reverse=True):
                g = gcd(curr, x)
                if g != curr:
                    assign(x, curr//g - 1)
                    curr = g
                    steps += 1
            assert curr in (1, 2)
            assign(h, 3*r)
            low, high = r*h, 3*r*h
            assert all((active >> i) & 1 for i in range(low, high+1, curr))
            for i in sorted(remaining, key=lambda i: -int(any(x % 2 for x in menus[i]))):
                opts = menus[i]
                active = shifts(active, opts)
                if curr == 2 and any(x % 2 for x in opts):
                    curr = 1
                    low += max(opts)
                else:
                    high += max(opts)
            assert all((active >> i) & 1 for i in range(low, high+1, curr))
            assert high-low >= len(menus)-4*r
            checks += 1
    print("banks", checks, "assignments", allocations, "gcd drops", steps)


def marked():
    total = boundary = nsets = 0
    for _ in range(500):
        pieces = rng.randrange(10, 60)
        hubs = rng.randrange(1, 7)
        graph = {h: set() for h in range(hubs)}
        groups = []
        for _ in range(pieces):
            start = len(graph)
            b = rng.randint(1, min(3, hubs))
            size = rng.randint(4*b+2, 4*b+10)
            part = set(range(start, start+size))
            gate = set(rng.sample(range(hubs), b))
            for i in part:
                graph[i] = set(part)-{i}
                for j in gate:
                    graph[j].add(i)
                    graph[i].add(j)
            groups.append(part | gate)
        low = {i for i in graph if len(graph[i]) < 3}
        marks = set(low)
        previous = set()
        while 4*len(marks) <= len(graph):
            candidate = groups.pop()
            exposed = {i for i in candidate if i in marks or graph[i]-candidate}
            assert 4*len(exposed) <= len(candidate)
            interior = candidate-exposed
            assert not previous & interior
            assert all(not graph[x] & previous for x in interior)
            marks |= candidate
            previous |= interior
            boundary += len(exposed)
            total += len(interior)
            nsets += 1
        assert 16*len(previous) > 3*(len(graph)-4*len(low))
    print("marked sets", nsets, "interior", total, "reused boundary charges", boundary)


if __name__ == "__main__":
    bank()
    marked()
