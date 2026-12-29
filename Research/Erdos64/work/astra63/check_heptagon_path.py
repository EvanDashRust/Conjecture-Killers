"""Finite local tests for heptagon_path.md. Use Python with assertions."""
from functools import lru_cache
from itertools import product


def distance(i, j):
    return min((i-j) % 7, (j-i) % 7)


@lru_cache(None)
def sums(word):
    vals = {0}
    for x in word:
        vals = {a+b for a in vals for b in (x+1, 8-x)}
    return vals


def hits(word):
    return any((v & (v-1)) == 0 for v in sums(tuple(word)) if v >= 4)


def allowed(word):
    return [(r, e) for r in range(2, 8) for e in (1, 2, 3)
            if not hits([e] + word[-r:])]


def middles(word, near, far, turn):
    s, f = near
    r, e = far
    assert r > s
    old = word[-s-1]
    for port in (f, 7-f):
        if port == old:
            continue
        g = distance(port, old)
        yield [e] + word[-r:-s-1] + [g, turn]


def from_digits(xs):
    return list(map(int, xs))


def main():
    assert __debug__
    for i, j in product((1, 2, 3), repeat=2):
        assert i+j <= 4 or hits([i, j])
    changes = ((1, 2, '132'), (2, 3, '213'), (3, 2, '312'))
    windows = set()
    expected = {
        digits: [(2, int(f)) for f in second] + [(4, e)]
        for group, second, e in [
            ('1231231 2231231', '2', 2),
            ('2312312 3122312', '13', 1),
            ('3123123 1223123', '1', 3),
            ('2312321', '13', 1),
            ('3123213 3213213 2313213', '2', 3),
            ('1232132 2132132 3132132', '1', 1),
            ('2321321 1321321 1231321', '13', 2),
            ('3123132', '1', 3),
            ('1231223', '1', 1),
            ('2312231', '2', 1),
        ] for digits in group.split()
    }
    expected_alt = {1: [(2, 1), (4, 1)], 2: [(2, 2), (3, 1), (4, 3)],
                    3: [(2, 2), (4, 1)]}
    for d, t, tail in changes:
        prefix = '123' * 5 + '123'[:d-1]
        whole = prefix + str(t) + tail*5
        switches = whole.replace('2', '')
        assert all(a != b for a, b in zip(switches, switches[1:]))
        for end in range(8, len(whole)+1):
            assert all(whole[end-8:end].count(x) >= 2 for x in '123')
        for end in range(7, len(whole)+1):
            if end != len(prefix)+1:
                windows.add(whole[end-7:end])
        w = from_digits((prefix+str(t))[-7:])
        alt = allowed(w)
        assert alt == expected_alt[d]
        misses = [(near, far, m) for near, far in product(alt, repeat=2)
                  if near[0] < far[0]
                  for m in middles(w, near, far, distance(t, 7-t)) if not hits(m)]
        print(f'd={d}, t={t}, substitutes {alt}, missing middle tests {misses}')
        if d == 2:
            assert misses == [((2, 2), (3, 1), [1, 2, 1])]
            for j in (1, 2):
                assert hits([1, 2, 2, j])
    assert windows == set(expected)
    middle_rows = set()
    for digits in sorted(windows):
        w = from_digits(digits)
        poss = allowed(w)
        assert poss == expected[digits]
        print(digits, poss)
        for near, far in product(poss, repeat=2):
            if near[0] >= far[0]:
                continue
            for row in middles(w, near, far, distance(w[-1], 7-w[-1])):
                assert hits(row)
                middle_rows.add(''.join(map(str, sorted(row))))
    print('All ordinary middles', sorted(middle_rows))
    assert sorted(middle_rows) == '1111 1113 1122 1123 1222 1223 1233 1333 2333'.split()
    print('All finite tests passed.')


if __name__ == '__main__':
    main()
