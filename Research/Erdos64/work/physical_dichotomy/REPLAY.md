# Replaying the physical-cycle checkpoint

The original 175,670,255-byte archive and the previous weighted-descent ZIP are preserved. This additive package contains the new results, their local input graphs, and the dependency sources needed for the listed replays. The workspace root is a projectless research directory without a Git repository. Its Mathlib checkout is clean, detached at `0df444a360eaa60ab8c11dca51a86af692955474`. The pinned toolchain is `leanprover/lean4:v4.33.1`. Python 3.14.7 ran the searches and independent checks. The immutable original archive SHA-256 is `b242719cea12e8f667873063e6427631e6efdf6c5927ce2292c245a302bec4a7`, and the preceding weighted supplement SHA-256 is `d4f751faee7ae3a831f84c8e9b97ed4352ea0ca9f68052baf66a5f5d07f511ae`.

## Independent checks

The validation driver can also check every manifest hash and run the seventeen lightweight replays from a clean extraction. Pass the review ZIP to the bundled validate_review.py script. It needs only standard Python. The archive can be checked without rerunning the native atom census or the search generators.

Unzip the package and run the following commands from its root. These commands use the Python standard library. Assertions must be enabled. The scripts reconstruct the actual physical graph, the local matching problems, or the certificate paths before checking the corresponding result.

```powershell
$stage = 'work/physical_dichotomy'
python "$stage/review/verify_completion.py"
python "$stage/review/verify_strip_eliminations.py"
python "$stage/review/verify_closures.py"
python "$stage/review/check_small_near_cubic.py"
python "$stage/review/check_atom_pole_inputs.py"
python "$stage/review/check_mixed_atom.py"
python "$stage/review/verify_dihedral.py"
python "$stage/review/verify_chains.py"
python "$stage/review/verify_jump_examples.py"
python "$stage/review/verify_adversary.py"
python "$stage/review/verify_anchor_spectra.py"
python "$stage/review/verify_pentagon_tables.py"
python "$stage/review/verify_pentagon_junctions.py"
python "$stage/branch_syndromes.py"
python "$stage/tied_moves.py"
python "$stage/odd_index_test.py"
python "$stage/exceptions.py"
```

The first program minimizes monochromatic edges by variable elimination and reconstructs all optimum cuts, then enumerates physical simple cycles. The strip verifier uses literal four-edge boundaries and two internally disjoint paths for every pair exclusion. It checks both the matching search and an ordinary prefix automaton on its forbidden words. The small closure verifier constructs physical ordinary and twisted cylinders directly. The canonical cubic catalog files through order 16 are finite inputs to the mixed-atom argument. Their hashes are in the manifest. The small cubic cap inventory is an inherited catalog dependency.

## Search generation

The odd-index program constructs the two side successor permutations on 21 sheets from $(u,v)(w,z)=(u+2^vw\bmod7,v+z\bmod3)$. The internal cycles on the two shores have lengths seven and three. No two distinct sheets lie in both the same seven-orbit and the same three-orbit, so a cycle cannot use exactly two matching stems. A C8 with four stems would alternate four single generator steps, requiring $r^{a}s^{b}r^{c}s^{d}=1$ for signs $a,b,c,d$. Modulo the rotations, $d=-b$. Then $a+2^b c=0\bmod7$, impossible because neither 2 nor its inverse 4 is $1$ or $-1$. Four stems need at least eight edges, and six stems need at least twelve. This independently excludes C4 and C8. A simple C16 in the program's physical numbering of the suppressed cubic graph is $(0,3,6,9,12,15,18,39,40,19,4,10,16,1,22,21)$. Fourfold expansion gives a simple C64 in the covered dumbbell. This separately checks the shortest-length conclusion. The exact count 567 comes from enumeration.

Search generation used `python-sat 1.9.dev25` with CaDiCaL 1.9.5, available in the original workspace under `work/constructions/rotation_deps`. A fresh environment with this version of python-sat can import the package normally. Third-party binaries are excluded from the ZIP.

