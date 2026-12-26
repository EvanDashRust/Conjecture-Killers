# Erdős #64 · Exact hits from outside intervals · 26 December 2026

Branch `research/erdos64-astra63` in [EvanDashRust/Conjecture-Killers](https://github.com/EvanDashRust/Conjecture-Killers). Starting point [2e2a51c](https://github.com/EvanDashRust/Conjecture-Killers/commit/2e2a51c8950e2081dc7f2da8351a042739b52501) with [return gap handoff](ReturnGapHandoff.md). First new proof commit [2aede84](https://github.com/EvanDashRust/Conjecture-Killers/commit/2aede84be2e4439d6e4f17cc15f25968e8865dba). Fetch the current branch first, preserving local work. The pre-existing untracked Python cache stays outside the commits.

**Status.** The unrestricted problem remains unresolved. No certified counterexample. For the exact finite reduction see [terminal comparison](terminal_comparison.md). A fixed finite one-defect minimum N cannot be sent to infinity. Unbounded sequences of order at most N permit all finite one-defect comparisons in the contradiction. No numerical cutoff results from this convention.

## Results

1. [Gap audit](return_gap_audit.md) corrects the local long-pair route for a target on the spine. The two-arm walk can repeat that target. Use the direct segment to the target for that case. [Rate argument](return_gap_rate.md) retained under its inputs.
2. [Two spectra](two_spectrum_parity.md) turn ordinary gaps g,h and a return of width \(g+h-1\) **of one parity** into an exact hit under the stated range and starting-parity conditions. [Lean proof](TwoSpectrumParity.lean) of this finite arithmetic step only.
3. [Physical intervals](physical_intervals.md) puts two nearby large pieces with thin access in their own ambient graph. This brings the circumference down to their price scale. With sufficiently many private one- or two-step short ears near their packing sources and away from the target bin, the end pair closes at exactly \(D/2\). Short ears can reach distant packing sites. Pair two of them in two fresh bins for one return. The auxiliary partner proving the gap bound need not occur on the final cycle.
4. [Neighboring weak records](adjacent_weak.md) no longer need comparable prices or identical target pairs when the spacer cost is at most three on the packing. Count target runs by overlay. A private short target in the long target bin can occur only at a run end. Outside this bin the new exact hit applies to widely separated price scales. This is in an embedded 3-connected host.

The graph proofs use the previous written and computer-assisted inputs, without an independent referee reading or Lean certification of the graph results. [Finite controls](check_physical_intervals.py) and [receipt](check_physical_intervals.txt) test physical substitutions, the corrected case split, the integer thresholds, and order comparisons. They replayed from the fetched proof commit. From this directory run

```sh
python -B check_physical_intervals.py
lean +leanprover/lean4:v4.36.0 TwoSpectrumParity.lean
lean +leanprover/lean4:v4.33.1 TwoSpectrumParity.lean
```

Both standalone Lean runs succeeded with Std and the standard axiom reports in the arithmetic note. The pinned 4.34.1 Mathlib project was not built.

## Next obstruction

The [linked family](linked_obstruction.md) gives dense private approaches to three-contact pieces. It does not place their entries on consecutive sites. [Long access](long_access_cut.md) already handles bounded independent changes near the sources of the linked family. Investigate how the new unequal-price comparison propagates to a sparse cut with inaccessible joints, especially a short exterior incidence having only one price. Keep actual vertices of a return off every adjusted segment and distinguish its simultaneous choices from any signed cardinality calculation. Neither the embedded-host reduction nor the arbitrary finite minimum follows automatically.
