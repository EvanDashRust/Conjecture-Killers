# Erdős #64 · Prices supplied by a third arm · 26 December

Branch **research/erdos64-astra63**. Fetch and check the local worktree first, preserving unrelated files. This follows [the one-joint checkpoint](FoldHandoff.md), [the finite searches](FiniteHandoff.md), and [the initial gap audit](return_gap_audit.md).

**No full proof or certified counterexample.** The new projection works directly on its physical input, without an order comparison. Producing that input in a graph of the conjecture is still a separate problem. The applications to successful children and failed folds continue to assume an embedded subgraph of a 3-connected graph, all host incidences away from the sparse cut, and a growing sequence of orders at most the one-defect minimum. That sequence makes every finite one-defect comparison available inside a contradiction. It gives no exclusion of an unknown finite minimum.

## New proofs and where to resume

1. [d22a4fd](https://github.com/EvanDashRust/Conjecture-Killers/commit/d22a4fd894625c0d70845e6211bc62e3a6626479). [An adjustable approach of arbitrary cost](arbitrary_gate.md) forces a successful fold almost everywhere given a bounded-diameter menu with gcd of differences one or two. [A bounded patch on a linked approach](patch_on_link.md) is negligible at **any** position. The proof retains the whole owner's original rail when pairing paths. In the small-transversal case check the new contact to the transversal and the location of the patch in a failed block.
2. [0f60fe4](https://github.com/EvanDashRust/Conjecture-Killers/commit/0f60fe4316c7f3556f1b031357e77a0f0603c762). [Fixed difference windows](fixed_difference_windows.md) use a single difference f, even with odd factors and variable prices below the square-root scale. For distant tips, three arrivals at a tiny blue bin give a substitute between two red sites with large absolute discrepancy. Use one triple per blue bin. No sign is inferred for the detour savings. For nearby tips the quantitative shortfall still matters.
3. [d65dbc4](https://github.com/EvanDashRust/Conjecture-Killers/commit/d65dbc44483b7ee26a3981783e752a5dc80c7d6c). [Side projection](side_projection.md) replaces the gcd restriction in the simple main bin graph, given f consecutive prices on each side arm. A moderate expander gives two disjoint short routing sets by sequential sampling and pruning. Each selected piece can join two eligible records at every price in a factor-three interval. The incidence multigraph on pieces and target bins is a forest. **Use the corrected pricing in the current file.** Subtract the two run starts before choosing a work arc. Their sum can exceed its switching width. This handles a **single shared physical target site** as well as many target sites.
4. [9fbb47c](https://github.com/EvanDashRust/Conjecture-Killers/commit/9fbb47c94b922b72876fe7637d0aaa808606b30a). [Three-tip ladders](side_ladders.md) handle the repeated main bin pairs at the transition near the square of the main price. On many turns pay for just **one** unlocated run, using short initial prices everywhere else. On two arms use the connector's total growth and the freedom to interchange the roles of the arms. The [fixed-difference restriction](fixed_gate_restriction.md) describes the residual opening in a deepest failed block.
5. The separate [finite checkpoint](FiniteHandoff.md) includes the subcubic order test and [incidence fibres](projection_fibres.md). Distinguish the unrestricted one-defect, unrestricted two-defect and subcubic two-defect minima.

## Specific remaining question

A fixed difference f at the gate can still leave the direct tail price p with a largest successful child of price Q greater than \(p^2\log^j p\) for every fixed j but \(\log Q=O(\log^3 p)\). The opposite tip after a possible reference is on the same packing path with almost no shortfall at that scale. On many nearly neutral rungs one still gets wide **step-f** grids by [moving crossings](neutral_weave.md). To double a comparison power the two deficits, minus the actual accesses, must sum to the right residue. Equal deficit classes need not suffice at f with an odd factor. Check independent exposures of the same direct label at smaller scales, and possible additional changes on the intervening rail. Beyond that special obstacle, arbitrarily long single-price approaches and the existence of many successfully folded weak pieces are still open. An exclusion of failures alone would not settle the latter.

## Reproduction

From this directory, with Python assertions enabled and standalone Lean 4.34.1, run

~~~sh
python -B check_patch_link.py
python -B check_projection_fibres.py
python -B check_fixed_difference_windows.py
python -B check_side_projection.py
python -B check_side_ladders.py
lean TwoSpectrumParity.lean
lean ResidueWindows.lean
lean SideProjection.lean
~~~

All five Python outputs matched their tracked receipts on a fresh extraction of the fetched 9fbb47c blobs. The Lean files import Std. [Window and residue report](residue_lean.txt) · [switching and centering report](side_projection_lean.txt). The two files with new integer results also passed 4.33.1 and 4.36.0. Neither these checks nor the earlier [failure tree calculation](FailureTree.lean) formalize the graph reductions or their asymptotic estimates.
