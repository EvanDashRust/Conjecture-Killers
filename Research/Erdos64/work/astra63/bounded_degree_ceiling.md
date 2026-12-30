# An absolute circumference bound at bounded logical degree, without a raw interval hypothesis

30 December 2026 UTC. Written synthesis using the cited earlier results, some with computational dependencies. All constants in this note are **unevaluated**. There is no inference ruling out a fixed finite obstruction, and no degree bound on the physical interiors of the slots is assumed.

## Theorem

Take any actual ordinary derivation strictly below the one-defect order N, using the [usual physical convention](general_pole_geometry.md#physical-bodies-and-decomposition) and M for its largest opened logical circumference, increased to three. Use a family of derivations instead if the [pricing parameters](cardinality_prices.md) are taken over the family. Fix \(c>0,\Delta<\infty\). Suppose an opening contains a simple logical circuit of length at least \(cM\), has maximum **logical** degree at most \(\Delta\), and is one of these:

* a proper occurrence,
* an enclosed root as in [clipped routes](clipped_routes.md#1-scope), including a root block in a genuine bivalent ring,
* an opening at a root with interval excess \(E\le C_1 K\), with \(C_1\) fixed.

Then
\[
                           M\le C(c,\Delta,C_1) .
\]
Include the fixed enclosure constant among the dependencies if using a general enclosure. The degree condition is only on that one opening. There is no assumption on degrees in its proper descendants or in the surrounding graph.

No [V test](v_circumference.md#statement) on any smaller ordinary body is required. In particular in the bivalent branch at a genuine one-defect minimum it suffices that **one** opening attaining M have bounded degree. This gives an absolute physical circumference and order bound in that class via [the maximum estimate](nearly_linear_prices.md) and [the ring conversion](clipped_routes.md#4-global-physical-consequences). The no-defect cubic branch is a separate comparison.

## Proof by contradiction along a growing sequence

Assume such openings exist with \(M\to\infty\). They are eventually rigid. The physical orders grow and are strictly below N. Thus N would be infinite here. In particular fixed-order comparisons on graphs with at most one bivalent are licensed. The latter observation alone would not rule out a growing sequence of **two**-bivalent ordinary bodies.

1. Choose the maximum-score circuit C of [mixed score ladders](mixed_score_ladders.md#1-mixed-score-and-statement). The score is the sum of a large fixed constant per step and the true slot maximum clipped at \(M^{.95}\), with integer rounding. By [the path and circuit estimates](clipped_routes.md), \(m=|C|=\Theta(M)\). These scores have no use as physical prices. The actual circuit transfers need only the true choices in the slots.
2. On this C, the [two-rail application](two_rail_tails.md#4-consequences-at-a-long-circuit) gives two disjoint arc paths P,Q and \(\Omega(M)\) disjoint C-ears of bounded **true maximum**, each with a tip on each path. In particular each has bounded logical length. The macroscopic distance application is legitimate on the newly selected C because the [tile inequality](linear_rim_spans.md#1-statement) holds for **any** logical circuit of length at least a fixed positive fraction of M. It requires no genuine length optimality of this C. Color P red and Q blue, using separate colors for the at most two remaining intervals.
3. At the same time [logical localization](mixed_rim_localization.md) applies to this entire C. It gives the remote-path estimates for every fixed tolerance as well as the finite regions used there. In detail, the [price-class ladders](mixed_score_ladders.md) for paths using a nonbare slot are cut into short windows and tested by genuine single-circuit rethreadings. A remote midpoint needs a third approach because only the marker was removed from a 3-connected skeleton. Bare ears are charged by a marked-path cut and the embedded order bound. Every long-path count here is a disjoint packing count.

4. Pass to a joint local limit rooted uniformly at the logical sites of C, with the orientations, color intervals, price marks, finite slot data and region flags. In this limit the rim gives disjoint lines, each monochromatic. The event E that the root component contains two line colors is invariant and of positive probability. Indeed a positive fraction of the finite rim sites have a bounded-length path to a site of another color by step 2. This is a bounded-radius event and persists in the limit.
5. By [the price barrier](mixed_price_barrier.md), on E all slots in the root component have finite true maximum, and the outgoing line maximum has finite conditional mean. The proof uses a maximal disjoint matching of high-priced bounded-length ears. Its ladder rails have just one color per ladder except for a negligible number of breaks, by the tail theorem. The spaced link test then prevents travel from an occupied line to a different color even through a finite sequence of ear visits. The assertion on the whole component requires the final no-hanging argument of step 3.
6. Apply [conditional fragmentation and lifting](finite_component_lines.md) on E. The initial omissions are only at the marker ends, the required three-neighbor test holds off the padded marks, all actual slot interiors are full, and the graph is a genuine expansion below N. The nonbare edges have the unconditional unit step. Fixed true maxima bound physical order on single slots. The remote hypothesis is step 3. The finite-price comparison is made only after restricting to the positive-probability event of step 4 and verifying every visible price in step 5. In particular no assumption on the volume of a randomly sampled slot is needed.

The last step gives almost surely just one line on E. This contradicts its definition, proving the theorem.

## What the contradiction uses

In the last step the [one-ended](line_root_one_end.md) and [two-ended](line_root_two_ends.md) results concern **ordinary physical** graphs. The event with at least two lines suffices in both cases. No local maximality of an actual price on a lifted line is needed for the multiple-line assertions. Nor is it assumed that a rise in mixed score increases some given physical cycle length.

In a single fixed finite example the upper bound just proved has no evaluated threshold, and its proof does not decide whether a raw failure already occurs at a smaller fixed order. [Finite controls](check_mixed_score.py) and [receipt](check_mixed_score.txt) cover the short exchanges, price scales and some local visibility charges. They give no mechanical certification of the limiting arguments or their structural inputs.
