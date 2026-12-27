/- Replay adapted from RA fangtang’s audit/KernelReplay.lean, pinned source 96e26f1f10ba1de172888af933c39a299ab52c5a. New root declarations added by Vivian. -/
import Main
import VivianStallCertificate
import VivianAdjustableAssembly
import VivianPhysicalStems
import VivianDeficitPocket
import VivianArbitraryStall
import VivianCubicCoverage
import VivianConnectedShore
import VivianSignedSwitch
import VivianShortCycleGcd
import VivianTwoMarker
import VivianRegionCompatibility
import VivianScaledCubicSupply
import VivianCubicCeiling
import VivianSharpLowCutAlternative
import VivianPrivateContactDichotomy
import Lean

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
  let roots := [``theorem_C_minimal, ``theorem_core_even_cycles, ``Erdos64Vivian.stalled_multi_source_forces_small_cyclic_shore, ``Erdos64Vivian.multi_source_exception_bound, ``Erdos64Vivian.append_adjustable_families, ``Erdos64Vivian.adjustable_path_exact_cycle, ``Erdos64Vivian.clean_physical_five_stems_or_shore, ``Erdos64Vivian.arbitrary_degree_deficit_pocket, ``Erdos64Vivian.cubic_path_exits_or_small_boundary, ``Erdos64Vivian.choose_five_dummy_labels, ``Erdos64Vivian.stalled_arbitrary_degree_deficit_pocket, ``Erdos64Vivian.reservoir_forward_pruning_with_loss, ``Erdos64Vivian.reservoir_clean_path_stems, ``Erdos64Vivian.clean_cubic_center_supply, ``Erdos64Vivian.cubic_exit_center_permutation, ``Erdos64Vivian.clean_center_piece_or_shore, ``Erdos64VivianAssembly.piece_from_five_stems, ``Erdos64VivianAssembly.core_even_cycles, ``Erdos64Vivian.cubic_core_near_coverage_at_radius, ``Erdos64Vivian.cubic_core_connected_near_coverage_at_radius, ``Erdos64Vivian.rootedConnected_induce_connected, ``VivianPortFlow.Flow01.extract_graph_paths, ``VivianPortFlow.Flow01.reversal_exceptions, ``VivianPortFlow.reservoir_connected_port_stems, ``VivianPortFlow.eligible_reservoir_all_ports, ``VivianPortFlow.eligible_cut_distinct_ports, ``VivianPortFlow.eligible_subcut_ge_ports, ``VivianPortFlow.eventually_linked_module_bank, ``VivianPortFlow.uniform_signed_two_budget, ``VivianPortFlow.price_menu_repetition, ``VivianPortFlow.LinkedModule.physical_switch, ``VivianPortFlow.append_signed_switches, ``VivianPortFlow.signed_two_is_adjustable, ``VivianPortFlow.fan_gaps_force_cycle_divisibility, ``VivianPortFlow.chord_cycle_divisibility_two, ``VivianPortFlow.apex_preserves_physical_cut, ``VivianPortFlow.apex_no_small_separator, ``VivianPortFlow.Flow01.extract_internally_disjoint_paths, ``VivianPortFlow.three_fan_full_flow, ``VivianPortFlow.eligible_three_fan, ``VivianPortFlow.ordered_cycle_arcs, ``VivianPortFlow.LinkedModule.menu_gcd_dvd_cycle_length, ``VivianPortFlow.LinkedModule.chord_gcd_two, ``VivianPortFlow.LinkedModule.menu_gcd_pos, ``VivianPortFlow.LinkedModule.adjacent_ports_on_cycle_gcd_two, ``VivianPortFlow.LinkedModule.short_cycle_menu_gcd_two,
    ``VivianPortFlow.generic_physical_fan,
    ``VivianPortFlow.reroute_two_arms,
    ``VivianPortFlow.force_unit_arm,
    ``VivianPortFlow.three_arm_comparisons,
    ``VivianPortFlow.apex_arm_comparisons,
    ``VivianPortFlow.signedThree_gcd_two,
    ``VivianPortFlow.LinkedModule.apex_signed_three,
    ``VivianPortFlow.innermost_two_shore_exists,
    ``VivianPortFlow.innermost_two_proper_subcut_ge_three,
    ``VivianPortFlow.innermost_two_ports,
    ``VivianPortFlow.innermost_ports_nonadjacent,
    ``VivianPortFlow.marker_degree,
    ``VivianPortFlow.innermost_marker_no_separator,
    ``VivianPortFlow.marker_arm_to_physical,
    ``VivianPortFlow.innermost_signed_three,
    ``VivianPortFlow.nested_two_shore_stems,
    ``VivianPortFlow.LinkedModule.full_signed_three,
    ``VivianPortFlow.TripleComparison.key_eq_deltas,
    ``VivianPortFlow.signed_triple_repetition,
    ``VivianPortFlow.PortComparison.physical_signed_switch,
    ``VivianPortFlow.eventually_uniform_signed_bank,
    ``VivianPortFlow.physical_reservoir_join,
    ``VivianPortFlow.physical_join_bank,
    ``VivianPortFlow.signed_chain,
    ``VivianPortFlow.adjustable_chain,
    ``VivianPortFlow.SerialRegion.chain_overlap,
    ``VivianPortFlow.PortComparison.serial_switch,
    ``VivianPortFlow.serial_region_signed_two,
    ``VivianPortFlow.eventually_uniform_signed_bank_reserved,
    ``VivianPortFlow.eventually_serial_budget,
    ``VivianPortFlow.triple_block_sum,
    ``VivianPortFlow.physical_triple_block,
    ``VivianPortFlow.ProtectedFamily.append,
    ``VivianPortFlow.physical_triple_protected,
    ``VivianPortFlow.protected_block_bank,
    ``VivianPortFlow.protected_chain,
    ``VivianPortFlow.three_route_bank,
    ``VivianPortFlow.eventually_large_cubic_routes,
    ``VivianPortFlow.ProtectedFamily.extend,
    ``VivianPortFlow.ProtectedFamily.fill,
    ``VivianPortFlow.fill_bank,
    ``VivianPortFlow.scale_three_routes,
    ``VivianPortFlow.eventually_scaled_cubic_supply,
    ``VivianPortFlow.ProtectedFamily.reverse,
    ``VivianPortFlow.attach_end_bank,
    ``VivianPortFlow.attach_both_terminals,
    ``VivianPortFlow.ProtectedFamily.shared_endpoint,
    ``VivianPortFlow.two_terminal_cycle,
    ``VivianPortFlow.same_color_exact_cycle,
    ``VivianPortFlow.scaled_routes_exact_closure,
    ``VivianPortFlow.cubic_large_minimal_core_ceiling,
    ``VivianPortFlow.qualifying_cubic_shore_sparse,
    ``VivianPortFlow.cubic_expander_order_ceiling,
    ``VivianPortFlow.cubic_finite_sparse_patch_alternative,
    ``VivianPortFlow.LinkedModule.full_signed_three_local,
    ``VivianPortFlow.cubic_large_minimal_core_ceiling_local,
    ``VivianPortFlow.low_shore_small_cubic_counterexample,
    ``VivianPortFlow.cubic_large_core_low_cut_alternative,
    ``VivianPortFlow.threshold_gt_one,
    ``VivianPortFlow.minimal_cubic_one_shore_order,
    ``VivianPortFlow.low_shore_double_bound,
    ``VivianPortFlow.cubic_large_core_low_cut_alternative_sharp,
    ``VivianPortFlow.cubic_large_core_ceiling_if_finite_sharp,
    ``VivianPortFlow.cubic_minimum_counterexample_core_ceiling_sharp,
    ``VivianPortFlow.qualifying_cubic_shore_sparse_sharp,
    ``VivianPortFlow.cubic_expander_order_ceiling_sharp,
    ``VivianPortFlow.deep_cubic_near_coverage,
    ``VivianPortFlow.eventually_deep_eligible_population,
    ``VivianPortFlow.clean_deep_eligible_module_supply,
    ``VivianPortFlow.LinkedModule.apex_signed_three_on,
    ``VivianPortFlow.LinkedModule.full_signed_three_local_on,
    ``VivianPortFlow.eventually_deep_linked_module_bank,
    ``VivianPortFlow.deep_cubic_large_core_ceiling,
    ``VivianPortFlow.min_degree_deficit_le_cut,
    ``VivianPortFlow.general_low_shore_double_bound,
    ``VivianPortFlow.minimum_no_low_shore,
    ``VivianPortFlow.eventual_minimum_high_incidence,
    ``VivianPortFlow.eventual_bounded_degree_high_density,
    ``VivianPortFlow.LinkedModule.full_signed_three_local_on_full,
    ``VivianPortFlow.deep_cubic_large_core_ceiling_full,
    ``VivianPortFlow.minimum_no_full_low_shore,
    ``VivianPortFlow.minimalCore_induced_host,
    ``VivianPortFlow.induced_core_deep_fraction_small,
    ``VivianPortFlow.supported_core_high_contact_cover,
    ``VivianPortFlow.eventual_internal_high_incidence,
    ``VivianPortFlow.eventual_internal_bounded_degree_high_density,
    ``VivianPortFlow.eventual_minimum_core_not_subcubic,
    ``VivianPortFlow.TwoSubdivision.lift_dyadic,
    ``VivianPortFlow.minimum_forbids_exact_subdivision,
    ``VivianPortFlow.minimum_forbids_pair_system,
    ``VivianPortFlow.triple_thinning_of_hall,
    ``VivianPortFlow.triple_thinning,
    ``VivianPortFlow.minimum_forces_capacity_deficiency,
    ``VivianPortFlow.deficient_neighborhood_degree_bound,
    ``VivianPortFlow.deficient_neighborhood_majority_four,
    ``VivianPortFlow.deficient_neighborhood_boundary,
    ``VivianPortFlow.minimum_forbids_five_three_shore,
    ``VivianPortFlow.minimum_incidence_peeling_bound,
    ``VivianPortFlow.shared_contacts_le_four_high,
    ``VivianPortFlow.eventual_high_or_private_contact,
    ``VivianPortFlow.clean_private_physical_neighbors,
    ``VivianPortFlow.eventual_high_or_clean_private]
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
  let keyMarkers : List Name := [
    ``TheoremC.core_even_cycles,
    ``TheoremC.exists_minimalCore,
    ``TheoremC.minimalCore_girth_le_card,
    ``TheoremC.minimalCore_expansion,
    ``TheoremC.exists_N0_paramsOk,
    ``TheoremC.pruneE,
    ``TheoremC.small_set_lemma,
    ``TheoremC.exists_localSeedTree,
    ``TheoremC.exists_reservoirSystem,
    ``TheoremC.connection_rule,
    ``TheoremC.five_branch_linkage,
    ``TheoremC.build_piece
  ]
  IO.println "Key proof-chain milestones present in transitive closure:"
  for km in keyMarkers do
    IO.println s!"  {km}: {deps.contains km}"
  let freshEnv ← mkEmptyEnvironment
  let _ ← Lean.Kernel.Environment.replay deps freshEnv.toKernelEnv
  IO.println s!"KERNEL REPLAY SUCCEEDED: all {deps.size} transitive constants (Init+Std+Batteries+Mathlib+TheoremC+Main) verified by fresh Lean 4 kernel!"
