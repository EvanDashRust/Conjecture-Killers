# Independent kernel replay and the incidence extension

27 December 2026 UTC. This is a reproduction package for the [degree-four reduction](branch_thinning.md) and the bound on shared contacts. No result here certifies the full Erdős–Gyárfás conjecture. The large arbitrary-degree [written transfer](truncated_transfer.md) remains separate.

## Exact graph statements

* [AstraBranchChoice.lean](AstraBranchChoice.lean) proves existence of a smaller or equal nonempty branch family meeting each middle at least twice. Each retained branch has a middle now seeing exactly two branches. The degree and triple counts then satisfy the local Hall bound.
* [AstraFourThree.lean](AstraFourThree.lean) applies the actual [Vivian 261](https://github.com/EvanDashRust/Conjecture-Killers/blob/008f7e3564681ba7a68a0846868b0821b83eb0ec/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-261.md) incidence and two-subdivision proofs. The theorem minimum_forbids_four_three_incidence forbids any such physical relation with branch degrees at least four and middle degrees two or three at an unrestricted order minimum. It retains the freedom to ignore extra incidences.
* [AstraShared.lean](AstraShared.lean) proves twoChoices. At an unrestricted minimum, any disjoint S,L in which every member of L has at least two S neighbors satisfies \(|L|\le\max(0,2|S|-3)\), even if middle degrees are arbitrarily high. The exact inequality is applied to the high-contact sets, and internalSharedBudget combines it with Vivian's induced-host theorem from Pass 260. This is independent of the [subsequent formalization by Vivian](https://github.com/EvanDashRust/Conjecture-Killers/blob/44748a3f513f69bc74d1970479f7d0352e53efd3/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-263.md).

The [receipt](incidence_kernel.txt) covers the independent local runs and the combined root list. The combined list takes the original 261 and 262 roots plus eight new named results. The transitive closure was replayed using Lean's kernel with a fresh empty environment. Only propext, Classical.choice and Quot.sound occurred as axioms, and there were no unsafe or partial declarations in these cones. Upstream modules produced some stylistic linter warnings. This does not verify every statement in a campaign document.

| Replay | Declarations |
|---|---:|
| RA Fangtang's source roots | 20480 |
| Cumulative Vivian 261 roots | 25608 |
| Standalone Vivian 262 roots | 6842 |
| Combined with the Astra incidence proofs | 25779 |

The figures count overlapping dependencies and must not be added. In particular the cubic theorem has a sufficiently large **minimum-cardinality qualifying core** hypothesis. The order of the host alone does not trigger it.

## Inputs

Use Lean 4.38.0-rc1, compiler commit 4b0b4e960f459d46bcc702df65fcda065cba602f, with a checkout of [Mathlib 59eeb892](https://github.com/leanprover-community/mathlib4/tree/59eeb892afd065d2c2235b764388c2ea2f47e00b) and the exact manifest dependencies. Use the [Fangtang source repository](https://github.com/Ra-fangtang/Maths/tree/96e26f1f10ba1de172888af933c39a299ab52c5a/problems/graph-theory/erdos-gyarfas/large-girth/lean4) at 96e26f1f10ba1de172888af933c39a299ab52c5a. The Git objects at the two specified main commits must also be locally available in this checkout of Conjecture-Killers. No modification to either research branch or main is required. The actual solver runs used Windows x86-64, Python 3.14.7 and two Lean jobs per module.

Build or restore the Mathlib dependencies from its checkout. The normal full cache command is `lake exe cache get`. For a selective cache, include the imports in Fangtang's Lean files and Vivian's modules from Lean251 through Lean262. The actual proofs are compiled from the source Git blobs. Previously compiled campaign objects are not used.

Run the [Python driver](replay_incidence.py) from this directory with Python assertions enabled. Pass a new directory for its files and the actual compiler executable, for example

~~~sh
python -B replay_incidence.py --mathlib /path/to/mathlib4 --fang /path/to/Maths --lean /path/to/lean --work /path/to/new-run
~~~

The driver verifies the Git-object identities, extracts sources without checkout line-ending conversion, infers dependency order from imports, and writes a log per module. It adapts the published Vivian 261 kernel checker by adding imports and root names. That checker credits Fangtang's kernel replay. The source of each mathematical result is left intact. The new generated replay file stays in the run directory. Check the resulting replay.txt against the reference. A preparation-only run is available with `--prepare-only` and still needs the listed Mathlib imports. No compilation or kernel result follows from preparation alone.


## Extended replay with linear pockets

For [the polynomial comparison and linear-size criterion](linear_pocket.md), append the capacity option. The driver will extract the eight new Lean sources ending in 263 at [44748a3](https://github.com/EvanDashRust/Conjecture-Killers/commit/44748a3f513f69bc74d1970479f7d0352e53efd3). It retains the original 261 imports throughout, so the three alternative copies in the 263 archive are not needed. Have Mathlib.FieldTheory.ChevalleyWarning and Mathlib.Data.ZMod.Basic available, in addition to the earlier graph, algebra and tactics imports. The seven local Astra modules are read from the directory containing the driver. Here is the full command for a new working directory.

~~~sh
python -B replay_incidence.py --mathlib /path/to/mathlib4 --fang /path/to/Maths --lean /path/to/lean --work /path/to/new-capacity-run --capacity
~~~

The expanded build runs 152 Lean calls. This includes the 8,155-declaration Pass 263 replay and a fresh joint kernel run with **29,387 declarations**. The previous root list is preserved and the additional graph, incidence and polynomial proofs are added. The [expanded receipt](capacity_kernel.txt) gives compiler and dependency pins, aggregate input digest, local module digests and replay results. Every input was also re-extracted independently and compared with the bytes used in the local build.

On Windows one may use the compiler path returned by running the following inside the pinned Mathlib checkout.

~~~powershell
elan which lean
~~~

The new claims concern a graph at an order minimum under the smaller-graph hypothesis in the statements. The proofs do not require a fixed equality between the unrestricted and one-defect minima.

## Fractional factor replay

The [fractional degree theorem](half_factor.md) uses the same inputs with the two Git modules of [Vivian 266](https://github.com/EvanDashRust/Conjecture-Killers/tree/4bb6c96dbdddaffabb68f992bd802900b4f7fb4b/Research/Erdos64/Vivian_Campaign_2026-12-25/Lean266) and four further Astra files. Include Mathlib.Combinatorics.Hall.Finite and Mathlib.Algebra.BigOperators.Group.Finset.Sigma in the selective cache. The factor option implies the capacity option. There are 159 calls, including both of the preceding combined replays and the new root list.

~~~sh
python -B replay_incidence.py --mathlib /path/to/mathlib4 --fang /path/to/Maths --lean /path/to/lean --work /path/to/new-factor-run --factor
~~~

The [receipt](factor_kernel.txt) records the 6,010-declaration Vivian 266 replay and the combined **29,523**-declaration replay. The latter includes contactBudget, quotaAllCuts, directedQuota, halfDegree, hostHalf and removeAnyVertex in Erdos64.BinaryIncidence. HalfDegree uses integer weights twice the fractional values. The prescribed-direction extension, the Euler tour argument and the Tutte constructions remain written results. No inference about the existence of an integral 2-factor in all least graphs is included.
