# Erdős #64 · Terminal cores and the hanging descent · 26 December

Continue on **research/erdos64-astra63**. Last mathematical commit [c7828e4](https://github.com/EvanDashRust/Conjecture-Killers/commit/c7828e4828b91ab546b0f3f8c8615f49eb90ec4f), after the [bounded returns handoff](BoundedReturnsHandoff.md) and the earlier [gap checkpoint](ReturnGapHandoff.md). Fetch and inspect before working. Leave unrelated local files, including the previously untracked Python cache, alone.

**Status.** No complete proof or certified counterexample. The [one-defect reduction](terminal_comparison.md) remains exact. The new results are written implications under their stated inputs. In particular an unbounded contrary sequence at orders at most N permits finite comparison graphs of any fixed order and \(N=\infty\) inside that argument. It does not give comparisons beyond any specific finite minimum. These graph arguments use previous written deductions and finite calculations, without an independent referee or a formal proof. Only the six arithmetic assertions in [TwoSpectrumParity.lean](TwoSpectrumParity.lean) received new Lean checks in this campaign.

## Beyond the gap estimates

* [Exact adjustment via two ordinary spectra](two_spectrum_parity.md) and [via a run at an unknown price](off_packing_fold.md#an-unlocated-run-with-a-variable-connector). The [gap proof](return_gap_rate.md) is used with [a local route correction](return_gap_audit.md). A second nearby long arm brings the ambient circumference down to the individual scale. [Physical intervals](physical_intervals.md), [remote edges](remote_unit.md), [nearby chords](nearby_chords.md), [arbitrary fixed prices](bounded_remote.md) and [bounded patterns](bounded_patterns.md) supply changes at the **actual** location, subject to their stated hypotheses. In particular an accessible long weak piece excludes a dense packing of bounded nonneutral returns even if their other tips are far away.
* [a5dd254](https://github.com/EvanDashRust/Conjecture-Killers/commit/a5dd2549837d7d338fc12c10bba28c1b0aa732da) · [Order of congruent cores](congruent_core_order.md). For a family of ordinary terminal cores with all prices constant modulo an integer greater than two per core, a total of u marked incidences counted by site and actual exterior label set Y, the total **bare order** is \(O((u+|Y|)\log^8(2T+4))\), with the decoration and physical path bound T there. [Direct contacts](direct_unary.md) uses the short-strand rules and a finite enumeration, including the extra T* shape. [Moving chains](moving_chains.md) separates persistent poles from moving ones. The two folds are different. The closure picks three baseline positions and only needs one matching bit pair.
* [c6cb81b](https://github.com/EvanDashRust/Conjecture-Killers/commit/c6cb81bbe00bb69a989e35948396d3c19e06e80f) · [Small price menus](small_price_menus.md). For prescribed terminal pairs in the full-star setting the total bare order **lacking** a translated menu of diameter at most \(L^{50000}\) and difference gcd one or two is \(O((u+|Y|)L^{12})\), where \(L=\lceil\log_2(2T+4)\rceil\). Mark the last preorder site too. Terminal witnesses at a bad pair, not direct products of overlapping attachments, pay for the small pieces.
* [c7828e4](https://github.com/EvanDashRust/Conjecture-Killers/commit/c7828e4828b91ab546b0f3f8c8615f49eb90ec4f) · [Variable menus](variable_projection.md) let the actual main arm pay for itself in the bin, point and three-tip tests. [Hanging descent](large_hanging.md) continues almost every member of a dense family into a weak piece with access at most \(D^{4/5}\), provided the original maximum first-hit price M tends uniformly to infinity and \(M\ge10(1+\ell)^{4/3}\) for the original access length \(\ell\). This uses the child with largest remaining maximum, the entire prefix including **all** its attachments and the sum of the block circumferences. There is no need for a bounded change at the original source to obtain this extraction.

## Reproduce

From this directory use Python with assertions. The first test is needed in the unary proof. The others here are local controls, not tests of existence at an asymptotic threshold. See the preceding handoff for the earlier commands.

```sh
python -B check_unary_core.py
python -B check_unary_shapes.py
python -B check_small_menus.py
python -B check_descent.py
```

[Unary receipt](check_unary_core.txt) · [independent profile controls](check_unary_shapes.txt) · [decompositions](check_small_menus.txt) · [numerical descent](check_descent.txt). The tests were run with Python 3.14.7.

## Next obstruction

Use [linked obstruction](linked_obstruction.md). In the fast case one can now assume no dense bounded nonneutral returns near the sources. A hanging component that fails its own fold may still give just a weak descendant with substantial access. [Long access](long_access_cut.md) handles arbitrary approaches under the extra bounded-change assumption. Its marked-path pairing can have a rigid main passage with the adjustable part on the third side. A promising test is whether one can isolate a large collection of actual main cores with controlled exposure at their two ends, and charge them with the new menu estimate. Distinguish the maximum in one attachment, the maximum through a bare section, and the bound on **all** paths entering the logarithm. These can have very different sizes. A different finite approach remains essential.
