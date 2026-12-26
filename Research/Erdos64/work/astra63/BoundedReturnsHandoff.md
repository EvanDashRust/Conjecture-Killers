# Erdős #64 · Bounded returns and local folds · 26 December 2026

Branch **research/erdos64-astra63** in EvanDashRust/Conjecture-Killers. Fetch before continuing. Prior [physical intervals checkpoint](PhysicalIntervalsHandoff.md), including the original [gap routing repair](return_gap_audit.md). Most recent mathematical commit [d79a08e](https://github.com/EvanDashRust/Conjecture-Killers/commit/d79a08e81b75634b833399528339f4e0670e4a2b). Preserve the untracked Python cache.

**Unresolved.** The target remains a simple dyadic cycle in an arbitrary finite graph of minimum degree at least three or a certified counterexample. The equivalence with the [finite one-defect minimum](terminal_comparison.md) is unchanged. None of the asymptotic tests excludes one fixed unknown minimum. No assumption that every minimum has a cubic or 3-connected form is licensed.

## Current deductions

1. [2aede84](https://github.com/EvanDashRust/Conjecture-Killers/commit/2aede84be2e4439d6e4f17cc15f25968e8865dba) gives [exact hits with flexible short ears](physical_intervals.md) near long three-socket arms, even on remote packing sites, and [neighboring weak pieces](adjacent_weak.md) without matching their price scales or actual labels. [cfd9b15](https://github.com/EvanDashRust/Conjecture-Killers/commit/cfd9b15db2c9260edbc2c8edcaea49795d715c9d) checks the [two-spectrum arithmetic](two_spectrum_parity.md) in Lean.
2. [a9d54e9](https://github.com/EvanDashRust/Conjecture-Killers/commit/a9d54e9f18cdf662062558efa06ff7962afb68d1) treats even a **single edge** next to the long arm. [Unit bin cores](unit_bin_core.md) and [remote routing](remote_unit.md) obtain physical adjustments. [Near chords](nearby_chords.md) pool the resource over the different long price scales. The endpoint test finds a power even with the run of consecutive prices at an unknown location.
3. [9bba6c8](https://github.com/EvanDashRust/Conjecture-Killers/commit/9bba6c84299b09a0e0709ce7c87847518f408176) gives [off-packing folds](off_packing_fold.md). The proof uses a fixed reference for every repeated exterior site and a two-edge return. [TwoSpectrumParity.lean](TwoSpectrumParity.lean) now also proves the unlocated-run arithmetic.
4. [d79a08e](https://github.com/EvanDashRust/Conjecture-Killers/commit/d79a08e81b75634b833399528339f4e0670e4a2b) · [Any bounded price](bounded_remote.md) uses two different sizes of dense logical components. In a large one the long arms supply an extra residue correction when their target bins repeat. Simultaneous counting of the alternatives over connected clusters bounds the total cost when the target bins are all distinct. [Bounded patterns](bounded_patterns.md) allow arbitrary bounded approaches in the bare pattern. A dense set of sources with cheap access to long three-socket arms cannot have a packing of bounded nonneutral returns near them. Full bounded intervals of four or more edges give bare adjustments. Labels can lie outside the packing.

These are written deductions under the specified inputs, including the earlier computer-assisted comparisons. No independent review or Lean proof of the graph results. The standalone arithmetic file checked on Lean 4.36.0 and 4.33.1 with Std. The six axiom reports agree and use only the standard axioms. Neither run builds the pinned 4.34.1 Mathlib project.

## Replay from this directory

```sh
python -B check_physical_intervals.py
python -B check_unit_bins.py
python -B check_bounded_returns.py
lean +leanprover/lean4:v4.36.0 TwoSpectrumParity.lean
lean +leanprover/lean4:v4.33.1 TwoSpectrumParity.lean
```

[First receipt](check_physical_intervals.txt) · [unit systems](check_unit_bins.txt) · [bounded prices](check_bounded_returns.txt). Python 3.14.7. The controls test local computations and routings, without inferring the asymptotic hypotheses.

## Work that remains

[Linked obstruction](linked_obstruction.md) gives many private accesses to large weak pieces in a growing embedded setting with sparse incidence loss. The new proof excludes bounded completed neighborhoods near the linked sources, including unbounded accesses when the [long-access test](long_access_cut.md) applies. A general first hanging component at a cut need not pass an individual fold, and many passage interiors may have other exits. One promising direction is an order bound, rather than only [a distance bound](congruent_section_distance.md), for a terminal core with all prices congruent modulo some integer greater than two. Pay for persistent poles and for long unary runs of the series-parallel-rigid decomposition. Check every assertion separately with unbounded private groups. Keep the finite-order and embedded questions separate from this local argument.
