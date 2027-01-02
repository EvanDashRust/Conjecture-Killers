"""Replay the quantitative controls. Optional C and Node.js certificates."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import argparse
import difflib
import subprocess
import sys


HERE=Path(__file__).resolve().parent
CORE=["check_clean_boundary","check_two_events","expander_checks",
      "expander_power_checks","radial_check","radial_cycle_check","shared_check",
      "check_ambient_extremal","check_basis_moment","expander_fan_checks",
      "radial_pole_check","shared_extremal_check","shared_fold_check",
      "shared_components_check","check_minimum_support","expander_quotient_checks",
      "radial_five_check","radial_filtration_check","shared_turns_check",
      "check_signed_power","expander_binary_checks","radial_marked_check",
      "shared_pairing_check","shared_cut_returns_check","shared_escape_check","expander_switch_checks",
      "check_bonds","check_price_batches","check_gap_support",
      "radial_labels_check","radial_hex_check","radial_cells_check","radial_cells_audit",
      "shared_activation_check","shared_private_check","shared_rotations_check","shared_transfer_check",
      "check_uniform_band","expander_chain_checks","expander_groups_checks","radial_local_check","radial_uniform_check",
      "shared_margin_check","shared_margin_damage_check","shared_margin_stationary_check",
      "check_square_ears","expander_two_prices_checks","radial_uniform_all_check",
      "radial_uniform_hall_check","shared_margin_slope_check","shared_margin_transport_check",
      "shared_margin_width_check","radial_uniform_serial_check",
      "radial_uniform_turn_check","radial_uniform_catalogue_check","shared_mark_checks",
      "check_boundary_turns","check_residue_basis",
      "check_ratio_frames","expander_ear_checks","expander_projection_checks",
      "expander_visit_checks","radial_uniform_burst_check","radial_uniform_depth_check",
      "radial_uniform_detour_check","shared_label_check","shared_mark_rate_check",
      "shared_weighted_check","expander_growth_checks","radial_uniform_components_check",
      "radial_uniform_gap_check","shared_gap_checks",
      "opposing_controls","expander_slab_checks","radial_uniform_lock_check",
      "radial_uniform_support_check","shared_signed_service_check",
      "expander_width_checks","radial_uniform_inverse_check","shared_tree_moment_check","shared_tree_descent_check",
      "square_trace_check","radial_exchange_check","expander_terminal_checks","shared_tree_contacts_check",
      "shared_tree_carriers_check","radial_return_check",
      "central_gap_check","union_check","radial_packet_check","expander_compact_checks",
      "shared_fractional_cells_check","shared_tree_joints_check","shared_longest_check",
      "expander_cubic_checks","minor_checks","radial_central_check","shared_circular_check","expander_joint_checks",
      "expander_front_checks","mass_check","quotient_check","radial_grid_check",
      "shared_ten_verify","shared_fourteen_verify","shared_eighteen_verify","terminal_partition_check",
      "expander_colored_checks","expander_edge_tail_checks","expander_front_rank_checks",
      "free_label_check","label_topology","radial_release_check","radial_spine_check",
      "shared_endpoint_check","shared_sparse_torso_check",
      "cycle_relation_check","expander_cut_checks","expander_window_checks","exterior_check",
      "radial_cut_check","radial_metric_check","radial_rank_projection_check","shared_fat_check",
      "shared_growth_check","shared_power_check","trace_check","two_shores_check",
      "inversion_check","expander_arm_checks","expander_foot_checks","expander_scale_checks",
      "full_mass_check","rail_revisit_check","radial_incidence_check","radial_joint_check",
      "shared_density_check","shared_five_check","shared_label_images_check","shared_whole_check",
      "nested_check","expander_cover_checks","radial_exterior_check","radial_banks_check",
      "interval_check","cheap_check","expander_sphere_checks","radial_contact_check",
      "radial_cover_gap_check","shared_fair_check","shared_short_fan_check","shared_weighted_spheres_check",
      "price_difference_check","radial_thin_check","shared_cheap_check","radial_rung_check",
      "leviathan_mixed_check","leviathan_high_check","restart_check","expander_route_checks",
      "radial_level_check","radial_mass_check","radial_stretch_check","shared_leviathan_check",
      "expander_hub_checks","leviathan_turn_check","radial_path_rate_check","radial_signed_rate_check",
      "shared_dense_check","shared_even_check","shared_geodesic_check","shared_geodesic_packing_check",
      "restart_rate_check","radial_jump_check","shared_cactus_check","expander_ear_bill_checks",
      "jump_cover_check","radial_local_prices_check",
      "jump_switch_check","shared_jump_check","expander_restart_controls","radial_apex_modulus_check",
      "physical_terminal_check","shared_jump_exits_check","expander_jump_hub_check","radial_apex_arms_check","shared_jump_actual_check",
      "metric_damage_check","metric_jump_check","metric_prior_check","shared_jump_proper_check","expander_terminal_slab_checks","expander_metric_checks","radial_affordable_check",
      "ear_residual_check","activation_check","expander_ladder_checks","expander_mesh_checks",
      "radial_sparse_check","radial_four_check","radial_signed_geometry_check","radial_private_bypass_check",
      "radial_nested_check","shared_anchor_check","shared_anchor_cut_check","shared_anchor_matching_check",
      "shared_anchor_hub_check","shared_anchor_portal_check","shared_anchor_rank_check",
      "activation_band_check","shared_anchor_return_check","shared_anchor_landing_check","expander_rank_exits_check","radial_angular_check","radial_interior_check",
      "metric_price_power_check","expander_activation_many_check","expander_width_diameter_check","radial_contact_sums_check","radial_prefix_service_check","radial_active_return_check","shared_anchor_palette_check","shared_anchor_regions_check","shared_power_cut_check","shared_power_regions_check",
      "cell_turns_check","metric_channel_check","shared_power_obstruction_check","expander_ladder_obstruction_check","shared_metric_hubs_check","shared_metric_screens_check","expander_minimum_ears_check","radial_active_augmentation_check","radial_angular_labels_check","radial_receiver_growth_check","expander_channel_check",
      "cell_clip_check","width_cycle_check","expander_degree_check","radial_damage_check","radial_forest_damage_check","radial_shared_prices_check","radial_width_damage_check","radial_degree_width_check","shared_cell_diameter_check","shared_cell_portals_check","shared_metric_angles_check",
      "expander_damage_check","shared_cell_compact_check",
      "width_ladder_check","port_depth_check","expander_terminal_trial_check","radial_common_arms_check","shared_far_depth_check","shared_far_fold_check","shared_far_reanchor_check",
      "port_transition_check","radial_terminal_fan_check","shared_cell_count_check",
      "angle_restart_check","port_induced_width_check","expander_ring_checks","radial_terminal_paths_check","shared_cell_count_global_check","shared_cell_transition_check","shared_port_return_check","shared_port_recursion_check","shared_port_weighted_check",
      "angle_puncture_check","signed_halving_check","radial_angle_fan_check","shared_port_linear_check","shared_port_mixed_check","expander_port_pressure_check",
      "timed_linkage_check","expander_bag_checks","expander_fan_choices_check","radial_angle_compact_check","radial_angle_rail_check","radial_fan_dual_check","shared_port_runs_check",
      "edit_target_check","expander_timed_gates_check","radial_light_blocks_check","shared_port_forest_check",
      "timed_descent_check","expander_wired_check","shared_rank_three_check","shared_rank_arms_check",
      "expander_renewal_check","radial_light_star_check",
      "expander_local_reuse_check","radial_light_cuts_check","radial_light_descent_check","shared_rank_clock_check","shared_rank_exposure_check",
      "radial_angle_threshold_check","edit_prices_check","timed_prices_check",
      "expander_actual_lows_check","shared_rank_colors_check","shared_rank_rate_check",
      "expander_compact_tail_check","colored_savings_check","mixed_savings_check","timed_focus_check","radial_extreme_check",
      "expander_low_tail_check","shared_damaged_descent_check","shared_edit_reserve_check","shared_full_clock_check","radial_aligned_check",
      "return_volume_check","clock_core_check","timed_hanging_check","expander_donor_check","radial_turn_scale_check","shared_clock_chords_check",
      "expander_rail_density_check","expander_root_check","puncture_local_check","puncture_rigid_check","radial_time_dual_check","shared_clock_tripods_check","shared_clock_overlap_check","shared_clock_aligned_check",
      "expander_ladder_ranges_check","expander_ladder_promotion_check","cycle_promotion_check","ladder_all_ranks_check","cycle_local_groups_check","variation_routing_check","variation_lower_check","puncture_prices_check",
      "expander_private_turns_check","radial_ap_check","expander_ap_losses_check","shared_clock_images_check","shared_clock_owner_check","shared_clock_service_check","shared_clock_straddlers_check",
      "variation_pressure_check","ap_terminal_check","ap_half_exits_check","expander_ap_gallai_check","expander_ap_images_check","radial_ap_expander_check",
      "ap_mass_check","shared_rigid_marks_check","shared_body_width_check","shared_two_track_clock_check","shared_subpower_cycle_check","shared_ordinary_cycle_check",
      "ap_panels_check","expander_ap_returns_check","expander_ap_free_check","radial_ap_donors_check","shared_hierarchy_check","shared_advances_check","shared_linear_cycle_check",
      "path_sections_check","path_receiver_check","radial_ap_start_check","expander_ap_poles_check","shared_cubic_load_check","shared_cubic_return_check","shared_positive_windows_check","shared_plain_donors_check","shared_plain_cycle_check",
      "path_spread_check","shared_plain_tripods_check","shared_plain_alignment_check","expander_ap_parity_check",
      "path_spoke_profile_check","path_colors_check","ap_rise_check","expander_ap_names_check",
      "path_folds_check","shared_pair_graph_check","shared_colored_spread_check","shared_proper_power_check","shared_covered_star_check","shared_rooted_spread_check","expander_ap_external_check","radial_ap_joints_check",
      "shared_intersecting_cycle_check",
      "expander_ap_uncross_check","expander_ap_span_check","ap_antichain_check","ap_grid_check",
      "ap_diameter_check","radial_activation_anchor_check","shared_full_receiver_check","shared_proper_aggregate_check","shared_short_menus_check",
      "expander_local_modulus_check","radial_gap_collars_check","shared_compact_load_check","shared_damaged_diameter_check","shared_short_congruence_check",
      "bank_all_prices_check",
      "expander_reserve_check","expander_sparse_check","common_price_check","four_landings_check","shared_joint_price_check",
      "shared_damaged_paths_check",
      "radial_path_volume_check",
      "measured_blocks_check","radial_relative_volume_check","shared_three_orders_check",
      "expander_light_check",
      "radial_branch_volume_check","shared_fan_core_check",
      "expander_three_paths_check",
      "fork_rank_check","shared_fan_packing_check","shared_fan_regions_check","expander_near_packing_check",
      "fork_corridor_check","expander_half_layer_check","radial_gate_layers_check","radial_contact_volume_check","shared_shadow_volume_check","shared_pole_phases_check",
      "shared_phase_sum_check",
      "radial_gate_half_check",
      "whole_pole_charge_check","expander_gate_three_check",
      "retained_sites_check",
      "rooted_layer_check",
      "anchored_three_cover_check",
      "marked_cost_only_check","marker_four_check",
      "quarter_loss_check",
      "serial_pressure_check",
      "spread_obstruction_check",
      "rigid_transfer_check",
      "bare_deficit_check",
      "bare_or_row_check"]


def run(script):
    cmd=[sys.executable,"-B",script+".py"]
    if script=="radial_vivian":cmd.append("--full")
    result=subprocess.run(cmd,cwd=HERE,capture_output=True,encoding="utf-8",
                          env=dict(os.environ,PYTHONUTF8="1",OPENBLAS_NUM_THREADS="1"))
    old=(HERE/(script+".txt")).read_text(encoding="utf-8-sig")
    new=result.stdout
    match=not (result.returncode or result.stderr.strip()) and old.strip()==new.strip()
    if not match:
        delta="\n".join(difflib.unified_diff(old.strip().splitlines(),new.strip().splitlines()))
        return False,result.stderr+delta[:2000]
    return True,""


def main():
    arg=argparse.ArgumentParser()
    arg.add_argument("--full",action="store_true")
    arg.add_argument("--jobs",type=int,default=2)
    args=arg.parse_args()
    names=CORE+(["check_shallow_spare","radial_vivian"] if args.full else [])
    failures=0
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        jobs={n:pool.submit(run,n) for n in names}
        for name,j in jobs.items():
            ok,log=j.result()
            print(name,"PASS" if ok else "FAIL",flush=True)
            if not ok:
                failures+=1
                print(log,flush=True)
    print("Replays",len(names),"failed",failures)
    return failures


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    sys.exit(int(bool(main())))
