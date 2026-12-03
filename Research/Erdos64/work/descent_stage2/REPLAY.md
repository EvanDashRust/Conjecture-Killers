# Reproducing this stage

The ZIP preserves the relative paths from the research directory. It can be unpacked separately or alongside a copy of the reviewed research tree. Start at its root. `MANIFEST.sha256` lists every payload file, excluding the manifest itself. `CHECKPOINT.md` is the map to the results. The detailed proof is `work/descent_stage2/PROOFS.md`. All saved JSON graphs identify their vertex indexing. Source and certificates use no credentials.

## Check the physical evidence first

Python 3.14 was used locally. The following are standard-library checks on the bundled data. The two apex checkers below do not import the generator, and the G44 optimizer independently eliminates binary color variables by summing edge costs and minimizing over each variable. It also counts the optimal assignments. `verify_conditioned.py` independently enumerates candidate matchings and checks the supplied cut inequalities. It does not load SAT or MaxSAT software.

```powershell
$stage = 'work/descent_stage2'
python "$stage/verify_realization.py" "$stage/apex_realization.json"
python "$stage/verify_realization.py" "$stage/apex_short_free.json"
python "$stage/verify_crossing.py"
python "$stage/verify_conditioned.py"
python "$stage/weighted_series.py"
python "$stage/bundle_core.py"
python "$stage/three_cells.py"
python "$stage/rectangle_barrier.py"
python "$stage/paired_routes.py"
python "$stage/cross_audit/coupling_check.py"
```

`weighted_series.py` reads the supplied G78 graph6 and uses the physical cut printed in `g78_input.log`. The old 195 failed routings had a distinct hypothesis and were not repeatedly run. `paired_routes.py` tests exactly the 3,969 nonzero selector pairs in both separate apex examples. `all_cuts.py` records the independent review’s tiny diagnostic, once replayed in this stage. The full cut-budget checker on the 1,301-vertex input additionally runs the following command on 606 actual kernels. On Unix it needs a C compiler. On Windows it uses the pinned Lean toolchain’s clang and CRT libraries. It builds a temporary native implementation locally; the distributed artifact contains the C source.

```powershell
python "$stage/flow_check.py"
```

## Regeneration and exact search scopes

The optional Python dependencies for generation are SciPy and `python-sat` with the CaDiCaL 1.9.5 binding. The desktop workspace had SciPy 1.18.1 and NumPy 2.5.5; its preinstalled optional libraries were located in `work/parity/lp_deps` and `work/constructions/rotation_deps`. Standard installed packages work too. A mixed-integer solver can choose a different feasible type count with a different version. The shipped `joint_counts.json` is the authoritative seed input for reproducing the two example adjacencies.

```powershell
python "$stage/joint_counts.py"
python "$stage/wire.py" --padding 24 --tries 6 --seed 64051
python "$stage/short_free.py" --padding 100 --tries 4 --seed 64058
python "$stage/cut_patches.py"
python "$stage/alternate_cut.py"
python "$stage/one_sided_bad.py"
python "$stage/one_sided_adapt.py"
python "$stage/crossing_kernel.py"
python "$stage/optimum_cuts.py"
python "$stage/verify_crossing.py"
python "$stage/two_chords.py"
python "$stage/outside_ear.py"
python "$stage/conditioned_core.py"
python "$stage/parity_escape.py"
python "$stage/conditioned_match.py"
python "$stage/verify_conditioned.py"
```

- The apex generator is heuristic. An integer stub balance and local type-preserving switches gave the 389-vertex graph on trial 2 (zero-based), the 1,301-vertex graph on trial 0. The independent physical checks establish the claims for those individual graphs. They give no global Hamiltonian or cycle census.
- The G44 generator considered cyclic lifts of the marked K4, in the source’s specified prime and voltage order, stopping at the first nonbipartite graph passing the short-walk screen. The accepted parameters are p=11, shifts `(0,0,0,1,1,3)`. Direct checking finds 22 C7s and zero C3,C4,C5,C6,C8. The optimum cut scan exhausted all assignments up to complement before its 20,000 cap. Both optimum orbits were certified by a separate min-sum count and a separate circuit implementation. The port-level Hamming-coupling test enumerated 384 choices of subset/matching and 9,477 physical flips on one cut.
- `two_chords.py` exhausts both optimum representatives for the stated internal repairs. `outside_ear.py` stops after its first successful exterior path on a previously failed ring. Its example is an existence certificate, not an enumeration of all exterior repairs.
- The conditioned search covers exactly K4, the triangular prism, K₃,₃, and the connected double covers of 12 specified prism profiles. It does not enumerate arbitrary cubic graphs on a vertex interval. `conditioned_match.py` permitted up to 100 improving cuts per case. All 12 cases exhausted below that cap. The subsequent solver-free checker checked every one of the 915,810 triangle- and square-free matchings across those cases against recorded improving flip sets. These are counts with the constructions labeled.

## Lean builds and axiom reports

Use a built Mathlib at detached `0df444a360eaa60ab8c11dca51a86af692955474` with Lean 4.33.1. A fresh installation needs the pinned third-party dependency packages and Mathlib cache. Run all Lean commands from `work/mathlib4`, so Elan selects the repo's toolchain. The compact package includes an unpacked copy of the seven-module arbitrary-cut proof and its four supporting sources among those seven. Local `.olean` files and the Mathlib cache are excluded.

```powershell
Set-Location work/mathlib4
lake env lean ../descent_stage2/CellInverse.lean
lake env lean ../descent_stage2/cross_audit/CrossAudit.lean
lake env lean ../../outputs/BipartiteDescent.lean
lake env lean ../constructions/NilpotentBarbell.lean
Set-Location ../..
python "$stage/cut_audit/replay.py" --all --mathlib work/mathlib4
```

`CellInverse.log`, `cross_audit/CrossAudit.log`, `cut_audit/{CutAudit,MixedRows,PhysicalCut}.log`, `bipartite_pinned.log` and `nilpotent_pinned.log` are theorem-level axiom reports. No new proof uses `sorry`, `admit` or a custom axiom. `CrossAudit` proves an identity on actual edge lists and the numerical implications from the recorded incidence and expectation assumptions. The random bit independence and the graph-level geometric assembly remain written arguments. The unchanged upstream conjecture has no completed Lean declaration. Prior scratch placeholders in the full archive are documented in its `VERIFICATION.md`.

The reviewed full ZIP contains the large rooted census, graph datasets, and earlier local cover certificates. `PRESERVED_RESULTS.md` gives the proof dependencies and the distinction between pinned components and the written cover theorem. The small package supplies those original mathematical notes without repeating the large datasets.
