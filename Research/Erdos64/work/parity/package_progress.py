"""Collect reproducible later checkpoints, keeping their workspace paths."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json

base=Path(__file__).resolve().parents[2]
out=base/'outputs'
groups={
 'work/parity':[
 'ShortCycleQuotient.txt','G78Threefold.txt','SixPoleRing.txt','BicyclicOrbitQuotients.txt','AbelianG78.txt','MixedAbelianNetworks.txt',
 'verify_g78_abelian.py','verify_h15_certificate.py','a7_checked_combinations.json','AbelianH15.txt',
 'verify_short_blocks.py','verify_known_networks.py','cover_seven_census.py','verify_six_pole_ring.py',
 'seven_cover2.json','seven_cover3.json','seven_cover4.json','seven_cover5.json',
 'exoo_g78_correct.g6','g450_fixed.g6','G78_network.json','G450_network.json','pole_covers.py',
 'quotient_network.py','rung_paths.py','parity_search.py','short_cycle_quotient.py','short_cycle_quotient.json','odd_35_8.json',
 'cover_H15_3.json','verify_rank_two.py','orbit_cut_core.py','orbit_bicyclic.py',
 *[f'rank2_{s}.log' for s in 'TBE']],
 'work/constructions':['s3_h15_certificate.json','verify_s3_h15.py','alternating_pentagons.md','PentagonOneTurn.lean'],
 'work/structural':['2026-11-28_even_cycle_gcd.md','2026-11-28_all_odd_wheel.py',
 '2026-11-28_all_odd_wheel_certificates.json','2026-11-28_CubicDensity.lean','2026-11-28_ThreeSpokeBiclique.lean',
 '2026-11-28_orbit_tree.md','2026-11-28_orbit_unicyclic.md','2026-11-28_orbit_general_degree.md',
 '2026-11-28_orbit_phase_check.txt','2026-11-28_OrbitRingPhase.lean','2026-11-28_OrbitProfile.lean','2026-11-28_OrbitCycle.lean'],
 'work/reviewer':['modular_audit.md','modular_certs_verify.py','least_density.md','orbit_junction.md',
 'orbit_junction_ac.py','orbit_phase_facts.py','orbit_phase_facts.log','orbit_phase_facts.json'],
}

groups['work/parity'].extend([
 'AllH7Networks.txt','AbelianG78Checks.lean','abelian_g78_lean.log','generate_g78_checks.py',
 'TwistSpacing.lean','twist_spacing_lean.log','verify_twist_spacing.py','twist_space7_integer.json',
 'verify_twist_boundary.py','twist_boundary_lp.json','twist_boundary_lp.py','twist_spacing_lp.py',
 'twist_spacing.in','generate_spacing_lean.py','make_h7_lean.py'])
groups['work/constructions'].extend(['VoltageBarbell.lean','VoltageTheta.lean','voltage_barbell.md',
 'H7LocalRings.lean','H7LocalRingWitnesses.json'])
groups['work/reviewer'].extend(['h7_bridge_ends.md','h7end_independent.py','h7end.py',
 'h7end5.g6','h7end13.g6','cactus_notes.md','cactus_shared.py','cactus_shared20.json',
 'cactus_shared31.json','cactus_verify.py','cactus_shared31.log','cactus_leaf.py',
 'cactus_ring_language.py','cactus_closure.py','cactus_cherry.py','cactus_missing_stem.py'])
groups['work/structural'].extend(['2026-11-28_two_prime_and_apices.md','2026-11-29_many_prime_bicliques.md',
 '2026-11-28_biclique_rup_check.py','2026-11-28_biclique_final_check.txt','2026-11-28_biclique_proof_replay.py'])
groups['work/structural/biclique_final']=[p.name for p in (base/'work/structural/biclique_final').iterdir() if p.is_file()]

groups['work/parity'].extend(['AllMixedNetworks.txt','BipartitePolynomialDescent.txt','PolynomialRouting.lean',
 'polynomial_routing.log','OddPolygonSelectors.txt','polygon_moment.py','four_port_pairing.py',
 'winding_twist_pair.py','winding_odd.py','winding_all_poles.py','mixed_spacing_probe.py','verify_mixed_spacing.py','mixed_message7.json'])
groups['work/constructions'].extend(['verify_odd_winding.py','odd_winding_geometry.md','odd_winding_independent.json',
 'OddWindingShort.lean','OddWindingGeometry.lean','OddWindingGroup.lean','odd_winding_bridges_audit.md',
 'verify_mixed_local_rings.py','mixed_local_short_rings.json'])
groups['work/structural'].extend(['2026-11-29_overlap_junctions.md','2026-11-29_overlap_routing.py','2026-11-29_overlap_results.txt',
 '2026-11-29_hexagon_routing.py','2026-11-29_cube_obstruction.py','2026-11-29_cube_three_check.txt'])
groups['work/reviewer'].extend(['mod4_odd_obstructions.md','mod12_pinned.py'])

groups['work/parity'].extend(['FeedbackVertexSets.txt','forest_packing.py','forest_packing_leaf.py','forest_extrema.py',
 'forest_flexible.py','forest_paired_routes.py','forest_trees67.py','forest7_joint.py','bipartite_sizes.py',
 'apex_terminal_transfer.py','nonabelian_rectangle.py','nonabelian_intervals.py','class2_rectangle.py'])
groups['work/constructions'].extend(['apex_forest_packing_hand.txt','apex_paired_packing.js','seven_apex_six_leaves.g6',
 'seven_apex_six_eight.js','seven_apex_six_eight_unions.json','seven_apex_center_spokes.js','apex_packing_few_centers.py',
 'apex_packing_paired_independent.py','mixed_selector_two_exceptional.txt','mixed_selector_examples.py','apex_dense_ears.js'])
groups['work/reviewer'].extend(['balanced_parity_bounds.md','trim_parity.py','balanced_root_census.py','balanced_root_audit.py',
 'balanced_root_controls.py','balanced_crosscheck.py','balanced_crosscheck.log','balanced_root_census.c','two_root_seed.py','two_root_seed.c'])
groups['work/reviewer'].extend(p.name for p in (base/'work/reviewer').glob('balanced_root_*.log'))
groups['work/structural'].extend(['2026-11-28_root_seed.c','2026-11-29_periodic_two_rims.md','2026-11-29_two_rims.py',
 '2026-11-29_periodic_arithmetic.py','2026-11-29_six_rim_small.py','2026-11-29_six_rim_small.c','2026-11-29_six_rim_profiles.py'])

groups['work/parity'].extend(['ClassTwoNetworks.txt','NilpotentNetworks.txt','OneApexTransfer.txt','class2_theta.py',
 'class2_local.py','class2_A7_theta.json','class2_H15_theta.json','nilpotent_dumbbells.py','nilpotent_local.py',
 'nilpotent_A7_dyadic.json','nilpotent_H15_dyadic.json','integer_pole_cuts.py','abelian_pole_constraints.py'])
groups['work/structural'].extend(['2026-11-29_nilpotent_dyadic_check.py','2026-11-29_nilpotent_integer_witnesses.json',
 '2026-11-29_class2_local_check.py','2026-11-29_class2_integer_witnesses.json','2026-11-29_algebraic_two_rims.md'])
groups['work/reviewer'].extend(['class2_winding_audit.py','class2_winding_audit.md','nilpotent_dumbbells.md','nilpotent_dumbbells.py',
 'frobenius_weighted.md','frobenius_alternating.py'])
groups['work/constructions'].extend(['ClassTwoSeparation.lean','apex_fixed_deficit_structural.txt'])

if __name__=='__main__':
    dst=out/'StructuralCheckpoint.zip'
    tmp=dst.with_suffix('.tmp')
    with ZipFile(tmp,'w',ZIP_DEFLATED) as z:
        for folder,names in groups.items():
            for name in names:
                p=base/folder/name
                z.write(p,p.relative_to(base))
    tmp.replace(dst)
    f=out/'FiniteCycleBounds.zip'
    with ZipFile(f) as z:has='f6/f6_mark.py' in z.namelist()
    if not has:
        with ZipFile(f,'a',ZIP_DEFLATED) as z:z.write(base/'work/reviewer/f6_mark.py','f6/f6_mark.py')
    for p in [dst,f]:
        with ZipFile(p) as z:assert z.testzip() is None
        print(p.name,p.stat().st_size)
