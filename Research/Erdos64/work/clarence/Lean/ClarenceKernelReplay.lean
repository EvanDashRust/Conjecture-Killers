import Lean
import ClarenceLean
set_option maxHeartbeats 0
set_option maxRecDepth 100000
open Lean

/-!
Full kernel replay & dependency-cone audit for all top-level exported theorems
across `ClarenceCoreDefs`, `ClarenceChevalleyF2`, `ClarenceCWUpgrades`, and
`ClarenceTruncatedLemmas` (modeled verbatim on Vivian Pass 263's
`VivianKernelReplay263.lean`).
Traverses ALL types AND proof bodies (including `thmInfo.value` and
`opaqueInfo.value`) transitively, checks axioms / unsafe / opaque constants,
and replays the ENTIRE constant map through a fresh empty Lean 4 kernel
(`Lean.Kernel.Environment.replay`).
-/

def getConstValue? (ci : ConstantInfo) : Option Expr :=
  match ci with
  | .defnInfo v   => some v.value
  | .thmInfo v    => some v.value
  | .opaqueInfo v => some v.value
  | _             => none

def collectDeps (env : Environment) (roots : List Name) : Std.HashMap Name ConstantInfo := Id.run do
  let mut visited : Std.HashMap Name ConstantInfo := {}
  let mut queue : Array Name := roots.toArray
  let mut idx := 0
  while idx < queue.size do
    let n := queue[idx]!
    idx := idx + 1
    if visited.contains n then continue
    if let some ci := env.find? n then
      visited := visited.insert n ci
      let mut refs : NameSet := {}
      refs := ci.type.getUsedConstants.foldl (·.insert ·) refs
      if let some v := getConstValue? ci then
        refs := v.getUsedConstants.foldl (·.insert ·) refs
      match ci with
      | .inductInfo val =>
        for ctor in val.ctors do refs := refs.insert ctor
        for allName in val.all do refs := refs.insert allName
      | .ctorInfo val =>
        refs := refs.insert val.induct
      | .recInfo val =>
        for allName in val.all do refs := refs.insert allName
        for rule in val.rules do
          refs := rule.rhs.getUsedConstants.foldl (·.insert ·) refs
      | .quotInfo _ =>
        for qn in [``Quot, ``Quot.mk, ``Quot.lift, ``Quot.ind] do
          refs := refs.insert qn
      | _ => pure ()
      for r in refs do
        if !visited.contains r then
          queue := queue.push r
  return visited

