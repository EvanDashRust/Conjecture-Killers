"""Exhaust small subdivision trees and verify ordered mark tests."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
from random import Random

rng = Random(649317)
cnt = Counter()


def paths(height):
    target = 2**height
    for i in range(target, 2*target):
        here = []
        while i != 1:
            here.append(i)
            i //= 2
        yield here[::-1]


def inspect(lengths, rays, factor):
    depth = {1: 0}
    marked = set()
    parent = {}
    for i, length in enumerate(lengths, 2):
        before = i // 2
        for j in range(length):
            z = i if j == length-1 else (i, j)
            depth[z] = depth[before]+1
            parent[z] = before
            if not isinstance(z, int):
                marked.add(z)
            before = z
    # A literal tree walk between every pair of marks, independent of the
    # one-step necessary tests below.
    anc = {}
    for z in marked:
        p, chain = z, []
        while p != 1:
            chain.append(p)
            p = parent[p]
        chain.append(1)
        anc[z] = chain
    done = set()
    for v in marked:
        inside = set(anc[v])
        for w in done:
            common = next(z for z in anc[w] if z in inside)
            n = depth[v]+depth[w]-2*depth[common]+2
            if n & (n-1) == 0:
                return False
        done.add(v)
    counts = Counter()
    for ray in rays:
        chain = [ray[-1]]
        while chain[-1] != 1:
            chain.append(parent[chain[-1]])
        chain.reverse()
        for d, z in enumerate(chain):
            if z not in marked:
                continue
            counts[d] += 1
            previous = -1
            for i in range((d+2).bit_length()-1, 1, -1):
                r = (1 << (i-1))-1
                u, w = chain[d-2*r], chain[d-r]
                assert depth[u] >= previous
                previous = depth[w]+1
                assert u not in marked
                for a, b in [(u, w), (w, z)]:
                    if a in marked or b not in marked:
                        continue
                    children = set()
                    for v in marked:
                        if depth[v] != depth[b] or a not in anc[v]:
                            continue
                        children.add(anc[v][anc[v].index(a)-1])
                    assert len(children) == 1
                    cnt["forced_choices"] += 1
    for d, c in counts.items():
        j = (d+2).bit_length()-1
        observed = c*factor
        assert observed <= Fraction(3, 4)**(j-1)
        assert observed <= prod((1+Fraction(3, 4)**(i-2))/2 for i in range(2, j+1))
        assert observed * (d+2) <= 256
        cnt["nonempty_levels"] += 1
    return True


for h in (1, 2, 3):
    rays = list(paths(h))
    factor = Fraction(1, len(rays))
    limit = 3 if h < 3 else 2
    for word in product(range(1, limit+1), repeat=2*len(rays)-2):
        cnt["trees"] += 1
        if inspect(word, rays, factor):
            cnt["admissible"] += 1
for h in (4, 5, 6):
    rays = list(paths(h))
    factor = Fraction(1, len(rays))
    for _ in range(250):
        word = [1]*(2*len(rays)-2)
        for j in rng.sample(range(len(word)), rng.randint(1, 5)):
            word[j] = rng.randint(2, 3)
        if inspect(word, rays, factor):
            cnt["seeded_admissible"] += 1

# Every step costs two, unless it contains at least one actual subdivision
# vertex. An opposite-parity pair of targets cannot both be jumped by
# two-steps. Enumerate all charge pairs through five splits.
for h in (2, 3, 4, 5):
    for pairs in product(list(product((1, 2, 3), repeat=2)), repeat=h):
        cum = [0]
        marks = []
        for a, b in pairs:
            if a+b > 2:
                marks.append(cum[-1])
            cum.append(cum[-1]+a+b)
        missing = [i for i in range(1, cum[-1]) if i not in cum]
        for t in missing:
            before = max((v for v in missing if v < t and (v ^ t) & 1), default=0)
            if before:
                # This checks the strongest window for each right endpoint.
                assert any(before-6 <= z <= t for z in marks)
                cnt["opposite_parity"] += 1
        cnt["two_sided_words"] += 1
for key in sorted(cnt):
    print(key, cnt[key])
