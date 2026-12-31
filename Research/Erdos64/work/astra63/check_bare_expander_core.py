"""Arithmetic controls for bare_expander_core.md. Standard Python."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
from random import Random

rng = Random(641527)


def adaptive():
    steps = stopped = successes = 0
    for r in range(2, 33):
        for _ in range(75):
            threshold = rng.randrange(2, 16)
            freq = Counter()
            large = set()
            while not large or gcd(*large) > 2:
                choices = rng.sample(range(1, 2*r+1), rng.randrange(1, 2*r+1))
                if gcd(*choices) > 2:
                    stopped += 1
                    break
                use = choices if not large else [v for v in choices if v % gcd(*large)]
                assert use
                v = rng.choice(use)
                assert freq[v] < threshold
                freq[v] += 1
                steps += 1
                if freq[v] == threshold:
                    large.add(v)
            else:
                successes += 1
                assert gcd(*large) in (1, 2)
            assert sum(freq.values()) <= 2*r*threshold
    print("adaptive offers", steps, "stops", stopped, "small final gcd", successes)


def sign():
    total = 0
    for q in range(3, 32):
        for v in range(2, q+1, 2):
            # Each common value is its own group with both orientations.
            rows = []
            for _ in range(96*q):
                while True:
                    a = rng.randrange(1-q, q)
                    b = rng.randrange(1-q, q)
                    if -q < v-a-b < q:
                        rows.append((a, b, v-a-b))
                        break
            col1, col2 = defaultdict(set), defaultdict(set)
            for i, (a, b, _) in enumerate(rows):
                col1[a].add(i)
                col2[b].add(i)
            free = set(range(len(rows)))
            while len(free) > 4*(2*q+1):
                k = next(z for z in free if len(col1[rows[z][0]]) >= 3 and
                         len(col2[rows[z][1]]) >= 3)
                i = next(iter(col1[rows[k][0]]-{k}))
                j = next(iter(col2[rows[k][1]]-{k, i}))
                assert len({i, j, k}) == 3
                assert rows[i][0] + rows[j][1] + rows[k][2] == v
                for index in (i, j, k):
                    free.remove(index)
                    col1[rows[index][0]].remove(index)
                    col2[rows[index][1]].remove(index)
                total += 1
    print("disjoint triples", total)


def residues():
    total = 0
    for r in range(2, 12):
        for d in range(2, 6):
            for vals in combinations(range(1, 2*r+1), d):
                if gcd(*vals) > 2:
                    continue
                h = curr = vals[-1]
                dp = 1
                used = 0
                for v in vals:
                    new = gcd(curr, v)
                    for _ in range(curr//new-1):
                        dp |= dp << v
                        used += 1
                    curr = new
                assert used <= 2*r
                assert dp.bit_length() <= 4*r*r+1
                shown = {i % h for i in range(dp.bit_length()) if (dp >> i) & 1}
                assert shown == set(range(0, h, curr))
                total += 1
    print("residue reductions", total)


def prices():
    checked = 0
    for mask in range(1, 1 << 14):
        menu = [v for v in range(1, 15) if (mask >> (v-1)) & 1]
        g = gcd(*[2*v for v in menu], *[v-menu[0] for v in menu])
        if g > 2:
            assert all(v % (g//gcd(2, g)) == 0 for v in menu)
            assert len(menu) == 1 or gcd(*(v-menu[0] for v in menu)) > 2
            # Any nonbare interior variation on a fixed path remains a
            # difference after the same outside price is added.
            for s in (0, 1, 4):
                assert all(((v+s)-(menu[0]+s)) % g == 0 for v in menu)
            checked += 1
    print("surviving divisor menus", checked)


if __name__ == "__main__":
    adaptive()
    sign()
    residues()
    prices()
