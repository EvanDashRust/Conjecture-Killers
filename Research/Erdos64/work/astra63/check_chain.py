"""Finite path words used by signed_two.md. Standard Python 3.10+."""
from collections import Counter
from itertools import combinations, product


def rows(word, rail):
    """All coordinates on one rail with no 1 or 2 change from the baseline."""
    assert word[0] == 'B'
    needed = [i for i in range(1, len(word)) if word[i] in ('B', rail)]

    def add(k, coords, increments):
        if k == len(needed):
            yield coords, increments
            return
        i = needed[k]
        for x in range(-i-2, i+3):
            if x in coords.values():
                continue
            new = set()
            for j, y in coords.items():
                gap, ear = abs(x-y), i-j+2
                if gap > ear or ear+gap in (4, 8) or ear-gap in (1, 2):
                    break
                new.add(ear-gap)
            else:
                yield from add(k+1, {**coords, i: x}, increments | new)
    yield from add(0, {0: 0}, {0})


def survivors(word):
    for (p, pp), (q, qq) in product(rows(word, 'P'), rows(word, 'Q')):
        gains = pp | qq
        rungs = [(min(i, j), max(i, j), x, y)
                 for i, x in p.items() for j, y in q.items()]
        for (a, b, x, y), (c, d, z, w) in combinations(rungs, 2):
            if not (b < c or d < a):
                continue
            gap = abs(x-z)+abs(y-w)
            cost = 4+(b-a)+(d-c)
            if gap+cost in (4, 8):
                break
            if (x-z)*(y-w) < 0:
                if gap > cost or cost-gap in (1, 2):
                    break
                gains.add(cost-gap)
        else:
            yield p, q, gains


def run():
    words = ['B'+''.join(x) for x in product('PQ', repeat=3)]
    arms = [''.join(x) for n in range(3) for x in product('PQ', repeat=n)]
    words += ['B'+x+'B' for x in arms]
    words += ['B'+x+'X'+y+'B' for x in arms for y in arms]
    assert len(words) == len(set(words)) == 64
    base = Counter()
    keep = Counter()
    for w in words:
        for p, q, gains in survivors(w):
            base[w] += 1
            if any(abs(x-y) in (1, 2) for x, y in combinations(gains, 2)):
                assert {3, 4} <= gains
                continue
            keep[w] += 1
            j = len(w)-1
            if w == 'BXB':
                assert abs(p[j]) == abs(q[j]) == 1
            elif w == 'BB':
                assert abs(p[j]) == abs(q[j]) == 3 and p[j]*q[j] > 0
    print("Path words", len(words))
    print("Against the baseline only", sorted(base.items()))
    print("Against all admissible gains", sorted(keep.items()))
    assert base == {w: 2 for w in ('BB', 'BXB', 'BPXB', 'BQXB', 'BXPB', 'BXQB')}
    assert keep == {'BB': 2, 'BXB': 2}
    print("All local assertions passed.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required.")
    run()
