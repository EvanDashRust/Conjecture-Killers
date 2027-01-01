"""Exact finite controls for the arithmetic of repeated retained menus.

Menus are positive adjusted integer prices. They need not be physical
two-port graphs. This checks exact boundaries, not dictionary termination.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import ceil
from random import Random
from pathlib import Path
import re

C = Counter()
RNG = Random(8104126)


def add(A, B):
    return {a+b for a in A for b in B}


def times(A, m):
    r = {0}
    while m:
        if m & 1:
            r = add(r, A)
        m >>= 1
        if m:
            A = add(A, A)
    return r


def menus():
    for width in range(1, 6):
        for count in range(width):
            for extra in combinations(range(1, width), count):
                A = {0, width, *extra}
                if any(a+1 in A for a in A):
                    yield A


def controls():
    for offsets in menus():
        a = RNG.randint(2, 7)
        T = {a+x for x in offsets}
        b = max(T)
        w = b-a
        cap = w*w+1
        for m in (cap+w, 2*cap+5):
            old = times(T, m)
            assert set(range(m*a+cap, m*b-cap+1)) <= old
            for j in (1, 2, 4, 7):
                bigger = times(T, m+j)
                for x in range(cap+1):
                    assert ((m+j)*a+x in bigger) == (m*a+x in old)
                    assert ((m+j)*b-x in bigger) == (m*b-x in old)
                    C["two fringe comparisons"] += 1

            # A large-width Q and a variable replacement X with the same
            # two fringes. Vary X by the slope step and an optional full trim.
            for dj in (0, cap):
                for j in (1, 3, 8):
                    aq = a
                    bq = b + 2*cap+5
                    Q = {aq, aq+1, aq+cap+1, aq+cap+2, bq-2, bq}
                    ai = aq+j*a
                    bi = bq+j*b+dj
                    X = {ai, ai+1, bi-2, bi}
                    X.update(range(ai+cap+1, bi-cap, RNG.randint(1, 3)))
                    X.add(bi-cap-1)
                    assert (a*bi-b*ai) - (a*bq-b*aq) == a*dj
                    assert {x-ai for x in X if x-ai < cap} == {x-aq for x in Q if x-aq < cap}
                    assert {bi-x for x in X if bi-x < cap} == {bq-x for x in Q if bq-x < cap}
                    g = max(y-x for x,y in zip(sorted(X), sorted(X)[1:]))
                    needed = max(m, ceil((2*cap+g)/w))
                    got = add(times(T, needed+j), Q)
                    before = add(times(T, needed), X)
                    assert got <= before
                    C["exact protected replacements"] += 1
                    C["both endpoint matches"] += dj == 0
                    C["old sumsets with true holes"] += len(before) < max(before)-min(before)+1
        for _ in range(8):
            # Distinct lower slope, with any two-point menu and optional
            # intermediate values. Check extrema by exact rational arithmetic.
            aq = 10*a
            bq = 10*b - RNG.randint(1, 4)
            t, t1 = F(b, a), F(bq, aq)
            assert 1 < t1 < t
            ai = RNG.randint(2, 500)
            h = max(w, ceil(((t1-1)*ai+(t1+1)*cap+t1*aq)/((t-t1)*a)))
            k = ceil(F(ai+h*a+cap, aq))
            assert ai+h*a+cap <= k*aq <= k*bq <= ai+h*b-cap
            C["rational slope changes"] += 1
    # Omitting the upper fringe in an equality comparison can fail.
    P = {2, 3, 5}
    Q = {2, 4, 5}
    old = times(P, 12)
    new = add(times(P, 11), Q)
    assert min(old) == min(new) and max(old) == max(new)
    assert 59 in new-old
    C["false unprotected equality"] += 1


def refs():
    here = Path(__file__).resolve().parent
    f = here / "radial_uniform_catalogue.md"
    for target in re.findall(r"\]\(([^)]+)\)", f.read_text(encoding="utf8")):
        if "://" in target:
            continue
        file, _, anchor = target.partition("#")
        path = here / file
        assert path.is_file(), target
        if anchor:
            headers = (x.lstrip("# ").lower() for x in path.read_text(encoding="utf8").splitlines()
                       if x.startswith("#"))
            slugs = {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}
            assert anchor in slugs, target
        C["local references"] += 1


if __name__ == "__main__":
    refs()
    controls()
    for key, value in sorted(C.items()):
        print(key, "=", value)
    print("PASS finite price inequalities. No enumeration of all physical donors.")
