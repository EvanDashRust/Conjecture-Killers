# Provenance, verification and reproduction

## Workspace saved

The workspace root was `C:/Users/taite/Documents/Codex/2026-11-28/read-https-lefttosolve-com-p-erdos64`. There was no top-level Git repository or authoritative #64 research branch. Research files and their uncommitted state are preserved as actual bytes. The ten nested Git checkouts (Mathlib, its eight locked packages, and the Ducoffe companion) were all clean at capture. Their commits, branches, shallow status and public upstreams are recorded in [REPOSITORIES.json](REPOSITORIES.json). Mathlib was detached at `0df444a360eaa60ab8c11dca51a86af692955474`. The canonical Formal Conjectures reference is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`.

The archive mirrors the working directory. It retains the original directive attachment, original experiments with their data, first-party compiled proof objects, search binaries present in the research tree, complete source checkouts including the existing shallow Git object stores, the older delivery copies, and the new reports. The archive excludes Lean dependency build/config caches, untracked Python bytecode and test caches, Git hooks and reflogs, and incidental desktop index files. The ten local Git configs were normalized to checkout settings and their public origins; host/user authentication settings are outside the transfer. Three Python bytecode files tracked by the Ducoffe companion upstream are included to preserve its exact checkout. A trial extraction identified this exception to the cache filter. The installed Elan toolchain lives outside the research directory. The resulting archive is independent of the previous broken links. Building fresh Lean modules requires that toolchain and Mathlib's compiled imports.

## Fresh pinned replay at the deadline

