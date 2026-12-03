# Reproduction instructions

Commands below start in the extracted checkpoint directory unless marked otherwise. You can verify the written proofs and inspect all saved evidence before building anything. This package includes first-party research sources and certificates. Third-party toolchains and packages are pinned or named below and installed separately.

## Mathlib and Lean

The research root was not a Git repository. Its dependency was a clean, detached Mathlib checkout at `0df444a360eaa60ab8c11dca51a86af692955474`. The checkout's tracked `lean-toolchain`, `lake-manifest.json` and `lakefile.lean` are preserved in `metadata/mathlib-pin/`. The reference Formal Conjectures revision is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The source brief is in `work/brief.txt`.

```powershell
elan toolchain install leanprover/lean4:v4.33.1
git clone https://github.com/leanprover-community/mathlib4.git work/mathlib4
git -C work/mathlib4 checkout --detach 0df444a360eaa60ab8c11dca51a86af692955474
Set-Location work/mathlib4
lake --version
lake exe cache get
lake env lean ../../outputs/BipartiteDescent.lean
lake env lean ../constructions/NilpotentBarbell.lean
lake env lean ../../outputs/HeptagonCycles.lean
lake env lean ../HeptagonCyclesAudit.lean
Set-Location ../..
lean +leanprover/lean4:v4.33.1 outputs/PolygonLifts.lean
lean +leanprover/lean4:v4.33.1 work/PolygonLiftsAudit.lean
```

Use the toolchain selected from inside the pinned checkout. The workspace's outside default was newer. If a required olean for `Mathlib.FieldTheory.ChevalleyWarning` is unavailable from the cache, build that module in the pinned checkout with `lake build Mathlib.FieldTheory.ChevalleyWarning`. This was the local prerequisite for bipartite descent. The cut-polynomial construction and its compiled graph assembly are first-party Lean files in the archive.

For the local cover proof packages, open the README within each ZIP or use the corresponding source directory. For scripts accepting a Mathlib path, pass the absolute extracted path to `work/mathlib4`. If required, set `LEAN` and `LAKE` to the pinned executables from `elan which lean` and `elan which lake` inside that checkout.

- `work/parity/h7_kernel/replay.py`, `work/parity/h15_kernel/replay.py` and `work/constructions/b7_abelian_kernel/replay.py` rebuild local abelian certificates.
- `outputs/ClassTwoLocalLean.zip` includes `check_class2.py` and the README for the actual 62 theta cycles and the exterior lattices. Rebuild the local olean chain from the ordered source list.
- `outputs/MixedCoverWindingLean.zip` and `outputs/H7LocalRingsLean.zip` include separate plan and replay instructions for the literal winding witnesses. The group-quotient statement is standalone in `work/constructions/NilpotentBarbell.lean`.
- `outputs/WidthThreeLean.zip` is the verified width-three package. Scratch Lean sources with placeholders are included elsewhere as research history, and they are intentionally outside these commands.

## Small, exact checks

Most checkers below use Python's standard library. Original runs used Windows, Python 3.14.7 and Node.js 24.22.3.

```powershell
python work/reviewer/balanced_root_audit.py
python work/reviewer/trim_parity.py verify
python work/parity/forest_extrema.py
python work/parity/forest_flexible.py
python work/parity/forest_paired_routes.py
python work/parity/forest7_joint.py
python work/constructions/apex_packing_paired_independent.py
python work/parity/verify_g78_abelian.py
python work/parity/verify_h15_certificate.py
python work/structural/2026-11-29_nilpotent_dyadic_check.py
python work/reviewer/nilpotent_dumbbells.py
python work/constructions/verify_b7_mixed.py
python work/parity/apex_transfer_profiles.py 4 5 6 7 8
```

The independent low-order graph catalogues and route-union enumeration use nauty `geng -f` (square-free graphs) and, in places, `labelg` or `genbg`. For example, `geng -q -f 7 6:6` enumerates the square-free size-six inputs for the seven-apex union check on seven apex vertices. The checked input is already preserved as `work/constructions/seven_apex_six_leaves.g6`. `seven_apex_six_eight.js` generates the labelled survivors from this file, and `seven_apex_center_spokes.js` checks the additional center-spoke restriction. Use `node` with the script path. Some cross-check scripts expect a WSL nauty binary and others accept `ERDOS_NAUTY_BIN`. See the script docstrings and `metadata/DEPENDENCIES.txt`.

## Larger experiments and archived evidence

- `outputs/Bipartite81.zip` includes full instructions in `balanced_reproduce.md`, C source templates, launchers, audit, logs and independently seeded controls. The main and alternate rooted launchers compile the C search using the clang/lld bundled with pinned Lean on Windows. These searches can be expensive. The fast audit reads completed logs without rerunning the search.
- `work/parity/extend_rooted.py` defines the later order/excess jobs. At the user's checkpoint instruction the unfinished launcher and its six workers were stopped. Two further individual seeds had completed, with six empty interrupted logs retained. The auditor requires every applicable root seed for a claimed order. Completed logs alone support the order-81 bound. This stopped run has no process checkpoint inside an individual C search.
- `outputs/FiniteCycleBounds.zip` contains explicit graphs, edge or matching data, and cycle checks. The 370-vertex example independently replays from the workspace using `python work/parity/check_explicit_cubic.py work/parity/f5_tc_20.json 4 8 16 32`. Follow the readme or verifier entry points in the ZIP for order 8,892. Use the lengths named in that package to reproduce the stated finite-prefix lower exclusions.
- `work/structural/biclique_colors/`, `work/parity/bridge_simple/`, and `work/parity/cage_checks/` include original CNF and LRAT/DRAT evidence. Scripts, earlier failed proofs, and completed proof logs are preserved together. Replaying every certificate was outside the checkpoint task.
- Older scripts may contain local source or executable paths. The original layout below `work/` and `outputs/` was retained. Adapt hard-coded lookup paths to the installed tools rather than editing the mathematical inputs. Only package tooling and metadata were added during the handoff.

## Manifest

`FILE_MANIFEST.tsv` gives SHA-256, byte count and archive-relative path for every entry except itself. `metadata/EXCLUDED_FILES.tsv` lists omitted third-party/cache items by relative path or excluded directory. `metadata/REPOSITORY_STATE.txt` records original checkout state. For each manifest entry, read the named ZIP member and compare its length and SHA-256. The archive was read back and checked against this manifest at handoff.

The separate two-rim SAT/CEGAR search was also stopped at handoff. Its current output is preserved in work/structural/two_rim_cegar_first.txt, where completed sizes and any uncompleted next size can be distinguished. No terminal result is inferred for an interrupted size.
