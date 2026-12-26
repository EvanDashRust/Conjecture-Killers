"""Transition check with a possible opposite-pole six-cycle.
Uses the strand and failed-bridge states of check_stretched_branches.py.
"""
from functools import cache
from itertools import combinations_with_replacement
import check_stretched_branches as st

TREE = st.fixed()
HEX = sum(1 << a for a in (1, 2, 4, 5))
PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


@cache
def steps(t):
    layers = [{t}]
    for _ in range(17):
        layers.append(st.step(layers[-1], TREE))
    assert not layers[-1]
    return layers


def end_states(t):
    """State at b where the far end of the hexagon meets a suffix.
    Distance zero identifies b with the lower branching site.
    At positive distance b itself is left unmarked.
    """
    yield 0, t
    for length, states in enumerate(steps(t), 1):
        for m, _, _ in states:
            yield length, (m << 1 & st.CAP, False, False)


def pieces(t):
    """Return price, D mask as measured from upper endpoint,
    and whether a W neighbor occurs in the link.
    """
    for length, states in enumerate(steps(t), 1):
        for m, w, _ in states:
            yield length, m << 1 & st.CAP, w

    for suffix, (m, _, two_w) in end_states(t):
        if two_w or st.forbidden(m) & HEX:
            continue
        # Transfer the lower marks along one of the two equal length paths.
        a = (HEX | ((m << 3) & st.CAP), False, False)
        yield suffix + 3, a[0], True
        for prefix, states in enumerate(steps(a), 1):
            for z, w, _ in states:
                yield prefix + 3 + suffix, z << 1 & st.CAP, w


def branching(q):
    roots = {st.EMPTY}
    trace = []
    for _ in range(5):
        legs = {(m, w) for t in roots for length, m, w in pieces(t)
                if length % q == 0}
        roots = {(m | n, False, w and v)
                 for (m, w), (n, v) in combinations_with_replacement(legs, 2)
                 if not (st.forbidden(m) & n)}
        trace.append((len(legs), len(roots)))
        if not roots:
            break
    assert not roots
    print('prime', q, 'legs and roots', trace)


def chain():
    # Begin with one opposite-pole six-cycle at a pole. Allow unmarked
    # endpoint followed by any string of bare bivalents, then the other
    # unmarked pole with its own six-cycle. No test of the W's on either
    # six-cycle is needed for this part.
    assert st.forbidden(HEX) & HEX
    seq = steps((HEX, False, False))
    total = 0
    for t, layer in enumerate(seq):
        for m, _, _ in layer:
            at_second_pole = (m << 1) & st.CAP
            assert st.forbidden(HEX) & at_second_pole, (t, m)
            total += 1
    print('two hexagons', total + 1, 'tests, zero survivors')
    print('hexagon extension state counts', [len(s) for s in seq])


def band_paths():
    # A shortest joining path of ordinary internal links cannot connect
    # two special links, whether or not the latter have the same length.
    # It may have zero edges.
    from itertools import product
    tests = 0
    for q, words, bound in [(3, ('DD', 'DW', 'WD'), 4),
                             (5, ('WDDW',), 1),
                             (7, (), 0)]:
        for t, u in product(range(3), repeat=2):
            for k in range(bound+1):
                for path in product(words, repeat=k):
                    dist = t + k*q + u
                    xs = [-1, -2, -4, -5] + [dist+i for i in (1, 2, 4, 5)]
                    xs += [t + q*j + i+1 for j, e in enumerate(path)
                           for i, mark in enumerate(e) if mark == 'D']
                    # Pairs must use distinct physical marks. In one
                    # hexagon the four values can refer to only two
                    # sites via different routes. Ignore within-hex pairs.
                    assert any(abs(x-y) in (2, 6, 14)
                               for i, x in enumerate(xs)
                               for j, y in enumerate(xs[:i])
                               if i >= 8 or (4 <= i and j < 4)), (q, t, u, path)
                    tests += 1
    print('short internal joins', tests, 'zero survivors')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    assert len(TREE) == 13 and HEX == 54
    chain()
    band_paths()
    for q in PRIMES:
        branching(q)