The December 2 packaging pass rebuilt the following seven source files with Lean 4.33.1, compiler commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`, against the pinned Mathlib environment. The three standard axioms appearing below are `propext`, `Classical.choice`, and `Quot.sound`. All listed compiler calls exited zero. The standalone checker separately replayed the newly compiled polygon block winding module. [Command transcript](PINNED_LEAN.log) Â· [Replay driver](replay_selected_lean.py)

| File under work/shore_push | Theorems and actual axiom output |
|---|---|
| PolygonBlockWinding.lean | `Erdos64.PolygonBlockWinding.cycle_of_disjoint_blocks` uses the three standard axioms. The statement returns a genuine closed walk, `IsCycle`, its exact length, and its support order, under pairwise block disjointness, physical link adjacency and total length at least three. `leanchecker --verbose PolygonBlockWinding` exited zero. |
| HexagonTurnSchedule.lean | `increments`, `dyadic_in_double_interval`, `scheduled_interval`, `coincident_interval` in `Erdos64.HexagonTurns` use `propext` and `Quot.sound`. These prove the arithmetic portion of the hexagon argument. |
| OrdinaryHall.lean | `Erdos64.OrdinaryHall.strict_hall_of_marked_deletions` uses the three standard axioms. |
| PeripheralMateStep.lean | `Erdos64.Peripheral.two_physical_cycles` uses the three standard axioms. |
| SingletonPort.lean | `Erdos64.SingletonPort.impossible` uses `propext` and `Quot.sound`. |
| HexThetaImage.lean | `Erdos64.HexTheta.rigidity` and `image_has_short_circuit` use the three standard axioms. |
| FourDistanceForest.lean | `FourDistanceForest.exclude4` through `exclude8` use `propext`. |

The graph-level selection of a suitable ring system, the reflected packets, the large-run theorem, and the forest decomposition are written mathematics. The newly compiled winding lemma certifies gluing for its supplied inputs. It does not construct those inputs in every graph.

## Earlier formal and computational evidence

- The December 1 rooted replay records `cut_cycle`, `glue_paths`, `synchronize`, `charged_of_marked_cycle_lift`, `mem_marked_half`, `midpoint_charged`, `path_lift`, `midpoint_charged_fresh`, `split_winding` and `synchronize_cycle` with the three standard axioms. [Rooted replay log](../work/shore_push/rooted_lean_replay.log)
- Historical pinned runs of the full bipartite descent, nilpotent quotient lemma, polygon classification, local voltage rigidity, class-two certificates, and selected finite refutations are documented in the earlier verification report. Their archived status is preserved. The external checkpoint reviewer had no Lean/Elan/Lake installation, so the independent source review was not a fresh kernel replay. [Historical verification](../outputs/VERIFICATION.md) Â· [Original reproduction guide](../outputs/REPRODUCE.md)
- The external review verified every original manifest entry, the explicit 370- and 8,892-vertex data, the saved higher dyadic cycles, the completed-log accounting supporting 81, local H7A/H7B/H15 and integral certificates, 550 nilpotent spacing cases and 27 triangle cases. It did not rerun the full rooted census or establish its mathematical completeness from first principles. The original ZIP has 2,670 entries, 175,670,255 bytes, SHA-256 `b242719cea12e8f667873063e6427631e6efdf6c5927ce2292c245a302bec4a7`.
- Three small scripts were replayed during packaging. Their recomputed JSON matched the saved results. They cover the complete ordered 72-vertex bundle census, direct physical verification of the pure-run countermodel and 872 small permutations, and the exact forest packing tests on 440 seeded tree/threshold instances. The latter is a finite check of the construction, not an exhaustive classification of trees. [Replay results and saved-data hashes](SMALL_REPLAYS.json)
- An independent helper checked the reflected-width update, the subset-sum center identity for unequal hub runs, the girth cell argument, and the tree parity pairing. The Voronoi partition and its local excess-degree extension are written proofs. The complete high-girth family of bad packings in `IsolatedPortConcentration.md` is a construction proof, not a census or a counterexample to the original problem.
- The current first-party text scan finds five `sorry` uses in `OddWindingProbes.lean` and two in `WidthThreeDraftCheck.lean`. These are preserved drafts. `WidthThreeNative.lean` is exploratory. The upstream open statement also has its expected proof hole. Inspect a declaration's actual transitive axiom list before citing it as formal. [Current token scan](LEAN_TOKEN_SCAN.txt) Â· [Declaration locations](LEAN_DECLARATIONS.tsv)

## Run the checks

Start in the extracted archive root. Verify the package with modern Python before moving or editing contents. The archive verifier itself only needs the standard library.

```powershell
python handoff-2026-12-02/package_workspace.py --verify "C:/path/to/Erdos64_Research_Handoff_2026-12-02_2240UTC.zip"
```

For Lean, the nested checkouts are included. Use the archive's pinned toolchain. A clean machine needs Elan, Git, and network access for the toolchain and dependency build cache; alternatively build the imports locally using the bundled source.

```powershell
elan toolchain install leanprover/lean4:v4.33.1
Push-Location work/mathlib4
git rev-parse HEAD
lake exe cache get
Pop-Location
python handoff-2026-12-02/replay_selected_lean.py
python work/shore_push/replay_rooted_lean.py
```

The original replay of bipartite descent is `lake env lean ../../outputs/BipartiteDescent.lean` from `work/mathlib4`. If its specific imported module has no cached compiled object, run `lake build Mathlib.FieldTheory.ChevalleyWarning` there. The present host used PowerShell and Python 3.14.7. The small numerical replays require only Python's standard library.

```powershell
python work/shore_push/check_ordered_ring_bundle.py
python work/shore_push/check_pure_run_spokes.py
python work/shore_push/check_forest_port_metric.py
```

The complete previous search settings, seeds, and certificates live next to their drivers. Old reports sometimes refer to a path rooted in an earlier release ZIP, for example `metadata/mathlib-pin`; the present workspace also includes the original release intact. Saved capped searches remain incomplete. The archive's root manifest is a UTF-8 tab-separated listing of every payload except itself. Empty directories are recorded with trailing slashes and empty-content hashes, including the detached Mathlib checkout’s empty branches directory. The packager verifies uniqueness of member names, every uncompressed byte count, CRC while reading, SHA-256, and explicit presence of critical evidence before publishing the ZIP.
