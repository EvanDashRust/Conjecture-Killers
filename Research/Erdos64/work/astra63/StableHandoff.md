# Erdős #64 · Prescribed paths and residue windows · 26 December

Resume on **research/erdos64-astra63**, checking the remote branch first. The mathematical checkpoint is [865142f](https://github.com/EvanDashRust/Conjecture-Killers/commit/865142f0b87e1d3f7ca48fdca3d7c0d35be818b5), after [core and first-hit descent](MenuHandoff.md). Leave unrelated local work intact.

**Status.** No full proof or certified counterexample. The statements in [the stable modulus note](stable_expander.md) and [the prescribed path construction](prescribed_anchors.md) are written arguments, independent of the order comparisons and embedded hypotheses. These are asymptotic statements about an expanding region. They do not ensure that the arbitrary finite [one-defect minimum](terminal_comparison.md) has such a region with compatible exterior prices. [The earlier core closure](fresh_core_closure.md) already excluded large qualifying incidence cores under its fixed small tests. The new target here is a specified length through two specified anchors in the presence of exclusions.

## What to use

* In a vertex expander J of order n and expansion \(R^{-2}\) or better with \(R\ge\log_2(2n)\) sufficiently large and \(n\ge R^{1000}\), there is an induced expander E missing at most \(R^{325}\) vertices. On the central skeleton all through prices are potential sums modulo \(H\le40R^2\), with twice every potential zero. Anchor sets shrink and H can only increase by divisibility under further large prunings. Start at a choice from which one more allowed deletion cannot increase it.
* In E every price from \(R^{40}\) to \(n/R^{14}\) of that residue occurs between the two anchors. The same holds after up to \(R^{10}\) site exclusions under a two-end reachability test. Every long cycle is a multiple of H and all such multiples occur throughout the stated cycle interval. [Fixed returns](outside_residues.md) gives the exact cycle condition, arbitrary pairs in E and two copied spoke passages to one physical outside vertex. Avoiding any two disjoint skeleton edges can cost 2-connectivity. The bounded-boundary count selects a compatible pair.
* [Residue windows](residue_windows.md) give an exact hit with a progression of step h from ordinary gaps of at least h independent pieces. The width cost is the sum of the largest h gap bounds minus one. Additional pieces can select the needed residue. The geometric packing hypotheses must be checked separately. In particular this does not allow repetition of a single physical route.

## Reproduction and scope

Run in this directory with Python assertions enabled and Lean 4.34.1. Only Std is needed.

~~~sh
python -B check_stable_expander.py
python -B check_residue_windows.py
lean TwoSpectrumParity.lean
lean ResidueWindows.lean
~~~

[Graph controls](check_stable_expander.txt) · [arithmetic controls](check_residue_windows.txt) · [Lean version and axiom report](residue_lean.txt). The two Python programs use only the standard library. They test the finite reductions indicated in their headers. The ten reported Lean statements cover the integer selection and exact-hit steps, including an unknown run, with no Lean graph verification. Both files also passed on 4.33.1 and 4.36.0. The seven Python receipts in the previous three checkpoints were replayed from fetched 7d53de2. Both additional Python receipts matched a clean replay of the fetched 865142f blobs.

## Research questions

Can an arbitrary large return core be cut into enough actual adjustable pieces, with a simultaneous outside connection on those same pieces? In the expander result even a constant multiple-of-three stretch can prevent the last power hit. The supported spokes, the minimum-degree constraints and the scales of the actual prices all matter. The general long-access and finite-order problems in the preceding handoff remain. The separate finite circumference and short-terminal searches must be used only with their completed rows and explicit completeness proofs.
