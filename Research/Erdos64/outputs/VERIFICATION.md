# Verification status at handoff

## Replayed during packaging

| Command or check | Observed result |
| --- | --- |
| Pinned `lake env lean ../../outputs/BipartiteDescent.lean` from `work/mathlib4` | Exit 0. `BipartitePairing.polynomial_routing`, `BipartitePairing.triple_routing`, `ParityDescent.smaller_of_bipartite_min_degree_three`, `ParityDescent.smaller_minDegree_counterexample` and `ParityDescent.all_graphs_iff_nonbipartite` each report precisely `propext, Classical.choice, Quot.sound`. |
| Pinned `lake env lean ../constructions/NilpotentBarbell.lean` | Exit 0. `class_bound`, `terminates`, `smaller_in_ambient`, `normal_separator`, `smaller_return_group` and `cyclic_quotient` each report precisely the same standard axioms. |
| `balanced_root_audit.py` | Completed seed coverage gives balanced side size 40 and all bipartite order 81. Partial higher-order seed logs excluded by the auditor. |
| `2026-11-29_nilpotent_dyadic_check.py` | H7A 3 and H15 43 embedded configurations, ranks 3 and 21, integer index 1 in each. |
| `work/reviewer/nilpotent_dumbbells.py` | 550 endpoint geometries covered, including directed fallback choices. All 27 active H7A triangle turns pass. |
| `verify_b7_mixed.py` | Three charge-eight H7B theta wedges span the integral lattice. Turn spectra, abelian certificate, 231 compressed odd signatures, 30,060 pair comparisons and all relevant endpoint exceptions verified. |
| `forest_paired_routes.py` | Of four extremal six-vertex leaf patterns, three excluded by the allowed-pair graph and 756 remaining finite configurations excluded by literal weighted route checks. |
| `trim_parity.py verify` | All 2,016 two-vertex deletions preserve connectivity in the 64-vertex obstruction. Eight odd trims, no full routed kernel, and the explicit C16 verified. |

## Existing formal replay and dependency boundaries

- `PolygonLifts.classification` and `HeptagonFan.cycle_eight_or_sixteen` use only `propext, Classical.choice, Quot.sound`. `HeptagonFan.three_routes_can_fail` uses `propext, Quot.sound`. Earlier replays are summarized in `outputs/ResearchLog.txt`.
- The H7A, H7B and H15 actual local abelian voltage rigidity replays and axiom audits are in the corresponding packages and source directories. In particular `AbelianVoltage.H7B.arbitrary_rigidity`, `AbelianVoltage.H7B.rigidity_single_edge` and `AbelianVoltage.H15.rigidity_single_edge` use the standard three axioms. These are the local theorems. The global network proofs are written with checked finite components.
- `ClassTwoSeparation.lean`, `ClassTwoTheta.lean`, and the files with prefixes `ClassTwoA7`, `ClassTwoH15` and `ClassTwoLattice` source the 62 class-two local physical cycles and their exterior lattice combinations. Existing pinned replays used only standard axioms. The graph-level interface assumes a normalized injective theta host, and the lattice interface assumes the exterior commutator pairing as an additive map. See the readme and replay in `outputs/ClassTwoLocalLean.zip`.
- The 19 (K_{4,4}) two-prime parity orbit CNFs have original pinned Lean refutations. The largest ending replay is `work/structural/biclique_colors/Packed12S027.log` for `PackedPrimeCover.Case12.no_assignment`, with only the standard three axioms. The graph-to-CNF interpretation and the other group and arithmetic steps remain written or use independent scripts.
- Exact enumeration within designated families is tagged as such in the relevant manuscripts. Random sampling, capped jobs and partial logs are not impossibility certificates. The present integrity pass did not rerun the expensive rooted searches or all finite certificates.

## Research placeholders and in-flight claims

The source scan identified five actual `sorry` placeholders in `work/constructions/OddWindingProbes.lean` and two in `work/constructions/WidthThreeDraftCheck.lean`. They are retained in those scratch files. `work/constructions/WidthThreeNative.lean` contains two exploratory `native_decide` calls and is not the kernel-only width-three deliverable. Formal target sketches in the downloaded brief contain the expected open upstream `sorry`. The archive includes `metadata/LEAN_SOURCE_SCAN.txt` to locate these or any similar matches, including comments. A source scan supplements the theorem-level transitive axiom outputs rather than replacing them.

No custom axiom or placeholder appears in the dependency lists of the two main pinned replays above. The odd-cycle-apex degree-ten proof, the low-edge-bipartization palettes, the global H7A/H7B/H15 assembly, and the potential Frobenius complement-C3 assembly have the evidence levels described in the main handoff. In particular the Frobenius assembly is in flight. The verified reductions and scoped family statements must not be reported as a general proof or counterexample.
