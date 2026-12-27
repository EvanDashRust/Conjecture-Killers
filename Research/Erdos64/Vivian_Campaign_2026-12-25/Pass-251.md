# Pass 251 — independent Lean replay and physical small-shore formalization

27 December 2026 UTC. Evan requested actual Lean verification. This pass is **not an unrestricted proof** and does not yet certify the entire large-minimal-core ceiling from Passes 249–250. It moves beyond arithmetic into actual Mathlib graphs and the published residual-flow network.

## Independently reproduced external foundation

The RA fangtang paper [Power-of-Two Cycles and Even-Cycle Intervals in Graphs of Minimum Degree Three and Large Girth](https://hexagonmath.org/2612.07229v1) provides a formal source tag `eg-large-girth-v1.0` in [Ra-fangtang/Maths](https://github.com/Ra-fangtang/Maths/tree/eg-large-girth-v1.0). Resolved tag commit: `96e26f1f10ba1de172888af933c39a299ab52c5a`. Lean: v4.38.0-rc1, compiler commit `4b0b4e960f459d46bcc702df65fcda065cba602f`; Mathlib revision `59eeb892afd065d2c2235b764388c2ea2f47e00b`.

Downloaded the individual Lean files pinned to that GitHub commit and verified their Git blob hashes against the returned tree. Downloaded the pinned official compiler and Mathlib plus its manifest's exact dependency commits. Built all 12 project modules locally from source in dependency order, then executed AuditCheck and the independent restatements. No source errors. The reviewed kernel-replay script was run independently: **all 20,480 transitive constants replayed** in a fresh empty Lean kernel, standard axioms only (propext, Classical.choice, Quot.sound); no unsafe/partial constants. This confirms the source theorem at its stated scope: sufficiently large girth, and the even interval in sufficiently large girth-487 minimal cores. It does NOT prove the new ungirthed theorem automatically. See [build log](Lean251/fang-build.log) and [external replay](Lean251/fang-kernel-replay.log).

## New Lean formal components

All six new files compiled successfully with the same pinned Lean/Mathlib. No `sorry`, custom axioms or native-decide. Some benign linter warnings remain. Named statements of greatest mathematical relevance:

1. [VivianShoreFormal.lean](Lean251/VivianShoreFormal.lean): `absorb_boundary_card` is a **graph theorem on actual Mathlib SimpleGraph**. Absorbing every external boundary vertex with at least two neighbors in S gives an outward edge cut no larger than the original external vertex boundary, provided all absorbed vertices have host degree at most three. Its proof charges each crossing edge to a distinct old boundary vertex, using actual finite neighbor sets. `multi_source_exception_bound` checks the abstract injection counting exceptions by distinct used flow paths.
2. [VivianCutCycle.lean](Lean251/VivianCutCycle.lean): formalized the internal vs outward edge partition, degree sum, and forest obstruction. `cubic_small_vertex_cut_has_cycle` proves that the physical full-cubic absorbed shore of size at least three and external vertex boundary at most four has a simple cycle. No graph existence asserted from arithmetic alone.
3. [VivianMinimalShore.lean](Lean251/VivianMinimalShore.lean): integrated the exact external definition `TheoremC.MinimalCore`. The truncated-degree deficit of a true cubic shore equals its actual outward edge cut. A smaller eligible shore strictly exceeds the qualification threshold. Lean proves the exact numerical cutoff f(s)>4 from s=5355 onward (kernel-reduced natural-power comparison, then a real logarithm inequality). Thus `minimal_cubic_failed_round_certificate` yields an actual cyclic induced shore of size ≤5354 and cut ≤4, under the documented degree, size and external boundary assumptions.
4. [VivianResidualFormal.lean](Lean251/VivianResidualFormal.lean): formalized the key new **multi-source residual-growth bound in Fangtang's real Flow01 model**, not merely a finite abstraction. The new observation is that a gate-free zero-cost reverse walk cannot begin at a used first source exit: its first reversed edge must reach that source gate. With one exit per gate and coverage of every boundary neighbor by a reachable vertex or source exit, the original source reversal-exception theorem therefore proves the new union-of-unused-source-gates growth bound. The theorem assumes the one-exit interface; actual instantiation by artificial gate vertices is a remaining task.
5. [VivianStallCertificate.lean](Lean251/VivianStallCertificate.lean): combined the new multi-source growth with the physical absorption, cubic forest, minimality and exact threshold theorems. **A stalled round satisfying the explicit clean-region, coverage, unique exit, and flow-value ≤4 assumptions forces a cyclic physical shore of size at most 5354 and cut at most four.** These hypotheses are not yet established at all required piece construction stages in Lean.
6. [VivianAdjustableAssembly.lean](Lean251/VivianAdjustableAssembly.lean): generic actual simple-path families with fixed endpoints and length interval in steps of two, concatenation with specified support intersections, and exact cycle closure for a target of the proper parity. The source's verified physical path-gluing lemmas are reused. Construction of those families from the new shore modules is not yet fully formalized.

A new [kernel replay audit](Lean251/VivianKernelReplay251.lean), adapted from Fangtang's reviewed audit, explicitly included the stalled-round, multi-source-exception and generic adjustable-family roots alongside two original source theorem roots: **22,035 transitive declarations replayed successfully** in a fresh kernel, three standard axioms, zero unsafe/partial declarations. See [actual final replay log](Lean251/vivian-kernel-replay251-final.log). Previous arithmetic file independently recompiled on v4.38.0-rc1 as well.

## Replay

The six new files and audit sit in one Lean module directory (called `Lean251` here). Add that directory and the externally compiled `TheoremC` project olean directory to LEAN_PATH in the Mathlib-pinned Lake environment. Compile the six in this order:

```
lean -o VivianShoreFormal.olean VivianShoreFormal.lean
lean -o VivianCutCycle.olean VivianCutCycle.lean
lean -o VivianMinimalShore.olean VivianMinimalShore.lean
lean -o VivianResidualFormal.olean VivianResidualFormal.lean
lean -o VivianStallCertificate.olean VivianStallCertificate.lean
lean -o VivianAdjustableAssembly.olean VivianAdjustableAssembly.lean
lean VivianKernelReplay251.lean
```

Source build used explicit `lean -o` in order Defs, WalkHelpers, Asymptotics, Extraction, CorePruning, SmallSet, Reservoirs, ResidualFlow, LocalTree, Linkage, Assembly, Main, then AuditCheck, audit/IndependentCheck and audit/KernelReplay. The source project and exact compiler/Mathlib are linked above; no external project source or executables are bundled here.

## Dedicated gate refinement (01:57 UTC)

[The checked gate-network file](Lean251/VivianGateNetwork.lean) now formalizes the separate physical host and routing graph with five dummy labels, one outgoing gate arc per designated exit, preservation of ordinary host edges, and the instantiated stall theorem using these gates. Artificial edges cannot pollute degrees, deficit or cycle statements in the host. [Compiler receipt](Lean251/vivian-gate-network.log): exit 0, standard axioms; this file was compiled after the recorded 22,035-declaration replay and is not included in that replay. Remaining work: existence of distinct dummy labels in protected resources, exact enumeration of the center incidences, mapping extracted routes back to host edges, and the repeated reservoir stages.

## Remaining proof obligations

Discharge the hypotheses of the now-checked dedicated gate construction at each actual center/module and map the extracted paths back to physical host edges. Formalize uniform clean-center counting, small-pocket pruning modification, repeated all-port pieces and reservoir allocation, bounded 2/3/4-pole supply and local gcd or admissible-path lemma, greedy signed selection of the two-unit blocks, and final global quantifier/scope. Existing principal branch as of this pass `8176676688b12e8138596ceadaa591dafd547da5` advances its triangle allowance independently. The unconditional small-core/degree-general #64 problem remains open. Do not label the large-core proof as Lean-certified until the top-level theorem is accepted with no sorryAx and only standard axioms.
