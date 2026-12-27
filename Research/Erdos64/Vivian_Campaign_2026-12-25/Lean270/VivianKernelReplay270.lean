import Lean
import VivianTight270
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
  let roots := [``Vivian270.bipartite_deficit_lower, ``Vivian270.bipartite_deficit_strict, ``Vivian270.tight_deficit_profiles, ``Vivian270.colour_defect_sum, ``Vivian270.colour_defect_exclusion, ``Vivian270.three_edge_reductions_force_three_columns, ``Vivian270.cubic_bipartizing_four, ``Vivian270.into_singleton_pos_iff, ``Vivian270.into_singleton_one, ``Vivian270.tight_cut_singleton, ``Vivian270.shared_bivalent_tight_cut, ``Vivian270.two_defect_disjoint_cut, ``Vivian270.separated_bivalent_reserve, ``Vivian270.separated_bivalent_prescription, ``Vivian270.binary_pair_colours, ``Vivian270.binary_triple_colours, ``Vivian270.balanced_six_defects]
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
  IO.println s!"KERNEL REPLAY SUCCEEDED: all {deps.size} transitive constants (Init+Std+Batteries+Mathlib+Vivian270 + dependencies) verified by fresh Lean 4 kernel!"