#eval show MetaM Unit from do
  let env ← getEnv
  let roots := [
    -- ClarenceCoreDefs
    ``Clarence.optimized_deficit_union,
    ``Clarence.no_four_common_pairs,
    ``Clarence.TwoSubdivision.lift_cycle,
    ``Clarence.TwoSubdivision.lift_dyadic,
    ``Clarence.wedge_cycle,
    ``Clarence.one_defect_wedge,
    ``Clarence.small_deficit_comparison,
    ``Clarence.leaf_prune_deficit,
    ``Clarence.minimum_two_deficit_classification,
    -- ClarenceChevalleyF2
    ``Clarence.chevalley_warning_f2,
    ``Clarence.quad_deg_zero_iff,
    ``Clarence.evalPoly_polyE1AddE2,
    -- ClarenceCWUpgrades
    ``Clarence.cw0_weighted_bound,
    ``Clarence.cw1_weighted_bound,
    ``Clarence.cw1_paid_linear_bound,
    ``Clarence.linear_minimum_requires_two_weak_contacts,
    ``Clarence.linear_minimum_two_weak_pocket,
    ``Clarence.edge_minimal_high_degree_bounds,
    ``Clarence.minimal_two_defect_no_cut_vertex,
    -- ClarenceTruncatedLemmas
    ``Clarence.pruning_boundary_subadd,
    ``Clarence.pruning_seq_boundary_subadd,
    ``Clarence.pruning_union_bound,
    ``Clarence.pruning_union_bound_half,
    ``Clarence.pruning_union_bound_rel,
    ``Clarence.pruning_total_charge_bound,
    ``Clarence.pruning_seq_union_bound,
    ``Clarence.pruning_next_set_bound,
    ``Clarence.doubling_rounds_bound,
    ``Clarence.doubling_rounds_le_log,
    ``Clarence.two_mul_phi_eq_zero,
    ``Clarence.anchorPhi_indep_of_walk,
    ``Clarence.anchorPhi_root_eq_zero,
    ``Clarence.walk_length_mod_eq_phi_add,
    ``Clarence.modulus_divides_subgraph,
    ``Clarence.odd_part_modulus_step,
    ``Clarence.gcd_period_update,
    ``Clarence.max_period_divides_subgraph,
    ``Clarence.small_interval_slack_bound,
    ``Clarence.small_forest_bound,
    ``Clarence.large_pair_count_bound,
    ``Clarence.spoke_noncrossing_collision_bound,
    ``Clarence.large_interval_three_p_le,
    ``Clarence.spoke_sum_bound,
    ``Clarence.nested_power_spokes_large_count,
    ``Clarence.spoke_collision_pigeonhole,
    ``Clarence.dyadic_residue_period,
    ``Clarence.threshold_8424,
    ``Clarence.threshold_8425,
    ``Clarence.threshold_8427,
    ``Clarence.budget_5621,
    ``Clarence.spoke_M_le_256,
    ``Clarence.modulus_H_le_5618,
    ``Clarence.f_gt_six_iff,
    ``Clarence.f_lt_six_iff,
    ``Clarence.f_ratio_three_2809,
    ``Clarence.f_ratio_8425_gt_six,
    ``Clarence.f_ratio_8424_lt_six
  ]
  for r in roots do
    if (env.find? r).isNone then
      throwError s!"Missing root theorem in environment: {r}"
  let deps := collectDeps env roots
  IO.println s!"Audited root theorems ({roots.length}): {roots}"
  IO.println s!"Total transitive constants in proof cone (types + proof bodies): {deps.size}"
  let mut axioms : Array Name := #[]
  let mut opaqueConsts : Array Name := #[]
  let mut unsafeConsts : Array Name := #[]
  let mut clarenceModules : Std.HashMap Name Nat := {}
  for (n, ci) in deps.toList do
    match ci with
    | ConstantInfo.axiomInfo ai =>
      axioms := axioms.push n
      if ai.isUnsafe then unsafeConsts := unsafeConsts.push n
    | ConstantInfo.opaqueInfo oi =>
      opaqueConsts := opaqueConsts.push n
      if oi.isUnsafe then unsafeConsts := unsafeConsts.push n
    | ConstantInfo.defnInfo di =>
      if di.safety != .safe then unsafeConsts := unsafeConsts.push n
    | _ => pure ()
    if let some modIdx := env.getModuleIdxFor? n then
      let modName := env.header.moduleNames[modIdx.toNat]!
      if modName.getRoot == `ClarenceLean then
        clarenceModules := clarenceModules.insert modName ((clarenceModules.getD modName 0) + 1)
  IO.println s!"Axioms in transitive closure ({axioms.size}): {axioms.qsort Name.lt}"
  IO.println s!"Unsafe/partial constants in transitive closure ({unsafeConsts.size}): {unsafeConsts.qsort Name.lt}"
  IO.println s!"Opaque constants in transitive closure ({opaqueConsts.size}): {opaqueConsts.qsort Name.lt}"
  IO.println s!"Project modules used in transitive closure ({clarenceModules.size} modules):"
  for (m, cnt) in (clarenceModules.toList.mergeSort (fun a b => a.1.toString < b.1.toString)) do
    IO.println s!"  {m}: {cnt} constants"
  let allowed : List Name := [``propext, ``Classical.choice, ``Quot.sound]
  for ax in axioms do
    if !allowed.contains ax then
      throwError s!"FORBIDDEN AXIOM IN CLOSURE: {ax}"
  if !unsafeConsts.isEmpty then
    throwError s!"UNSAFE/PARTIAL CONSTANTS IN CLOSURE: {unsafeConsts}"
  let freshEnv ← mkEmptyEnvironment
  let _ ← Lean.Kernel.Environment.replay deps freshEnv.toKernelEnv
  IO.println s!"KERNEL REPLAY SUCCEEDED: all {deps.size} transitive constants (Init+Std+Batteries+Mathlib+ClarenceLean) verified by fresh Lean 4 kernel!"
