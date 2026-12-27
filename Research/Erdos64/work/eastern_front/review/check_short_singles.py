"""Clean singles of cost one, replay using the campaign's binary endpoint tests.

Run "python3 -B check_short_singles.py". No external packages.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "parity"))
from check_clean import certificate, routes, configurations, bits


def owners(n, d):
    # Orient the path from a dual. Two duals force both ends.
    full = (1 << n)-1
    ends = 1 if d == 1 else 1 | (1 << (n-1))
    forbid = [(1 << i) for i in (2, 6, 14, 30)]
    bad = sum(forbid)
    apart = [((bad << i) | sum(1 << (i-g) for g in (2, 6, 14, 30)
                             if g <= i)) & full for i in range(n)]
    if ends & apart[0]:
        return
    pool = full & ~ends & ~apart[0]
    if d == 2:
        pool &= ~apart[-1]

    def visit(mask, rest):
        if not rest:
            if mask.bit_count() >= 2:
                yield mask
            return
        j = rest & -rest
        rest ^= j
        yield from visit(mask, rest)
        yield from visit(mask | j, rest & ~apart[j.bit_length()-1])
    yield from visit(ends, pool)


def pack(starts, width):
    count = 0
    while starts:
        starts >>= (starts & -starts).bit_length()-1+width
        count += 1
    return count


def triples(mask):
    return pack(mask & (mask >> 2), 3)


def first(n, d, cost=1):
    full = (1 << n)-1
    both = 1 if d == 1 else 1 | (1 << (n-1))
    results = {}
    checked = 0
    for own in owners(n, d):
        holes = (0,) if d == 1 or cost == 2 else [1 << i for i in range(1, n-1)
                                    if not (own >> i) & 1]
        for x in holes:
            checked += 1
            free = full & ~(own | x) | both
            f = max(n//3-2, triples(free))
            if d == 2:
                f = max(f, 1+triples(free & ~own))
                if n == 5 and free & 4:
                    f = max(f, 2)
            cap = n//3-f
            if cost == 2:
                if f >= n//3:
                    continue
                cap = 2
            direct = free & (free >> 6)
            legs = (free & (own >> 2)) | (own & (free >> 2))
            if pack(direct, 7) > cap or min(2, pack(legs, 3)-1) > cap:
                continue
            # One chosen direct route leaves all triples starting
            # outside the interval from i-2 through i+6.
            if any(1+min(2, max(0, pack(legs & ~((511 << i) >> 2), 3)-1)) > cap
                   for i in range(n-6) if (direct >> i) & 1):
                continue
            w = ''.join('XAVD'[((free >> i) & 1)+2*((own >> i) & 1)]
                        for i in range(n))
            results[min(w, w[::-1])] = f
    return checked, results


def certified(w, order):
    if order == 0:
        return True
    paths = sorted(routes(w))
    config = configurations(paths)
    states = certificate(config, len(w), order)
    if not states:
        return False
    # Verify the actual moments and path choices independently of the search.
    assert states.count(0) == 1 and len(set(states)) == len(states)
    for k in range(order):
        for I in combinations(range(1, len(w)+1), k):
            mask = bits(I)
            assert sum(s & mask == mask for s in states) % 2 == 0
    for s in states:
        used = set()
        ends = []
        for path in config[s]:
            assert len(path) == len(set(path)) == 7 and not used.intersection(path)
            used.update(path)
            assert all(0 <= v <= len(w) for v in path)
            assert path[0] and path[-1]
            assert all(w[i-1] in 'AD' for i in (path[0], path[-1]))
            ends.extend((path[0], path[-1]))
            for u, v in zip(path, path[1:]):
                if not min(u, v):
                    assert w[max(u, v)-1] in 'VD'
                else:
                    assert abs(u-v) == 1
        assert bits(ends) == s
    return True


def main():
    answer = {}
    print("duals order owner-hole assignments after-intervals after-binary")
    for d in (1, 2):
        for n in range(2, 21+7*d, 3):
            total, candidates = first(n, d)
            kept = 0
            for w, f in candidates.items():
                g = n//3-f
                assert 0 <= g <= 2
                if certified(w, g+1):
                    continue
                assert certified(w, g)
                answer[w] = f, g
                kept += 1
            print(d, n, total, len(candidates), kept)
    print("remaining words, f, g")
    for w in sorted(answer, key=lambda w: (len(w), w)):
        print(w, *answer[w])
    assert Counter(v[1] for v in answer.values()) == Counter({0: 7, 1: 2, 2: 5})


def two():
    print("cost-two test for f=K-1 and g=2")
    print("order owner masks after-intervals after-binary")
    for n in range(2, 28, 3):
        total, candidates = first(n, 2, 2)
        assert all(certified(w, 3) for w in candidates)
        print(n, total, len(candidates), 0)


def six():
    from itertools import product
    print("six X sites at the exposure bound, g=0")
    for d in (1, 2):
        count = 0
        for lengths in product((2, 5, 8, 11), repeat=4):
            if sum(r >= 7 for r in lengths) >= 2:
                continue
            w = 'XX'.join('A'*l for l in lengths)
            n = len(w)
            duals = {1} if d == 1 else {1, n}
            others = [i for i, c in enumerate(w, 1) if c == 'A' and i not in duals]
            if any(abs(i-j) in (2, 6, 14, 30) for i, j in combinations(duals, 2)):
                continue
            if any(abs(i-j) == 6 for i in duals for j in others):
                continue

            def assignments(j, own, free):
                if j == len(others):
                    if len(own) >= 2:
                        yield own, free
                    return
                v = others[j]
                if all(abs(v-i) not in (2, 6, 14, 30) for i in own):
                    yield from assignments(j+1, own | {v}, free)
                if all(abs(v-i) != 6 for i in free):
                    yield from assignments(j+1, own, free | {v})

            for own, free in assignments(0, duals, duals):
                word = ''.join('D' if i in duals else 'V' if i in own else c
                               for i, c in enumerate(w, 1))
                if any(routes(word)):
                    continue
                count += 1
                f0 = triples(bits(free))
                print(word, "f at least", f0, "C at least", 2-n//3+6+f0-d)
                assert 2-n//3+6+f0-d > 2
        print("duals", d, "survivors before C test", count)


if __name__ == "__main__":
    main()
    two()
    six()
