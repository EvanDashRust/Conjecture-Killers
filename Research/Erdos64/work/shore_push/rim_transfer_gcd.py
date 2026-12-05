"""Physical two-path menus and their mixed differences on a colored unit cycle."""
from itertools import combinations
from math import gcd
import sys


def menus(n, left, right):
    p = sorted((*left, *right))
    gaps = [(p[(i+1) % 4]-p[i]) % n for i in range(4)]
    values = []
    for i in range(2):
        if all((p[j % 4] in left) != (p[(j+1) % 4] in left) for j in (i, i+2)):
            values.append(gaps[i]+gaps[i+2])
    return values


def independent_crossings(word):
    n = len(word)
    trans = [i for i in range(n) if word[i] != word[(i+1) % n]]
    return any(len({j for i in triple for j in (i, (i+1) % n)}) == 6
               for triple in combinations(trans, 3))


def lattice(word):
    n = len(word)
    left, right = [list(combinations([i for i in range(n) if word[i] == b], 2))
                   for b in (0, 1)]
    g = 0
    top = []
    for i, a in enumerate(left):
        first = None
        for j, b in enumerate(right):
            vals = menus(n, a, b)
            value = vals[0]
            if len(vals) == 2:
                g = gcd(g, vals[1]-value)
            if j == 0:
                first = value
            if i == 0:
                top.append(value)
            else:
                g = gcd(g, value-first-top[j]+top[0])
    return abs(g)


def run(bound):
    for n in range(6, bound+1):
        counts = {}
        for k in range(3, n//2+1):
            for pos in combinations(range(n), k):
                w = tuple(int(i in pos) for i in range(n))
                if w != min(w[i:]+w[:i] for i in range(n)):
                    continue
                if independent_crossings(w):
                    g = lattice(w)
                    if g not in counts:
                        counts[g] = [0, ''.join(map(str, w))]
                    counts[g][0] += 1
        print(n, sorted(counts.items()), flush=True)


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 12)
