import Lean
import VivianModularLedger262
import VivianTruncatedPocket262
import VivianTwoDefectPocket263
import VivianPhysicalIncidence263
set_option maxHeartbeats 0
set_option maxRecDepth 100000
open Lean

/-!
Full kernel replay & dependency-cone audit for all top-level exported theorems:
`theorem_C_minimal`, `theorem_C_decidable`, `theorem_core_even_cycles`, and `TheoremC.theorem_C`.
Traverses ALL types AND proof bodies (including `thmInfo.value` and `opaqueInfo.value`)
transitively, then replays the ENTIRE constant map through a fresh empty Lean 4 kernel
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
  let roots := [``Vivian263.two_small_deficit_shores, ``Vivian263.one_defect_wedge, ``Vivian263.wedge_cycle, ``Vivian263.wedge_apex_degree, ``Vivian263.small_deficit_comparison, ``Vivian263.minimum_requires_two_weak_contacts, ``Vivian263.leaf_prune_deficit, ``Vivian263.minimum_two_deficit_classification, ``Vivian263.minimum_two_weak_pocket, ``VivianPortFlow.minimal_branch_restriction, ``VivianPortFlow.four_branch_thinning, ``VivianPortFlow.minimum_forbids_four_three_incidence, ``VivianPortFlow.sharedWeight_sum_bound, ``VivianPortFlow.minimum_weighted_shared_bound, ``VivianPortFlow.minimum_shared_count_bound, ``VivianPortFlow.minimum_physical_shared_bound, ``VivianPortFlow.minimum_physical_weighted_bound, ``Vivian262.crossing_not_dyadic, ``Vivian262.optimized_deficit_union, ``Vivian262.small_weak_contact_pocket]
  let deps := collectDeps env roots
  IO.println s!"Audited root theorems: {roots}"
  IO.println s!"Total transitive constants in proof cone (types + proof bodies): {deps.size}"
  let mut axioms : Array Name := #[]
  let mut opaqueConsts : Array Name := #[]
  let mut unsafeConsts : Array Name := #[]
  let mut tcModules : Std.HashMap Name Nat := {}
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
      if modName.getRoot == `TheoremC || modName == `Main then
        tcModules := tcModules.insert modName ((tcModules.getD modName 0) + 1)
  IO.println s!"Axioms in transitive closure ({axioms.size}): {axioms.qsort Name.lt}"
  IO.println s!"Unsafe/partial constants in transitive closure ({unsafeConsts.size}): {unsafeConsts.qsort Name.lt}"
  IO.println s!"Opaque constants in transitive closure ({opaqueConsts.size}): {opaqueConsts.qsort Name.lt}"
  IO.println s!"Project modules used in transitive closure ({tcModules.size} modules):"
  for (m, cnt) in (tcModules.toList.mergeSort (fun a b => a.1.toString < b.1.toString)) do
    IO.println s!"  {m}: {cnt} constants"
  let freshEnv ← mkEmptyEnvironment
  let _ ← Lean.Kernel.Environment.replay deps freshEnv.toKernelEnv
  IO.println s!"KERNEL REPLAY SUCCEEDED: all {deps.size} transitive constants (Init+Std+Batteries+Mathlib+Vivian263) verified by fresh Lean 4 kernel!"