```powershell
python "$stage/blocks.py" 8 10 12 14 --file blocks_through14.json
python "$stage/prisms.py" 5 72
python "$stage/complete.py" 9
python "$stage/strip.py" 6
python "$stage/language.py" 4
python "$stage/all_prisms.py" 4
python "$stage/all_prisms.py" 8 long_strip_language.json
python "$stage/open_strip_bound.py"
python "$stage/winding_intervals.py" 25
python "$stage/short_cylinders.py"
python "$stage/close_general.py"
python "$stage/atom.py"
python "$stage/cover_test.py"
python "$stage/ternary_lift.py"
python "$stage/abelian_window.py"
python "$stage/dihedral_test.py"
python "$stage/protected_paths.py"
python "$stage/paired_spectrum.py"
python "$stage/ear_changes.py"
python "$stage/coordinated_ears.py"
python "$stage/linkage_chains.py"
python "$stage/jump_obstruction.py"
python "$stage/adversary.py"
python "$stage/anchor_capacity.py"
python "$stage/pentagon_ports.py"
python "$stage/pentagon_junctions.py"
```

The initial two-port deletion test tried the archived cubic inputs of four stated orders. None of its 321 eligible deletions had an optimum with an internally dyadic-free crossing piece. The periodic shape generator tried primitive rail patterns of periods at most five and circumference at most 72, modulo rotations, reflection and rail interchange. Fifty physical shapes passed its strict-density, parity and no-crossing-dyadic filters. The completion search tried them in the recorded order and stopped at the first genuine hard cut. This was a construction search. The later all-order strip theorem uses separate exhaustive local eliminations. The additional C8 filter tested shapes 1,4,6 using `complete.run(shape, avoid_two_hit_eight=True, cap=15)`. For each, the matching and window constraints were already infeasible before an optimum solve. No cutoffs from this exploratory sample enter the theorem.

The local word solver tries every allowed weight from one to three before applying parity, genuine rectangle and matching restrictions. The general linear strip certificate can be checked without rerunning the solver. The two-port enumeration branches on all possible old and new neighbors of the next active vertex. The second deficient site is chosen when first processed. New neighbors are structurally interchangeable before discovery and receive consecutive labels. Existing twins of equal current neighborhood and target degree are interchangeable among unprocessed vertices. A new old-to-old edge is omitted exactly when it closes a forbidden previously simple path. The seed-one run imposes no starting cycle. Every connected graph with the stated degree pattern has a corresponding traversal rooted at a deficient site.

For the native census, the portable replay driver builds a temporary library from the included C. On Windows invoke it from a pinned Mathlib working directory so the Lean clang installation is selected. On Unix it uses the C compiler named by `CC`, defaulting to `cc`.

```powershell
python ../physical_dichotomy/atom_replay/replay_ports.py 1
python ../physical_dichotomy/atom_replay/replay_ports.py 2
```

The two-deficient run covered every even order 4–28 with a one-billion-node cap per order. All orders exhausted. The one-deficient run covered the odd orders 3–13. Both forbade simple lengths 4,8,16. Results and visitation counts are in `atom_replay`. The published finite bound quoted in the handoff supplies an alternative for the smaller one-deficient case.

## Lean status

Use a built checkout of the recorded Mathlib revision. The projectless workspace keeps it at `work/mathlib4`. Lean sources, the toolchain pin and the logs are included. Build products and downloaded Mathlib dependencies are excluded.

```powershell
python work/physical_dichotomy/pinned_replay/replay.py --all --mathlib work/mathlib4
python work/physical_dichotomy/pinned_replay/replay.py FourStepRoutes --mathlib work/mathlib4
Set-Location work/mathlib4
lean ../physical_dichotomy/CutReplacement.lean
lake env lean ../constructions/VoltageBarbell.lean
lake env lean ../constructions/NilpotentBarbell.lean
```

All seven new cut-replacement and arithmetic declarations report only `propext` and `Quot.sound`. The complete seven-module cut assembly was rebuilt in a separate local directory. Its graph-level theorem `CutAudit.physical_cut` reports `propext`, `Classical.choice` and `Quot.sound`. Its exact composition theorem `CutAudit.second_step` reports `propext`. The group and actual commuting-cover walk declarations were also replayed. None of the new proof declarations uses a placeholder or custom axiom. The strip theorem, least-shore geometry, two-linkage exchange, noncommuting cover induction and complete number-64 conjecture have different verification statuses. The first combines a written proof with finite checkers. The next two have adversarially reviewed written proofs. The cover induction is a written geometric argument using checked components. A proof of the original conjecture remains outstanding.
