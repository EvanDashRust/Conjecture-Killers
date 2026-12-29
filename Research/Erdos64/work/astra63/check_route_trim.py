"""Finite controls for route_trim.md. Run with assertions enabled."""

import itertools
from random import Random

RNG = Random(640411)


def plus(left, right):
    return {a + b for a in left for b in right}


def total(menus):
    values = {0}
    for menu in menus:
        values = plus(values, menu)
    return values


def signed(menu):
    return plus(total([menu] * 3), {-p for p in menu})


def excess_and_loss(values):
    runs = []
    for _, group in itertools.groupby(enumerate(sorted(values)), lambda t: t[1] - t[0]):
        part = [p for _, p in group]
        runs.append((part[0], part[-1]))
    return (
        max(b - 2 * a for a, b in runs),
        max(values) - min(values) - max(b - a for a, b in runs),
    )


def ell(h):
    return 1 + h.bit_length()


def loss_bound(h):
    return (1 << 38) * h * ell(h)


def menus_up_to(h):
    choices = [{1}]
    for bits in range(1, 1 << h):
        menu = {i + 1 for i in range(h) if (bits >> i) & 1}
        if not any(set(range(a, 2 * a + 2)) <= menu for a in menu):
            continue
        if 4 * (max(menu) - 2 * min(menu)) < max(menu) - 5:
            continue
        choices.append(menu)
    return choices


def check_word(word):
    j = len(word)
    maxima = list(map(max, word))
    cap = max(maxima)
    all_sums = total(word)
    # Independent packed-bit shift recurrence.
    bits = 1
    for menu in word:
        new = 0
        for x in menu:
            new |= bits << x
        bits = new
    assert all_sums == {i for i in range(bits.bit_length()) if (bits >> i) & 1}
    b = max(0, excess_and_loss(all_sums)[0])
    four_a = 5 * j + 4 * b  # Four times A at gamma = 1/4.
    ll = ell(2 * cap)
    cutoff = max(1, four_a // (4 * ll))
    seen = set()
    exact_paid = 0
    # Check (2) and (3) with measured losses, which are much smaller.
    for i in range(0, j + 1):
        taken = RNG.sample(range(j), i)
        h = max([maxima[k] for k in taken] + [1])
        sub = [word[k] for k in taken]
        err = excess_and_loss(total(sub))[1]
        assert err <= h * h <= loss_bound(h)
        assert sum(maxima[k] for k in taken) <= four_a + 8 * err
    u = cutoff
    while u < cap:
        idx = {i for i, p in enumerate(maxima) if u < p <= 2 * u}
        assert seen.isdisjoint(idx)
        seen.update(idx)
        err = excess_and_loss(total(word[i] for i in idx))[1]
        assert len(idx) * u <= four_a + 8 * err
        exact_paid += (four_a + 8 * err) // u
        u *= 2
    assert seen == {i for i, p in enumerate(maxima) if p > cutoff}
    assert len(seen) <= exact_paid <= 4 * (4 * ll + (1 << 40) * ll * ll)
    small = [word[k] for k in range(j) if k not in seen]
    err = excess_and_loss(total(small))[1]
    assert sum(map(max, small)) <= four_a + 8 * err
    return len(seen), err


def check_additive():
    choices = menus_up_to(9)
    removed = paid = 0
    for _ in range(4000):
        word = [RNG.choice(choices) for _ in range(RNG.randrange(1, 9))]
        x, y = check_word(word)
        removed += x
        paid += y
        z = total(word[: len(word) // 2])
        b = total(word[len(word) // 2 :])
        assert len(plus(z, b)) ** 4 >= len(z) ** 3 * len(signed(b))
        raw = [a for a in word if len(a) > 1]
        if raw:
            sets = sorted(map(signed, raw), key=lambda a: max(a) - min(a))
            sums, inc = {0}, 1
            for a in sets:
                inc += len(a) - 2
                before = len(sums)
                sums = plus(sums, a)
                assert len(sums) - before >= min(max(a) - min(a), inc)
            assert sums == signed(total(raw))
    print(f"exact menu words 4000 over {len(choices)} menus")
    print(f"removed entries {removed}, accumulated small-set endpoint loss {paid}")


def cycles(adj):
    found = set()
    for a in adj:
        todo = [(a,)]
        while todo:
            path = todo.pop()
            for b in adj[path[-1]]:
                if b == a and len(path) >= 3:
                    if path[1] < path[-1]:
                        found.add(path)
                elif b > a and b not in path:
                    todo.append(path + (b,))
    return found


def connect(adj, x, y):
    adj.setdefault(x, set()).add(y)
    adj.setdefault(y, set()).add(x)


def check_projection():
    lifted = 0
    for _ in range(160):
        n = RNG.randrange(3, 8)
        base, realization, paths = {}, {}, {}
        nxt = n
        for x, y in itertools.combinations(range(n), 2):
            if RNG.randrange(3) == 0:
                continue
            connect(base, x, y)
            length = RNG.randrange(1, 5)
            path = [x, *range(nxt, nxt + length - 1), y]
            nxt += length - 1
            for a, b in itertools.pairwise(path):
                connect(realization, a, b)
            paths[x, y] = path
            paths[y, x] = path[::-1]
        projected = set()
        for cycle in cycles(base):
            walk = []
            for x, y in itertools.pairwise(cycle + (cycle[0],)):
                walk.extend(paths[x, y][:-1])
            assert len(set(walk)) == len(walk)
            assert len(cycle) <= len(walk) <= 4 * len(cycle)
            if walk[1] > walk[-1]:
                walk = [walk[0], *walk[:0:-1]]
            projected.add(tuple(walk))
            lifted += 1
        assert projected == cycles(realization)
    print(f"actual subdivisions 160, independently enumerated cycle lifts {lifted}")


def check_bad_model():
    cases = 0
    for s in range(4, 19):
        j = 5 << s
        k = j // 16
        block = 1 << (4 * j).bit_length()
        p = (2 * j + 1) * block
        for h in range(k + 1):
            low = h * p + (j - k) + 2 * (k - h)
            high = h * p + (j - k) + 5 * (k - h)
            assert 1 << (low - 1).bit_length() > high
            cases += 1
        if s == 18:
            count = len(signed({2, 3, 4, 5, p})) - 1
            assert p > 100000 * ell(p) * count + 11
    print(f"artificial large-gap models 15, disjoint high-choice intervals {cases}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_additive()
    check_projection()
    check_bad_model()
    print("OK")
