"""Finite arithmetic and dependency controls for the local circumference transfer.

Run with Python 3.10+ from any directory. Does not solve graph-order tests,
run marked-slot termination, or prove the written graph and analytic lemmas.
"""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
from re import findall, sub
from runpy import run_path

HERE = Path(__file__).resolve().parent
ASTRA = HERE.parents[1] / "astra63"
C = Counter()


def local_links():
    for stem in ("reserve", "metric", "power"):
        source = HERE / ("radial_uniform_" + stem + ".md")
        for target in findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf8")):
            if "://" in target:
                continue
            name, _, anchor = target.partition("#")
            f = HERE / name
            assert f.is_file(), (source, target)
            if anchor:
                headers = (x.lstrip("# ").lower() for x in f.read_text(encoding="utf8").splitlines()
                           if x.startswith("#"))
                slugs = {sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}
                assert anchor in slugs, (source, target)
            C["local dependencies and anchors"] += 1


def exponents():
    # Each inequality is affine in beta, nu and theta. The smallest
    # coefficient 20 on lambda/epsilon is used wherever it costs most.
    for b in (F(1, 80), F(1, 137), F(1, 10**30)):
        for v in (b / 1000, min(F(1, 10**8), b / 1001) / 100):
            for th in (v / 10**9, v / 10**13):
                lam = 20 * b
                x = b / 5000
                assert 0 < lam <= F(1, 4)
                assert -lam / 2 + 8 * x < -3 * b
                assert b / 100 - b / 30 < -b / 50 < -18 * x
                assert b / 40 + b / 10 <= b / 8
                assert b / 50 < b / 40
                assert -4 * b + b / 40 < -3 * b
                assert b / 20 + b / 40 < b / 8
                assert -b + b / 20 + b / 40 < -b / 30
                # Distances and stage losses at the actual reserved volume.
                assert -b / 150 + b / 300 < -b / 600
                assert -b / 300 < -b / 600
                assert 2 * b < 1 - b / 600
                assert -b / 1800 < -x
                assert 11 * b / 60 > b / 8
                assert 1 - (2 + F(1, 600)) * b > 1 - 3 * b + b / 8
                # Small variation, large intervals, incidence marks.
                assert v + 3 * th < b / 50
                assert 1000 * (th / 2000) < th
                assert v + b / 8 + 3 * th < 1
                assert F(1, 20) * F(1, 1000) * v > 4 * th
                k = 4 * b + 2 * th
                assert 3 * k - 20 * b <= -b / 50
                assert 3 * k + 3 * b / 4 < 1 - b / 50
                assert 3 * th - b / 150 < 0
                assert 3 * th + 2 * k < 1
                C["coupled exponent corners"] += 1
    # Auxiliary R scale in metric normalization. In units of R,
    # H=(n/D)R^a, J=(n/D)^2 R^b.
    a, b = F(1, 6), F(2, 3)
    assert 0 < 2 * a < b < 1
    assert 4 * F(1, 10000) < F(1, 100)
    assert 2 + 1 < 10  # Q0^2 and (1+K1+log) versus Q0^10 ratio
    for q in range(1, 4097):
        gamma = F(1, 1000 * (q + 1))
        assert 6 * gamma * (q + 1) < 1 - gamma / 3
        C["spacing choices"] += 1


def finite_guards():
    for V in range(8, 65537):
        Vp = V // 4
        w = isqrt(Vp)
        assert w * w <= Vp < V
        assert V / 8 <= Vp
        if w >= 100:
            assert w + 10 < w * w
        C["strict folded cutoffs"] += 1


def closure():
    # Projection arithmetic for independent frequent savings. Enumerate
    # every type through Q on supports taken Q^2 times per type, allowing
    # double capacity on step one. Distinct support is a geometric input.
    for Q in range(1, 11):
        for k in range(1, Q + 1):
            for A in combinations(range(1, Q + 1), k):
                d = gcd(*A)
                mask = 1
                for a in A:
                    for _ in range(Q * Q * (2 if a == 1 else 1)):
                        mask |= mask << a
                for x in range(Q * Q, 2 * Q * Q + 1):
                    assert bool((mask >> x) & 1) == (x % d == 0)
                    C["frequent saving membership tests"] += 1
    # Exhaustive endpoint bounds of the two masks. All d-multiples between
    # the extrema are paid once the genuine cell progression is supplied.
    for Q in range(1, 257):
        L = 1 << (2000 * Q * Q).bit_length()
        for d in range(1, Q + 1):
            low = (Q * Q + d - 1) // d * d
            high = L // (3 * d) * d
            for gap, price in ((9, 8 * L), (18, 16 * L)):
                for left in (L // 4, 3 * L // 4):
                    for right in (L // 4, 3 * L // 4):
                        cost = (gap - 1) * L + 1 + left + right
                        assert (gap - 1) * low <= cost - price <= (gap - 1) * high
                        C["terminal excess endpoints"] += 1


def previous_replay():
    f = ASTRA / "check_physical_circumference_power.py"
    io = StringIO()
    with redirect_stdout(io):
        run_path(str(f), run_name="__main__")
    actual = io.getvalue().strip().splitlines()
    assert actual == f.with_suffix(".txt").read_text(encoding="utf8").strip().splitlines()
    for line in actual:
        label, number = line.rsplit(" ", 1)
        C["earlier replay, " + label] = int(number)


if __name__ == "__main__":
    local_links()
    exponents()
    finite_guards()
    closure()
    previous_replay()
    for key, count in sorted(C.items()):
        print(f"{key} = {count}")
    print("PASS finite arithmetic, reference and earlier synthetic crossing controls")
    print("No first-witness bound or proof-assistant certification.")
