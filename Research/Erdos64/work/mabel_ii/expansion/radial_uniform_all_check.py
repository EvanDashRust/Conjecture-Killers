"""Uniform cutoff arithmetic, coupled packing exponents and old geometry controls.

Python 3.10+ and NetworkX required. Uses the fixed inputs in ../../astra63.
No writes by this script. Use assertions, not python -O.
"""
import re
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
ASTRA = HERE.parents[1] / "astra63"
C = Counter()


def links():
    for source in (HERE / "radial_uniform_packing.md", HERE / "radial_uniform_all.md"):
        for target in re.findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf8")):
            if "://" in target:
                continue
            name, _, anchor = target.partition("#")
            f = HERE / name
            assert f.is_file(), (source, target)
            if anchor:
                headers = (x.lstrip("# ").lower() for x in f.read_text(encoding="utf8").splitlines()
                           if x.startswith("#"))
                slugs = {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}
                assert anchor in slugs, (source.name, target, slugs)
            C["local references"] += 1


def exponents():
    for s in (F(1, 32), F(1, 9), F(1, 4), F(3, 4), F(4, 5), F(19, 20)):
        for eps in (F(1, 10**5), F(1, 17), F(1)):
            for old in (F(1, 10**9), F(1, 3)):
                mu, tau = min(eps, s/100), s/10
                a = s
                while a < 1:
                    b = min(F(1), (1+tau/2)*a)
                    k = min(tau*mu, old) / 101
                    kept = 1 - tau - 3*k
                    assert 1-a+2*(b-a) < 1-s/2
                    assert kept*(1-mu) > 1-s/2
                    assert 2*k < kept*mu/2
                    assert 2*k < kept*old
                    assert 2*k < tau*mu
                    assert b*(1-tau) < a
                    assert a < b
                    a = b
                    C["finite cycle induction rows"] += 1
                a = s
                while True:
                    chi = min(a/8, old/8)
                    lam = min(eps, chi/4, a/2)
                    psi = min(lam/2, lam*old, lam/3)
                    k = min(psi, lam, a*a, a*old)/101
                    assert 2*chi < old and a-chi > a/2
                    assert lam <= 3*a/4
                    assert k < psi and k < a*old
                    if a >= F(4, 5):
                        C["singleton path batch bases"] += 1
                        break
                    b = (1+s/8)*a
                    assert b < 1
                    assert b*(1-a/4) <= a-a*a/8
                    assert b*(1-a/4+k) < a-k
                    assert (1-a)-(1-5*a/4) == a/4
                    a = b
                    C["finite path induction rows"] += 1
    for A in range(1, 4097):
        j = 100000*(A+1)
        p = F(1, 2*j)
        assert 0 < p < F(1, 2)
        assert 201*A + 1 < j
        assert j > 2000
        assert 2*j - 201*A > 1
        assert F(91,1000) < F(1,10)
        assert F(83,1000)+F(3,10) == F(383,1000)
        xi = p*p / 100
        delta = min(p/3, p*xi/2)
        assert delta > 0 and 2*delta < p and 3*delta <= p
        C["fold scale and tail budgets"] += 1


def replays():
    names = ("polynomial_fragmentation", "local_full_star", "folded_star_cover",
             "local_steiner", "signed_steiner", "polynomial_cycle_packing",
             "block_path_power", "path_packing_cuts", "block_path_packing",
             "terminal_forest_boxes", "all_scale_paths")
    for name in names:
        script = ASTRA / ("check_" + name + ".py")
        io = StringIO()
        with redirect_stdout(io):
            run_path(str(script), run_name="__main__")
        got = io.getvalue().strip().splitlines()
        want = script.with_suffix(".txt").read_text(encoding="utf8").strip().splitlines()
        assert got == want, (name, got, want)
        C["replayed geometric receipts"] += 1
        print(name, "matches", len(got), "recorded lines")


if __name__ == "__main__":
    links()
    exponents()
    replays()
    for label, n in sorted(C.items()):
        print(label, "=", n)
    print("PASS uniform scale controls. Written graph, order and analytic inputs remain separate.")
