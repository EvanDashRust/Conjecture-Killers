# Lean 4.38.0-rc1 Formalization & Fresh Kernel Replay (`ClarenceLean`)

**Toolchain:** `leanprover/lean4:v4.38.0-rc1`  
**Mathlib pin:** `59eeb892afd065d2c2235b764388c2ea2f47e00b` (exact match to Vivian Pass 263 / 264 on `origin/main`).  
**Fresh kernel replay (`clarence-kernel-replay.log`):**
- **57** audited root theorems across **4** project modules (`442` Clarence declarations, **`20,056`** total transitive constants in types + proof bodies).
- **Axioms in transitive closure (3):** `#[propext, Classical.choice, Quot.sound]`.
- **Unsafe/partial constants:** `0`.
- **Opaque constants (2):** `#[Lean.opaqueId, String.Internal.append]` (Lean core internals, matching Vivian Pass 263).
- **Result:** `KERNEL REPLAY SUCCEEDED` via `Lean.Kernel.Environment.replay`.

## Modules

| File | Lines | Scope |
|---|---:|---|
| [`ClarenceLean/ClarenceCoreDefs.lean`](ClarenceLean/ClarenceCoreDefs.lean) | 727 | Standalone definitions matching `Vivian262`/`Vivian263`/`VivianPortFlow` (`dIn`, `bDef`, `paid`, `weakContacts`, `NoDyadic`, `NoSmaller`, `HasSimpleCycleOfLen`, `TwoSubdivision` + `lift_cycle`/`lift_dyadic`, `wedge` + `one_defect_wedge`, `small_deficit_comparison`, `leaf_prune_deficit`, `minimum_two_deficit_classification`, `optimized_deficit_union`). Verified definitionally identical (`rfl`) via local compatibility check. |
| [`ClarenceLean/ClarenceChevalleyF2.lean`](ClarenceLean/ClarenceChevalleyF2.lean) | 430 | Self-contained elementary multilinear `ZMod 2` polynomial Chevalley–Warning (`chevalley_warning_f2`), idempotence, recursive degree-2 symmetric sum `polyE1AddE2`, and mod-4 characterization `quad_deg_zero_iff`. |
| [`ClarenceLean/ClarenceCWUpgrades.lean`](ClarenceLean/ClarenceCWUpgrades.lean) | 972 | **7 root theorems** (zero weakened hypotheses): `cw0_weighted_bound`, `cw1_weighted_bound`, `cw1_paid_linear_bound`, `linear_minimum_requires_two_weak_contacts`, `linear_minimum_two_weak_pocket`, `edge_minimal_high_degree_bounds` (with the sharpened `4 + m3 + ∑(d-4) ≤ m1`), and `minimal_two_defect_no_cut_vertex`. |
| [`ClarenceLean/ClarenceTruncatedLemmas.lean`](ClarenceLean/ClarenceTruncatedLemmas.lean) | 1068 | **38 root theorems** for modular lemmas from `stable_expander.md`, `bounded_spoke.md`, `nested_power_spokes.md`, and `truncated_transfer.md`: sequential `SimpleGraph` pruning (`pruning_seq_union_bound`, `pruning_union_bound_rel`), doubling rounds (`doubling_rounds_le_log`), `anchorPhi` potential (`two_mul_phi_eq_zero`, `anchorPhi_indep_of_walk`, `walk_length_mod_eq_phi_add`, `modulus_divides_subgraph`, `max_period_divides_subgraph`, `gcd_period_update`), `bounded_spoke` noncrossing collision induction (`small_interval_slack_bound`, `spoke_noncrossing_collision_bound`, `large_interval_three_p_le`, `spoke_sum_bound`, `spoke_collision_pigeonhole`), `dyadic_residue_period` (`orderOf (2 : ZMod g)`), and kernel-checked thresholds (`threshold_8424`, `threshold_8425`, `threshold_8427`, `budget_5621`, `spoke_M_le_256`, `modulus_H_le_5618`, and real-valued `f_ratio_three_2809`). |
| [`ClarenceKernelReplay.lean`](ClarenceKernelReplay.lean) | — | Fresh empty-kernel transitive closure replay & axiom/safety gate (modeled verbatim on `VivianKernelReplay263.lean`). |
| [`build-receipt.log`](build-receipt.log) | — | Full `lake build` output (4,339 jobs, exit 0) including `#print axioms` for every root theorem. |
| [`clarence-kernel-replay.log`](clarence-kernel-replay.log) | — | Full `lake env lean ClarenceKernelReplay.lean` output (`20,056` transitive constants, `KERNEL REPLAY SUCCEEDED`). |
| [`SHA256SUMS`](SHA256SUMS) | — | SHA-256 checksums for all Lean sources and receipts. |

## Scope Boundary (Honest Disclosure)
- These modules formally certify `CW-0`, `CW-1`, linear pocket upgrades, edge-minimal `H/C` bounds, minimal `b ≤ 2` no-cut-vertex, and standalone modular lemmas for `stable_expander.md` / `bounded_spoke.md` / `nested_power_spokes.md` / `truncated_transfer.md`.
- They do **not** Lean-certify the full graph-level reservoir/routing/residual-network assembly of `truncated_transfer.md`, nor Track 1's `CW-2` / Hub-or-Macroscopic-Packing Dichotomy (which currently remain written + adversarially Python-verified in [`../small_core_closures.md`](../small_core_closures.md)).

## Reproduction (Outside Git Working Tree Recommended)

```sh
cp -r Research/Erdos64/work/clarence/Lean /tmp/clarence_lean_repro
cd /tmp/clarence_lean_repro
lake update
lake exe cache get
lake build
lake env lean ClarenceKernelReplay.lean
sha256sum -c SHA256SUMS
```

*(Developed with native parallel subagents and independently verified through a fresh-kernel replay and manual hypothesis audit; zero `sorry`, `admit`, `axiom`, `unsafe`, `partial`, or `native_decide`.)*
