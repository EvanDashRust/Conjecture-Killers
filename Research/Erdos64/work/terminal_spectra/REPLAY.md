# Reproducing this supplement

The archive stores the directory hierarchy under work. Start in work/terminal_spectra after extracting it. Python 3.10 or later suffices for the main mathematical certificate readers, which use the standard library. The original runtime was Windows PowerShell with Python 3.14. The two optional SAT discovery programs use python-sat 1.9.dev25 (Glucose 4), with six 1.17.0. The catalog graph6 inputs are included. The independent cover readers require neither a SAT solver nor a native compiler.

Run the following from work/terminal_spectra. The first five commands check the principal new finite ingredients and the terminal pairing countermodel.

```
python verify_hexagon_clauses.py
python verify_rooted_cubic.py
python rooted_weights.py
python check_six_port_barrier.py
python verify_punctured_covers.py
python verify_abelian_heawood.py
python verify_palette_cyclic.py
python coherence_cut.py
python fiber_completion.py
python verify_single_affine.py
python verify_affine_pairs.py
python verify_hard_cap_menus.py
python verify_emulator_data.py
python patch_metric.py
python patch_replacements.py
python verify_all_optima_root.py
python verify_forced_chains.py
python read_chain_ring.py
python verify_absolute.py
python verify_tracker_seam_cycles.py
python seam_transfer.py
python verify_seam_transfer.py
```

verify_affine_pairs.py builds its small C enumerator in a temporary directory. It uses cc on POSIX and the clang shipped in a Lean toolchain on Windows. verify_single_affine.py is pure Python. To repeat the slower independent direct path producer run port_ears.py. The pure Python cover reader replays every degree-three case from the 62 saved literal walks even without compiling check_cyclic_punctures.c. hexagon_implications.py, punctured_heawood.py, coherence_test.py, fano_palette_barrier.py and abelian_relations.py plus abelian_refinement.py regenerate their respective certificates. The programs write their own result JSON in the extracted directory. The original input graph of order 40 is the final record of work/physical_dichotomy/completion_results.json.

For the ancillary triangle-orientation exploration, install python-sat==1.9.dev25 in the runtime, then run triangle_orientation.py 4 6 8 10 12 14 16. The three oriented_caps.py modes are vertex, pair and leaf; see its command-line help. Those searches use the supplied catalogs and store their counts. The positive mathematical results also have stand-alone written proofs. For the tree-anchor negative test use anchor_trees.py. threepole_caps.py checks all sixty closures. These are finite model tests.

The Lean toolchain file pins leanprover/lean4:v4.33.1. With Mathlib at commit 0df444a360eaa60ab8c11dca51a86af692955474 built for that toolchain, run from its root and substitute the absolute path to the extracted source for each argument below. The first two use Std only.

```
lean /path/to/work/terminal_spectra/SixHexagons.lean
lean /path/to/work/terminal_spectra/TerminalArithmetic.lean
lake env lean /path/to/work/constructions/NilpotentBarbell.lean
lake env lean /path/to/work/terminal_spectra/RoutingReplay.lean
```

RoutingReplay.lean is the checkpoint's BipartiteDescent.lean with two axiom-print commands appended. SixHexagons.log and TerminalArithmetic.log give the four literal-geometry and logic declarations and the twelve arithmetic or elementary logical declarations respectively. NilpotentBarbell.log and RoutingReplay.log report the previous transitive dependencies on propext, Classical.choice and Quot.sound. The punctured nilpotent graph theorem uses written graph-cover induction and finite certificate checks. It does not appear as a Lean kernel declaration.

all_optima_root.py reconstructs the complete 10,960-vertex example. verify_all_optima_root.py checks its graph, attachments, optimum costs, hard crossing structure, all dyadic root cycles in its ring core and its literal C32. verify_forced_chains.py checks the module premises directly and writes both 1,024-vertex colorings and the Hamilton witness in forced_chains.json. Its five-scale record is a deterministic compressed construction. The all-orders graph arguments are written proofs.

The root MANIFEST.json gives every other entry's size and SHA-256. The supplement excludes build caches. The reviewed 175,670,255-byte full archive and its 310,424-byte immediate successor are separate checkpoints and need not be rebuilt.
