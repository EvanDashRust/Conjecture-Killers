"""Finite arithmetic controls for the rounded quota. Python standard library.

No graph reduction, asymptotic statement, or global existence claim is inferred
from the finite ranges below. All counts are independent of the proof notes.
"""

from itertools import product
from math import gcd
from functools import reduce


def recurrent(h):
    vals = []
    v = 4 % h
    while v not in vals:
        vals.append(v)
        v = 2 * v % h
    return set(vals[vals.index(v):])


def powerset(h):
    for b in range(1, 1 << h):
        yield tuple(x for x in range(h) if b >> x & 1)


def menus():
    tested = {}
    misses = {}
    for h in range(1, 16):
        r = recurrent(h)
        n = 0
        unhit = 0
        for s in powerset(h):
            # Necessary modular condition for an actual difference gcd 1 or 2.
            if gcd(h, *(x - s[0] for x in s)) not in (1, 2):
                continue
            n += 1
            sums = {(a + b) % h for a in s for b in s}
            if sums.isdisjoint(r):
                unhit += 1
                if h == 12:  # The centered branch has a second closure.
                    assert {(x + 6) % h for x in sums} & r
        tested[h] = n
        misses[h] = unhit
    assert all(not misses[h] for h in (1, 2, 3, 4, 5, 6, 10))
    print("arm-menu residue sets by modulus:", tested)
    print("sets avoiding all recurrent two-arm sums:", misses)
    print("centered length-six repair at modulus 12: passed")


def walks():
    # Every bidirectional step has potential in Z/h killed by 2. The same is
    # true on the resulting connected component, for any free-step orientation.
    for h in range(3, 1025):
        options = [x for x in range(h) if 2 * x % h == 0]
        for a, b, c in product(options, repeat=3):
            for u, v, w in product((-1, 1), repeat=3):
                assert (u * (b - a) + v * (c - b) - w * (c - a) - 2) % h
    print("three inequivalent positions, all eight orientations, 3..1024: passed")


def direct_ok(word, cycle):
    n = len(word)
    for d in (1, 2, 3):
        for i in range(n if cycle else max(0, n - d)):
            a, b = word[i], word[(i + d) % n]
            if a in "AB" and b in "AB":
                return False
            if d == 2 and a in "ABD" and b in "ABD":
                return False
    return True


def cost_ok(word):
    a, b, w, d = [word.count(x) for x in "ABWD"]
    if bool(a) != bool(b):
        return False
    return 4 - 2*w + 2*min(a, b) - max(a, b) - d >= 0


def strings():
    def gen(n):
        if not n:
            yield ""
        else:
            for w in gen(n - 1):
                for s in "DABW":
                    if direct_ok((w + s)[-4:], False):
                        yield w + s
    path = {}
    cycle = {}
    for n in range(1, 11):
        p = [w for w in gen(n) if cost_ok(w)]
        path[n] = len(p)
        if n == 3:
            assert set(p) == {"DDW", "WDD"}
        if n == 5:
            assert all(w[0]+w[-1] in ("AB", "BA") and w[2] == "W" for w in p)
            assert len(p) == 4
        if n == 4 or n > 5:
            assert len(p) == 0
        if n >= 3:
            # On a cycle all but two sites are W/D or private. The excluded
            # sites are X and may be any cyclic distance apart.
            count = 0
            for j in range(n + 1):
                for w in gen(n):
                    c = "X" + w[:j] + "X" + w[j:]
                    if direct_ok(c, True) and cost_ok(c):
                        count += 1
            cycle[n+2] = count
            if n + 2 >= 6:
                assert count == 0
    print("path interiors by count before centered repair:", path)
    print("cycle orders with first skipped site fixed:", cycle)
    for n in range(6, 2000):
        assert 10 - 3*n + 3*((n+3)//4) < 0
    print("relaxed string inequality, 6..1999: passed")


def parent_and_bands():
    cases = 0
    for a in range(1, 65):
        for b in range(a, 65):
            for w in range(1, 65):
                max_common = 2 - 2*w + 2*a - b
                for j in range(max_common + 1):
                    p = a + b
                    cases += 1
                    if a == 1:
                        assert w + p + j + 1 <= 5
                    else:
                        assert w + j + 1 < 3*(p-2)
    print("private-parent cost candidates checked:", cases)
    shapes = set()
    for e in range(1, 2000):
        needed_twice = 4*e - 3*(e//2)
        if needed_twice <= 2*(e+1):
            assert needed_twice > 2*e
            shapes.add(e)
    assert shapes == {1, 2, 4}
    assert not any((x - y - 4) % 8 == 0 for x, y in product(range(1, 5), repeat=2))
    print("internal four-link counts surviving the charge:", sorted(shapes))
    for n in range(33, 2000):
        assert 16 - n + n//2 < 0
    print("middle-band pressure, 33..1999: passed")


def opposite_potentials():
    tests = varying = 0
    for h in range(7,1025):
        phases = [i for i in range(h) if (2*i)%h == 0]
        for a,b,c in product(phases,repeat=3):
            # a and b in one class, c in the other. No equality is imposed.
            ac,bc = (c-a-2)%h,(c-b-2)%h
            assert (1+a+ac+1-c)%h == (1+b+bc+1-c)%h == 0
            assert (2*(ac-bc))%h == 0
            assert (ac-bc)%h not in (1,2,3)
            tests += 1
            varying += (ac!=bc)
    assert varying
    print("virtual end tests, including unequal residues:", tests, varying)


def phase():
    for lengths in powerset(4):
        lengths = [i + 1 for i in lengths]
        t = reduce(gcd, lengths)
        r = recurrent(t)
        if t == 1:
            assert r == {0}
        else:
            forbidden = {(x + delta) % t for x in r for delta in (-1, 0, 1)}
            left = set(range(t)) - forbidden
            assert not left or (t == 4 and left == {2})
    print("all 15 nonempty branch-length supports in 1..4: passed")


if __name__ == "__main__":
    menus()
    walks()
    strings()
    parent_and_bands()
    phase()
    opposite_potentials()
