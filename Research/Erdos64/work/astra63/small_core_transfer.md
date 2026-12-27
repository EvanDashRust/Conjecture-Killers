# The small-core question in cubic hosts

**Status.** The [Vivian 248](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-248.md), [249 and addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-249-Addendum.md), [250](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-250.md) and [251](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-251.md) results concern large minimum-cardinality truncated-degree cores. The results below use an alternative geometric argument and separate exact finite descents. They do not establish that a globally minimum-cardinality core grows with host order. The unrestricted conjecture and the least finite case remain open.

## What follows independently of growth of the minimum

Fix a connected simple bridgeless cubic host H with no dyadic, and a positive integer B. The following outcomes are obtained without assuming that H has order below a one-defect minimum.

1. A local two-shore can give an **explicit smaller bridgeless cubic counterexample**. The [ring and three-copy comparisons](pocket_amplification.md) use order at most \((4M-1)M,\ M=3B+2\). The decrease is strict above that order. These are comparisons in the bridgeless cubic class itself. A failed narrow-detour test would in fact give arbitrarily large bridgeless cubic examples with uniformly bounded minimum cores. This last statement is conditional. No failing piece has been found. A [separate attachment construction](pocket_amplification.md#why-a-host-order-growth-principle-needs-more-hypotheses) shows that a growth assertion for all connected bridgeless hosts of any fixed maximum degree, even allowing cutvertices, would by itself resolve the conjecture.
2. If the specified tests pass, [the cubic pocket theorem](cubic_pockets.md) bounds the order of any marked physical fragment by \(C_B(1+|Z|)\) when every unmarked connected set has at least two outside neighbors and those with exactly two have order at most B. The proof uses [a modification of simultaneous three-fans and line limits](pocket_limits.md) and [bounded regions in the geodesic estimates](pocket_geodesics.md). These are written arguments conditional on earlier geometric inputs, with an unevaluated \(C_B\). In particular a fixed upper bound on the smaller side of every two-edge cut now suffices for an order ceiling or the first outcome, regardless of core size.
3. Without a bound on the smaller side of the cuts, the second outcome forces a linear packing of disjoint physical two-edge shores with orders in \((B,D_B]\) for sufficiently large H. For \(B=2451\) each qualifies for the core threshold. Indeed \(b(S)=2\) and \(f(s)=s/(100\log_2(2s))\ge2\) from 2452 onward. In each such S choose a minimum-cardinality qualifying subset of S. It is inclusion-minimal in H. These choices are pairwise disjoint, bounded in size, and each has the strict inequality on all proper subsets. They are not necessarily globally minimum in H. Any transversal meeting all inclusion-minimal qualifying sets must therefore have linear size. The presence of one small core alone gives no information about that transversal.

For comparisons at an unrestricted order minimum, the [alternative bounded tests](cubic_pockets.md#two-local-conditions) have better failure thresholds, giving an unrestricted smaller counterexample as soon as \(|H|>2B+1\). This threshold addresses local failures only. It is not an explicit threshold for the geometric second outcome.

The following numbers are ceilings on **output order in a failed local comparison**. They separate the minimization conventions at three convenient choices of B. The right column uses the original plus-one detour and the two-price opening, and gives an explicit graph. The middle column uses the stronger detour test on fewer sites and the one-defect theorem in its failure implication. Its smaller graph need not be cubic. These B values do not assert that a three- or four-edge shore is itself a two-edge shore.

| B | Unrestricted output order at most \(2B+1\) | Bridgeless cubic output order at most \((4M-1)M\) |
|---:|---:|---:|
| 2451 | 4,903 | 216,376,745 |
| 3876 | 7,753 | 541,015,970 |
| 5354 | 10,709 | 1,032,192,320 |

Here **only** \(M=3B+2\) denotes a test size, distinct from any global two-defect minimum. A strict decrease requires the input order to be greater than the corresponding output bound, or a separate comparison of the actual orders.

## A tree of qualifying two-edge shores

A direct iteration is useful here. Fix integers \(h,k\ge1\) and take \(B_0=2451\). Choose thresholds strictly increasing with
\[
                     B_{j+1}>C_{B_j}(8+9k).
\]
Use the explicit comparison alternatives above with \(B=B_h\), so all lower thresholds are licensed as well. In the successful-test branch, for sufficiently large H there are linearly many disjoint two-edge shores of bounded order above \(B_h\).

In any such parent S of order above \(B_{j+1}\), mark its two ports, all their internal neighbors and enough sites to have at least three marks. There are at most seven marks. Every unmarked set in \(H[S]\) retains its full star in H. The maximal disjoint collection of inclusion-minimal unmarked interiors of order above \(B_j\) behind exactly two vertices, as in [the physical cut calculation](cubic_pockets.md#reduction-on-physical-edge-cuts), has size at least \(3k\). Otherwise adding three marks per chosen interior gives \(|S|\le C_{B_j}(8+9k)\). Enlarge these interiors to actual two-edge shores in H as in that calculation. All the added sites are in S and avoid its ports because every neighbor of either port was marked. After disjoint thinning there are k children, each physically contained in the parent away from its ports. Iterate to depth h. All nodes qualify and all have bounded order for these fixed parameters. Private support here means disjointness of siblings. It gives no assertion about simultaneous visits to arbitrary siblings on a terminal path.

This is a bounded-local-test variant of the [earlier tree supply](low_density.md). The order-independent license is important. Ordinary inclusion trees alone do not measure genuine branching of the cut decomposition, since long strings around a single series class could also contain nested intervals.

## Genuine branching and exact finite tests

* [Two-edge layers](connected_two_cuts.md) give a finite dichotomy for nested pairwise edge-disjoint cuts with connected intervening layers of order at most B. The number of layers is \(O(B^2)\) with an explicit bound, or a strictly smaller bridgeless cubic counterexample is constructed. [Bounded mean order](mean_connected_layers.md) suffices with an explicit bound exponential in the square of its logarithm, by the finite entropy selection argument. The local classification is by cubic two-mark caps, and the final length test uses three clock positions and two phases.
* [A finite maximum-passage comparison](cut_clock.md) has no hypothesis on the order or mean order of a layer and allows arbitrary degrees under the stated smaller unrestricted comparisons. With maximum two-track totals \(t_i\), total advance L, and largest outer terminal length \(b_h\), a bounded-cost supply of steps throughout the clock forces a linear-sized contribution from \(b_h-L\), a large single advance, or a large interval with too few steps. Under a longest-path choice through all cuts, \(b_h-L\) is just the starting terminal maximum. There is also a version charging runs of disconnected layers. The finite proof uses physical caps and a counting argument for translations by powers of two. It makes no use of a growing sequence.
* [Unbounded series strings](unbounded_strings.md) treats a 3-connected cubic skeleton with t missing slots. Each remaining slot can have arbitrarily many serially joined two-port graphs of bounded individual order B. Under bounded local tests the skeleton order is \(O_B(1+t)\). The number of constituents on the nonbridges is bounded by an explicit multiple of skeleton order. No arbitrary expansion is shrunk to a unit edge in a length calculation.
* [Rank of the tree of atoms](cut_branching.md) now gives an order bound or strictly smaller unrestricted obstruction at each fixed rooted Strahler number. Neither 3-connected atom size nor the number of pieces in a series class is bounded in this statement. The version with an additional atom-order bound has a fully specified recursion without the geometric line estimates. The unrestricted comparison in the general version must not be applied merely by minimum order in the bridgeless cubic class.

The missing case permits unbounded genuine branching, widely separated prices and small globally minimal cores. No statement here proves that such a graph exists or can be reduced at every finite order.

The accompanying [second audit](chain_audit.md) gives a shorter input for the finite chain argument. [Two signed changes](signed_two.md) and the [two-marker proof](marker_lift.md) allow a direct [chain bound](chain_bound.md) even where a single step has not been supplied. Both physical comparison tests on a rung use the nonunit lower bound three. The stand-alone two-price counting lemma was corrected at review.

## Reading order and verification limits

The direct constructions in [pocket amplification](pocket_amplification.md) and the two-price image count there use no geometric transfer. The [finite layer](connected_two_cuts.md) and [mean layer](mean_connected_layers.md) bounds use that count, the cited fixed-pair and two-mark path lemmas and finite arithmetic. The last entropy improvement is optional. The [maximum-passage comparison](cut_clock.md) uses neither the cubic step classification nor any geometric transfer for its main inequality. Actual activation is an explicit hypothesis in its useful special case.

For the geometric route, [pocket limits](pocket_limits.md) supplies the two-ended and fan arguments. [Pocket geodesics](pocket_geodesics.md) uses its two-ended part. Then [cubic pockets](cubic_pockets.md) applies both to actual cycles. [Arbitrary strings](unbounded_strings.md) revisits those three arguments, in particular the control of unbounded fanless regions and uniform-root sampling with a positive fraction of skeleton vertices. [Cut branching](cut_branching.md) uses arbitrary strings only to bound atom orders. If atom orders are given, its effective variant needs just finite inputs. The references from the local lemmas back to the setup of the transfer specify their hypotheses, without using its conclusion.

## Verification

Run with Python assertions enabled.

~~~sh
python -B check_cubic_pockets.py
python -B check_pocket_amplification.py
python -B check_cut_branching.py
python -B check_cut_clock.py
~~~

The [topology](check_cubic_pockets.txt), [amplification](check_pocket_amplification.txt), [branching](check_cut_branching.txt) and [clock](check_cut_clock.txt) receipts check particular finite steps. Several fixtures have dyadics by design. Their use is to verify cuts, contacts, formulae and physical paths, not to stand in for counterexamples. No large-order numerical search or new Lean certificate is involved.
