import Lean
import VivianMinimalCap267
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
  let roots := [``Vivian267.separator_weak_charge, ``Vivian267.separator_charge, ``Vivian267.split_charge_exact, ``Vivian267.minDef_no_one_cut, ``Vivian267.no_port_free_shore, ``Vivian267.two_cut_charges, ``Vivian267.portClique_no_two_cut, ``Vivian267.reach_failure_split, ``Vivian267.minDef_oneDeletionRoutes, ``Vivian267.portClique_twoDeletionRoutes, ``Vivian267.apex_old_split, ``Vivian267.apex_no_two_cut, ``Vivian267.apex_twoDeletionRoutes, ``Vivian267.exact_two_cut_contacts, ``Vivian267.strict_two_cut_degree_bound, ``Vivian267.deletion_charge, ``Vivian267.strict_two_minDegree, ``Vivian267.strict_two_ports, ``Vivian267.strict_two_ports_nonadjacent, ``Vivian267.effective_paid_identity, ``Vivian267.bivalent_delete_bound, ``Vivian267.bivalent_neighbor_degree_three, ``Vivian267.strict_two_completion, ``Vivian267.side_plus_boundary_charge, ``Vivian267.adjacent_separator_contacts, ``Vivian267.strict_two_cut_degree_four, ``Vivian267.strict_three_minDegree, ``Vivian267.strict_three_ports, ``Vivian267.two_cut_paid_cap, ``Vivian267.raw_paid_cost, ``Vivian267.paid_zero_slack, ``Vivian267.paid_cap_port_exact]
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
  IO.println s!"KERNEL REPLAY SUCCEEDED: all {deps.size} transitive constants (Init+Std+Batteries+Mathlib+Vivian267) verified by fresh Lean 4 kernel!"



