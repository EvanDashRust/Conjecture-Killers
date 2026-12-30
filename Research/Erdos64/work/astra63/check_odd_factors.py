"""Controls for uniform_odd_factors.md. Use Python 3.10+ with assertions.

Run from the directory containing these files:
  cc -std=c11 -O3 -UNDEBUG odd_factor_lengths.c -o odd_factor_lengths
  ./odd_factor_lengths < odd_factor_distances.txt
  python -B check_odd_factors.py

Optional --direct independently repeats all subset checks for 71..239.
"""

from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys


def width(r, b):
    # Select differences from disjoint pairs using the all-subsets bound.
    w = 0
    for i in range(r // 2):
        if w >= b - r + 2 * i:
            return i, w
        v = min(w + 1, b - 1)
        for u in range(v, 0, -1):
            n, rem = divmod(b, u + v)
            if r - 2 * i > u * n + min(u, rem):
                w += u
                break
        else:
            break
    return None


def arithmetic(k, r):
    b = r + r // 2 - 1
    if 3 * b > k - 1:
        return False
    pair = width(r, b)
    if not pair:
        return False
    s, w = pair
    a = r - 2 * s
    for h in range(a // 2):
        if 2 * (k - 2 * a) + (h + 2) * (h + 1) - h * (2 * a - h - 1) > 2 * (w + 1):
            continue
        j = h + 1
        C = 2 * w + (a - 2 * j) * (k - 2 * b) + a * (a - 1) - 2 * j * (j - 1)
        if C >= k - 3 and 3 * C >= r * (k + 2) + k - 3:
            return True
    return False


def direct_set(k, r, ds):
    """Independent integer bitsets for all r-subsets."""

    def add(at, left, bits, low):
        if not left:
            assert sufficient(k, bits, low, 0)
            return 1
        total = 0
        for i in range(at, len(ds) - left + 1):
            d = ds[i]
            total += add(i + 1, left - 1, bits | bits << (k - 2 * d), low + d + 1)
        return total

    return add(0, r, 1, 0)


def sufficient(k, bits, low, budget):
    w = bits.bit_length() - 1
    # One past the highest missing bit on the lower half.
    a = (((1 << (w // 2 + 1)) - 1) & ~bits).bit_length()
    return w - 2 * a >= k - 3 and w - low - 3 * a >= k // 2 - 1 + budget


def endpoint(k, x):
    return min(x % k, (-x) % k)


def avoids(prices):
    return not any(
        ((prices >> p) & 1)
        for p in (1 << j for j in range(2, prices.bit_length().bit_length()))
    )


def solve(k, b, r):
    D = tuple(range(1, b + 1))
    special = k == 11
    memory = 2 if special else r - 1
    if special:
        budget = 2
    else:
        deltas = sorted(k - 1 - 3 * d for d in D)[:r]
        assert sum(deltas) >= 0
        budget = -sum(min(0, x) for x in deltas)

    @lru_cache(None)
    def next_letters(last):
        ans = []
        for d in D:
            if d in last[1 - r :]:
                continue
            if special and len(last) >= 2:
                triple = (*last[-2:], d)
                if sum(triple) > 10 or not ({2, 3} & set(triple)):
                    continue
            ans.append(d)
        assert ans
        return tuple(ans)

    @lru_cache(None)
    def prices(word):
        out = 1
        for d in word:
            out = (out << (d + 1)) | (out << (k - d + 1))
        return out

    @lru_cache(None)
    def local(multiset):
        price = prices(multiset)
        low = (price & -price).bit_length() - 1
        if sufficient(k, price >> low, low, budget):
            return None
        # Each surviving angle is at a single earlier endpoint.
        return tuple(
            e
            for e in range(1, k // 2 + 1)
            if avoids((price << (e + 1)) | (price << (k - e + 1)))
        )

    @lru_cache(None)
    def future(multiset, last):
        opts = local(multiset)
        if opts is None:
            return 0
        a = 1 << (len(multiset) - 1) if opts else 0
        for d in next_letters(last):
            a |= future(tuple(sorted((*multiset, d))), (*last[1:], d))
        return a

    @lru_cache(None)
    def hall(vals):
        for t in range(1, len(vals) + 1):
            for combo in combinations(vals, t):
                current = 0
                for mask in combo:
                    current |= mask
                if current.bit_count() < 2 * t:
                    return False
        return True

    @lru_cache(200000)
    def two_ok(middle, f, back, terminal):
        return avoids(prices(tuple(sorted((*middle, f, back, terminal)))))

    def can_block(word, choices):
        # One candidate list for each signed terminal angle.
        lists = {}
        for d in choices:
            row = []
            for h in range(1, len(word)):
                for f in local(tuple(sorted((*word[:h], d)))) or ():
                    for angle in (f, -f):
                        back = endpoint(k, angle - word[h])
                        if back:
                            row.append((h, f, back))
            lists[d] = lists[k - d] = row

        def four_ok(records):
            # Longest return first, hence chronological order of the pivots.
            ordered = sorted(records, key=lambda item: -item[1][0])
            ds = []
            for i in (0, 2):
                early, f, _ = ordered[i][1]
                late, _, back = ordered[i + 1][1]
                ds.extend((f, back, *word[late + 1 : early]))
            values = prices(tuple(sorted(ds)))
            contacts = sorted((z, i // 2) for i, (z, _) in enumerate(ordered))
            # Each pairing must join different path components at its ends.
            for j in (0, 1):
                seq = contacts[j:] + contacts[:j]
                if seq[0][1] == seq[1][1]:
                    continue
                extra = 2 + sum((seq[t + 1][0] - seq[t][0]) % k for t in (0, 2))
                if not avoids(values << extra):
                    return False
            return True

        def assign(rows, used):
            if not rows:
                return True
            if len({u[0] for row in rows.values() for u in row}) < len(rows):
                return False
            z = min(rows, key=lambda z: len(rows[z]))
            for opt in rows[z]:
                rest = {}
                for w, ls in rows.items():
                    if w == z:
                        continue
                    keep = []
                    distance = endpoint(k, z - w)
                    for alt in ls:
                        if opt[0] == alt[0]:
                            continue
                        early, late = (opt, alt) if opt[0] > alt[0] else (alt, opt)
                        if two_ok(
                            word[late[0] + 1 : early[0]], early[1], late[2], distance
                        ):
                            keep.append(alt)
                    if not keep:
                        break
                    rest[w] = keep
                else:
                    if any(
                        not four_ok((*triple, (z, opt)))
                        for triple in combinations(used, 3)
                    ):
                        continue
                    if assign(rest, (*used, (z, opt))):
                        return True
            return False

        return assign(lists, ())

    calls = checks = maxdepth = 0

    def walk(word, choices=(), past=()):
        nonlocal calls, checks, maxdepth
        calls += 1
        maxdepth = max(maxdepth, len(word))
        if len(word) == memory:
            # The stored word is reverse chronological. Turn rules are reversible.
            choices = next_letters(word[::-1])
            past = [
                sum(
                    1 << h
                    for h in range(1, memory)
                    if local(tuple(sorted((*word[:h], d))))
                )
                for d in choices
            ]
        if len(word) >= memory:
            last = word[-memory:]
            masks = [future(tuple(sorted((*word, d))), last) for d in choices]
            if not hall(tuple(sorted(p | q for p, q in zip(past, masks)))):
                return
            if not any(masks):
                checks += 1
                assert not can_block(word, choices), word
                return
            past = [p | (q & (1 << len(word))) for p, q in zip(past, masks)]
        for x in next_letters(word[-memory:]):
            walk((*word, x), choices, past)

    walk(())
    return calls, checks, maxdepth, future.cache_info().misses


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for k in range(241, 1200, 2):
        assert any(arithmetic(k, r) for r in range(6, k // 4)), k
    print("241 through 1199: 480 integer width tests")
    table = (
        Path(__file__).with_name("odd_factor_distances.txt").read_text().splitlines()
    )
    assert len(table) == 109
    direct = 0
    for target, line in enumerate(table):
        k, r, b, *ds = map(int, line.split())
        assert k == 23 + 2 * target
        assert len(ds) == b and ds == sorted(set(ds)) and 0 < ds[0] <= ds[-1] <= k // 2
        assert 2 <= r <= b and sum(k - 1 - 3 * d for d in ds[-r:]) >= 0
        if k >= 71:
            assert r - 2 < 2 * (b - r + 1) and k - 1 >= 3 * ds[-1]
            if "--direct" in sys.argv:
                direct += direct_set(k, r, ds)
    print("Distance rows", len(table))
    if direct:
        print("Direct subset checks", direct)
    print("k b r prefixes joint_tests max_depth suffix_states")
    for k, b, r in (
        (9, 3, 2),
        (11, 4, 2),
        (13, 4, 2),
        (15, 5, 3),
        (17, 6, 4),
        (19, 7, 4),
        (21, 8, 6),
    ):
        print(k, b, r, *solve(k, b, r), flush=True)
