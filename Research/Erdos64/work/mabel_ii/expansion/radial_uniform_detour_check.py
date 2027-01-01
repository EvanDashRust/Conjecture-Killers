"""Finite controls for the two logical/physical detour ledgers.

Run with Python 3.10+ and NetworkX. No stationary or limiting assertion
and no growing-order witness search is verified by these checks.
"""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import ceil
from pathlib import Path
from random import Random
import re
from runpy import run_path

HERE = Path(__file__).resolve().parent
ASTRA = HERE.parents[1] / "astra63"
RNG = Random(811102)
C = Counter()


def refs():
    for f in ("radial_uniform_logical.md", "radial_uniform_detour.md"):
        for target in re.findall(r"\]\(([^)]+)\)", (HERE / f).read_text(encoding="utf8")):
            if "://" in target:
                continue
            name, _, anchor = target.partition("#")
            path = HERE / name
            assert path.is_file(), (f, target)
            if anchor:
                headers = (x.lstrip("# ").lower() for x in path.read_text(encoding="utf8").splitlines()
                           if x.startswith("#"))
                slugs = {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}
                assert anchor in slugs, (f, target, slugs)
            C["local references"] += 1


def prices():
    for _ in range(135):
        # Each turn is primitive by a local unit pair and the whole list
        # is independent. Track the true translated integer sum by bitset.
        n = RNG.randint(450, 530)
        M, W, K, d, mask = 0, 0, 0, 0, 1
        for i in range(n):
            a = RNG.randint(1, 4)
            b = RNG.randint(3*a+4, 21)
            T = {0, b-a}
            k = RNG.randrange(b-a)
            T.update([k, k+1])
            T.update(j for j in range(1, b-a) if RNG.randrange(3) == 0)
            prev = mask
            for j in T:
                mask |= prev << j
            W += b-a
            M = max(M, b-a)
            K += len(T)-1
            d += a
        loss = ceil(F(12*M*W, K))
        lo, hi = d+loss, d+W-loss
        frozen = RNG.randint(1, n // 2)
        assert hi > 2*lo+frozen
        assert (mask >> loss) & ((1 << (W-2*loss+1))-1) == (1 << (W-2*loss+1))-1
        point = 1 << (lo+frozen-1).bit_length()
        assert lo + frozen <= point <= hi + frozen
        assert (mask >> (point-d-frozen)) & 1
        C["direct mesh dyadic closures"] += 1
        C["independent arithmetic turns"] += n
    for r in range(1, 30):
        for a in range(1, 20):
            gamma = F(1, a)
            c = F(1, a+3)
            C1 = 2+12/c
            r0 = 100*r/gamma
            tau = min(c, gamma)/(101*C1*r)
            assert tau < F(1, 4)
            assert F(2, 3)+2*r/r0 < 1
            assert gamma/3-2*r/r0-3*C1*tau*r > gamma/8
            assert 2*C1*tau*r < c/3
            C["interpolation margins"] += 1


def gauges():
    for denominator in range(1, 18):
        for oldsize in range(3, 61):
            for count in range(1, 21):
                n = denominator * (oldsize*count+2)
                min_child = ceil(F(n, denominator))
                for common in (0, 1, 2):
                    omitted = min_child+1-common
                    assert oldsize*count <= omitted
                    assert n+1+count*oldsize <= 2*n
                    C["fixed donor budgets"] += 1


def controls():
    for f in ("uncapped_logical", "physical_detour_diverges", "bounded_ratio_surplus",
              "binary_frontier", "weighted_line"):
        path = ASTRA / ("check_" + f + ".py")
        io = StringIO()
        with redirect_stdout(io):
            run_path(str(path), run_name="__main__")
        got = io.getvalue().strip().splitlines()
        expected = path.with_suffix(".txt").read_text(encoding="utf8").strip().splitlines()
        assert got == expected, (path.name, got, expected)
        C["matched earlier receipts"] += 1
        print(f, "matches", len(got), "lines")


if __name__ == "__main__":
    refs()
    prices()
    gauges()
    controls()
    for key, n in sorted(C.items()):
        print(key, "=", n)
    print("PASS numerical and local geometry controls. Written inputs remain separate.")
