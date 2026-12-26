# Pass 157 third addendum — exact three-port patterns and an order-reducing shore replacement

The general rooted treewidth-four final-deficit census has 109 degree-deficit-three configurations. A detailed literal recount shows that **all 109** have three distinct degree-two roots (no root with degree one). All other vertices have degree≥3. For cubic induced three-edge shores this means the three external incidences are at distinct vertices whenever the width-four common-bag hypothesis holds.

The three root-pair masks can be represented by their unordered multiset: every permutation of the three pairs is induced by a root-label permutation. The six exact patterns, with maximum order from the production fixed point and a literal representative attaining it, are:

| Pattern | Pair menus (multiset) | Configurations | Attained / upper order |
|---:|---|---:|---:|
| 0 | [1,2], [1,2], [1,2] | 1 | 3 |
| 1 | [3,6], [2,6], [2,6] | 25 | 7 |
| 2 | [2,6], [2,6], [2,6] | 9 | 7 |
| 3 | [2,7], [2,7], [2,7] | 25 | 8 |
| 4 | [3,7], [3,7], [2,7] | 15 | 8 |
| 5 | [5,14], [3,14], [3,14] | 34 | 15 |

The census's representative minima equal its derived maximal orders for each pattern; only the upper bounds and attained representatives are used below. [Data and origins](GeneralThreePoleDetailed.json).

## Rooted substitution lemma for three-edge cuts

Let H be a rooted shore in a minimum counterexample, with exactly three external cut edges at three distinct degree-two roots, all other internal degrees≥3. Suppose a smaller finite simple target-cycle-free pole P has the same three labelled degree-two roots, and each of its actual root-pair path-length menus is a subset of H's corresponding menu. Replace the shore by P and retain the three original external edges at their corresponding labelled roots. All degrees remain≥3, and the graph is smaller and simple.

Every simple cycle crossing a three-edge cut uses exactly two cut edges (any cut is crossed an even number of times, and only three are available). Thus its portion inside P is one physical simple path between two roots, of a length present in the corresponding H menu. Substitute that physical path in H; it intersects the outside cycle only at the chosen endpoints, and gives exactly the same total cycle length. Although the third root may be an interior site of the substituted path, its external edge is not used by the cycle. A cycle lying entirely outside is unchanged, while P itself is target-free. Therefore a dyadic cycle in the smaller graph would lift, a contradiction to minimality. This is an order-reducing replacement obstruction, unlike a homogeneous tiling argument.

In particular pattern 3 with order greater than seven is impossible in a true minimum host: use the seven-vertex representative of pattern 2 whose three pair menus are all [2,6], each a subset of [2,7]. Its entire physical path menus are covered (it has only seven vertices), and its target-free property was checked in the ordinary catalogue. A cubic target-free rooted three-edge shore of this pattern therefore cannot occur at order eight. The other order-eight pattern has two menus lacking length 2, so this particular replacement cannot be applied. No claim excluding the fifteen-vertex pattern.

For comparison, a direct degree-sequence enumeration on seven vertices with three prescribed degree-two roots and four degree-three interior vertices, rejecting C4 incrementally, produced 96 labelled graphs. Their turn triples are [2,6] three times (24) or [3,6], [2,6], [2,6] (72). None has at most one length-2 menu while all turns are within [2,7], so no cubic seven-site replacement for pattern 4 occurs in this enumeration. General higher-degree replacements of other orders are not excluded by that check.

The substitution lemma can be applied in arbitrary host width, provided the actual shore and replacement meet its menu conditions. It uses minimality directly and does not assume global module supply. The unrestricted conjecture remains open.
