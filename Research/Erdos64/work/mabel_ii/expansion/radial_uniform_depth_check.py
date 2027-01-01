"""Finite controls for two deterministic binary-depth proofs.

Run python -B with assertions. Fixtures are numerical lists, not claimed
physical bodies or examples of the forbidden trees at asymptotic size.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
import re

HERE = Path(__file__).resolve().parent
RNG = Random(720178)
C = Counter()


def references():
    for source in ("radial_uniform_depth.md", "radial_uniform_depth_power.md"):
        for target in re.findall(r"\]\(([^)]+)\)", (HERE / source).read_text(encoding="utf8")):
            if "://" in target:
                continue
            name, _, anchor = target.partition("#")
            f = HERE / name
            assert f.is_file(), target
            if anchor:
                headers = (x.lstrip("# ").lower() for x in f.read_text(encoding="utf8").splitlines()
                           if x.startswith("#"))
                slugs = {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}
                assert anchor in slugs, (source, target, slugs)
            C["local references"] += 1


def nesting():
    p = 7
    # Each integer in [0,p] enters a nested family at one of three scales
    # or never. Use doubled coordinates for the half-scale gap threshold.
    for entry in product(range(4), repeat=p+1):
        active = []
        allcost = 0
        for i in range(3):
            t = 1 << i
            pts = [x for x in range(p+1) if entry[x] <= i]
            ends = sorted({0, 2*p, *pts})
            gaps = [(a, b, t) for a, b in zip(ends, ends[1:]) if 2*(b-a) >= t]
            for a, b, size in gaps:
                if i:
                    assert any(x <= a and b <= y for x,y,_ in active[-1])
                picks = [x for x in pts if a-2*t <= x <= a]
                assert len(picks) <= 3*t
                allcost += size
            active.append(gaps)
        leaves = [g for j, data in enumerate(active) for g in data if
                  j == 2 or not any(g[0] <= x and y <= g[1] for x, y, _ in active[j+1])]
        assert sum(y-x for x,y,_ in leaves) <= 2*p
        assert allcost <= 2*sum(t for _,_,t in leaves) <= 8*p
        C["nested color families"] += 1


def offset_hits():
    for _ in range(25000):
        # A collection of genuine independent pairs {2,3}, interspersed
        # with {2}. Between endpoints any number of pairs can be changed.
        t = RNG.randint(1000, 30000)
        H = t//80
        eps = t//100
        sib = RNG.randint(2*t, 5*t)
        closure = RNG.randint(0, 2*H)
        m0 = RNG.randint(2, H)
        start = RNG.randint(0, 20*t)
        first = start + m0
        target = first + sib - closure
        rp = RNG.randint(-eps, eps)
        count = RNG.randint(8*eps, 12*eps)
        for sign in (-1, 1):
            # sign +1 is a decrement off a maximum baseline.
            end = target + sign*RNG.randint(4*eps, 5*eps)
            assert end > start+t
            change = sign*(end-target-rp)
            assert 3*eps <= change <= 6*eps <= count
            left = rp - (end-first) + sign*change
            assert left + sib == closure
            # Explicitly realize the signed change in count unit pairs.
            old = count*(3 if sign > 0 else 2)
            realized = (count-change)*(3 if sign > 0 else 2) + change*(2 if sign > 0 else 3)
            assert old - realized == sign*change
            assert end-first >= old
            C["exact sibling sum hits"] += 1


def profile_grid():
    # Use finite, compressed constants satisfying 3*child < gap and
    # one elementary parent grid. Verify the charging rule at every offset.
    for M in range(1, 7):
        for t in range(12, 80):
            L = 4*M*t
            child = t//8
            for x in range(L//2+1):
                for a in (x, x+M*t-t//2):
                    b = a+t//2
                    assert b <= L
                    start = (a//child+1)*child
                    assert a < start and start+child < b
                    C["strict vacant children"] += 1
    # Nested color entry pattern and isolated exceptions suffice to
    # determine a common participant, without recording the entire palette.
    for _ in range(170):
        n, s = RNG.randint(10, 60), RNG.randint(2, 6)
        marked = {RNG.randrange(n) for _ in range(s)}
        palette = [RNG.randrange(n+1) for _ in range(s)]
        for _ in range(20):
            D = 0
            F = set()
            for j in range(n):
                F.update(i for i, t in enumerate(palette) if t == j)
                if F and j not in marked:
                    D = RNG.choice(tuple(sorted(F)))
                    assert palette[D] <= j
                C["profile tests"] += 1


def constants():
    for B in range(1, 80):
        for den in (1, 2, 5, 19, 101):
            c = F(1, den)
            gamma = c/(6*B)
            rho = gamma/100
            C1 = 2+12/c
            beta = rho/(2*C1)
            assert C1*beta < 3*rho < 6*rho < gamma-C1*beta
            for M in (6, 7, 16, 80):
                K = int(100*M/beta)+1
                assert beta > 12*M/K
                assert (M-1)*F(1, K)+rho/10 < rho
                C["interpolation threshold rows"] += 1
    D = [0, 0]
    for s in range(2, 241):
        D.append(D[-1]+2**(s-2)*(D[-2]+1))
        assert (2*D[-1]+2).bit_length() <= s*s//4+2*s+2
        C["plain palette recurrence"] += 1


if __name__ == "__main__":
    references()
    nesting()
    offset_hits()
    profile_grid()
    constants()
    for k, value in sorted(C.items()):
        print(k, "=", value)
    print("PASS finite gap, integer offset, and profile tests. No asymptotic certification.")
