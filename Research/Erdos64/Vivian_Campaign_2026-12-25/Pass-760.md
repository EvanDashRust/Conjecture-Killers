# Pass 760 — Exact endpoint normalization of the four remaining radius-six P5 seeds

1 January 2027 UTC. This is a focused structural reduction of the previous finite radius-six frontier, not a larger graph census or a new radius floor. [Pass 692](Pass-692.md) closed 811 of 815 coherent five-site outer-path seed classes, leaving 50,272,399,402. These four still remain possible in the logical sense that their exclusion proofs are incomplete. We prove that all their purported embeddings must extend one of **thirteen explicitly normalized endpoint-complete supports**.

Let H be a hypothetical free-center graph of radius six, all noncenter sites full and no dyadic cycles. Its sixth sphere has no P6 by [Pass 691](Pass-691.md). Thus if it contains P5, every genuine coherent ascending-arm realization of any such P5 has canonical partition key in the exact four-class residual bank of Pass 692. This follows by applying the 811 previous individual exclusions to actual parent choices; it imposes no new optimization or guessed rank.

## 1. The stronger compulsory endpoint move

A radial seed consists of five actual outermost sites \(v_0,\ldots,v_4\) joined along the P5 and their coherent shortest-parent tree to the center. Each endpoint has two represented incidences. In an embedding it needs at least one further incident edge.

* A new sixth-sphere neighbor outside the displayed five sites would extend the existing P5 to P6, impossible. The only same-layer option is therefore a chord to another displayed site.
* Otherwise the unused edge goes strictly upward. Follow any actual ascending route from the new neighbor until first encountering the represented support (the center ensures such a meeting). If that first site has height b above the outer layer, the route from the endpoint has exactly b edges and strictly increasing heights. Its interior is fresh.

This eliminates all descending-then-ascending options at an outer endpoint without needing the general valley search. Keep the first actual extra incidence at the left endpoint, then perform the same selection at the right endpoint if it is not already full.

For each listed extension, the old-path test rejects it if it makes a literal cycle of length 4,8,16,32 or 64. On the augmented support inspect every actual five-site zero path in both orientations, and all its coherent ascending parent choices. If any resulting canonical partition key is outside the four residual keys, the extension is impossible by the already-proved 811 exclusions. All refusals are thus actual graph realizations, not approximate parent-tree signatures.

## 2. Exact roster and endpoint completions

The self-authored replay reconstructs the generator from Passes 687 and 692 in the same ordered vertex-insertion order, with the same canonical first-appearance partition names and reversal symmetry. Roster sizes through p=5 agree exactly: 1,6,37,293,1505 ordered supports and 1,6,24,187,815 representatives. We use the original zero-based representative indices.

| Index | Exact canonical key | Left endpoint options | Right endpoint options (before left completion) | Joint surviving supports |
|---|---|---:|---:|---:|
|50|012340123401234012340001000000|2|3|6|
|272|011230112301123011230110000000|2|3|6|
|399|011200112001120011200000000000|1|1|1|
|402|011020110201102011020000000000|3|1|1|

The two final joint supports of 399 and 402 have exactly the same labelled adjacency, heights and P5 site order. In 399, the right endpoint already sees parent 5, and in 402 it already sees parent 10. In both, the left endpoint must acquire the chord between zero sites 6 and 16 and the right endpoint must see both height-one parents 5 and 10. This is an actual identity of labelled graphs, certified by readback of complete adjacency arrays, not a heuristic graph-isomorphism match. All four starting classes together therefore yield 6+6+1=13 distinct supports after this explicit duplicate removal.

## 3. Next full-star queries (not closures)

For each joint support, I computed the minimum number of surviving options at a deficient noncenter site using the ordinary Pass 688 valley-extension theorem (which depends on Mabel's radius-five theorem), exact literal old-path refusals, exact P6 refusals and the four-key test above. The following choices are sufficient for a subsequent full proof search, provided every unrefuted option is genuinely explored.

| Original seed | Ordered endpoint attachment targets in replay | Chosen deficient site | Unrefused options |
|---|---|---:|---:|
|50|1,1|5|15|
|50|1,17|21|1|
|50|1,24|25|8|
|50|3,1|5|10|
|50|3,17|21|5|
|50|3,24|25|8|
|272|1,1|5|7|
|272|1,13|17|1|
|272|1,20|5|8|
|272|3,1|5|4|
|272|3,13|17|1|
|272|3,20|5|5|
|399/402|the common support|4|2|

The exact data for the options (target, length) are in the receipt. In the common support site 4 has only the route to the center 0 of length nine or the route to old height-five site 1 of length three. Three other supports immediately require one specific valley extension. These are real compulsory moves but are **not** proof leaves. An exploratory recursive replay of the common support was stopped before any verified closure; it contributes no exclusion.

The full row-five proof remains open. The endpoint normalization eliminates most local freedoms and gives a shared small representation of the remaining cases that can be combined with the four-edge escape theorem in [Pass 759](Pass-759.md), rather than starting any new graph-order search.

[Exact native JS replay](check_pass_760.js) and [receipt](check_pass_760.txt). The checker enumerates the fixed small radial seeds, literal paths and actual coherent ancestors only; it does not run the old repository scripts, enumerate unknown-order graphs, or claim Lean verification. No radius-six theorem, global vertex ceiling or full solution is asserted.
