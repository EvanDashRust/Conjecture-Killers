# The occupation exclusion on an arbitrary long cycle carrying a reserve

31 December 2026 UTC. We use [reserved arcs](reserved_arcs.md) and the localization idea of [uniform switch rank](uniform_switch_rank.md#4-localizing-the-rank). Here a support can involve three separated intervals, and the choice of pairing may depend on the current circuit. The smaller sign list in [the matching proof](unordered_occupied_matchings.md#3-alternations-without-an-upper-cost-per-step-on-the-axis) works without change. A bracketing approximation to a power is unnecessary.

## 1. Claim

Take the physical G and damaged F of [reserved arcs](reserved_arcs.md#1-holding-private-regions), of order at most \(n\le2N\). More explicitly take n as the ambient order, with original low count and total damage cover each \(O(n^{1-\epsilon})\) at fixed \(\epsilon>0\). Let C be a simple cycle of F of length
\[
                              m=n^{1-o(1)}.
\]
Assume a reserve in F, meeting C in a nonempty closed arc with distinct ends and giving an interval of prices of width \(G=G(n)\to\infty\) between those ends. The order of the reserve is \(O(n^{1-\mu})\) at some fixed \(\mu>0\). We can decrease G to ensure \(G\le\log(2n)\).

On the complementary path the exclusion of [all spans](occupied_all_spans.md#1-statement) holds. Namely, require the column changes in F to miss the entire reserve and to meet C just at their two nonreserved tips. As there, allow arbitrary order, repeated tips, unit or ordinary columns, two-step columns armed at their midpoint, or actual powers from the remaining positions to exterior labels H. These latter arms need not be in F, but they and the other pricing witnesses are genuine in G. Keep the same privacy and avoidance assumptions; count any H positions on the path as holes. If z' is the number of positions without a column or power arm and \(h=|H|\), then
\[
                       h+z'\le n^{1-\xi}
\]
is impossible along this sequence for any fixed \(\xi>0\). Here we may omit the two ends meeting the reserve.


## 2. Localizing adaptive price lists

Take \(0<\lambda\le1/4\) for a bound \(O(n^{1-\lambda})\) on the diameter of the original 2-connected block of G containing C, as in [many prescriptions §2](many_prescriptions.md#2-two-distance-observations). Choose
\[
       0<\zeta<\min(\lambda/100,\mu/4,1/10),\qquad
                      U=\lceil n^{1-\zeta}\rceil.
\]
For the occupation argument take \(B=\lceil n^\beta\rceil\) with \(\beta>0\) smaller than \(\min(\zeta/100,\xi/10,10^{-8})\). Consider a collection of bin-disjoint systems involving at most three B-site bins each on the complementary path and private changes within them and their attached supports. No support may use an edge or site of the reserve. Drop from consideration a partial end bin if needed and take all selected bins with at least two sites. The full supports including bins are disjoint.

Suppose each such system can be activated in any current tour containing its as-yet-unchanged intervals in any order or directions. An activation keeps one tour, leaves a single fixed pairing for all choices in this system and supplies a nonconstant set of prices of diameter \(O(B)\) with difference gcd at most G. This includes the case where one may use the original pairing with its original price among the choices. No sign condition is needed. Each choice gives disjoint paths within the system without an additional closed component; for two parts of the same underlying bin the straight connector between them is included in the region. All new paths miss the other systems and the unaltered parts of the original cycle except for their own prescribed ends.

We claim at most
\[
                             O(n^{1-\lambda/4})                  \tag{2}
\]
systems are possible.


Discard systems of order above \(U/2\), at cost \(O(n/U)\). Along the open complementary portion of C give every involved bin as a single item the weight of its whole system and every other site weight one. The sum is at most \(4n\). Group consecutively at weight at most U, obtaining \(O(n/U)\) blocks. Label the systems by their sets of at most three blocks. If the count exceeds (2), a label has at least \(n^{1-\lambda/3}\) members for large n, since \(3\zeta<\lambda/12\).

Use just this label. In its at most three blocks take the union of the block arcs and the selected systems as one region. It has order at most \(3U\). Activate these systems in any order, retaining the entire chosen list at each. Unused bins on the circuit are intact. The orders or directions at intermediate steps are those of the actual current single circuit obtained with any one earlier choice per system. The choices retained at any one step have the same boundary pairing, so remain simultaneous with every later step. The final exterior connections determine a single pairing of all region ends by internal paths, with no other closed part since the resulting circuit is connected and contains the reserve. This argument also permits an individual activation over three intervals. It does not turn an arbitrary pairing into a valid transition.

At least \(n^{1-\lambda/3}/G\) of the activated menus have the same difference gcd d. Freeze the others and apply [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) after translating minima and dividing by d. The summed width is at least the count of these nonconstant menus and the losses in the original units are \(O(B^2)\). The total prices at this fixed pairing therefore give an interval of width \(\Omega(n^{1-\lambda/3}/G)\) on adding the separate reserve, since \(d\le G\).


Use as reference one of the resulting cycles \(C'\) keeping the reserve at its original arc. The length \(m'=m+O(U)\sim m\) is still \(n^{1-o(1)}\). It is in the original block since the two cycles share exterior edges. The region meets \(C'\) in at most three arcs in **the pairing just obtained**, and the reserve is a separate arc. As in [the uniform rank application](uniform_switch_rank.md#5-use-the-new-pairing), the volume allowance of [reserved arcs](reserved_arcs.md#1-holding-private-regions) on \(C'\) is \(n^{1-o(1)}\), larger than \(3U+O(n^{1-\mu})\) by a diverging ratio. Its forbidden width is at most \(n^{1-\lambda/2+o(1)}\). This contradicts the preceding interval and proves (2).

## 3. Substitution in the occupation arguments

Every place in [all spans](occupied_all_spans.md) and [part I](occupied_repeated_setup.md) calling on the bracketing data is one of these activations:

* the local congruence test and the two-bin skip;
* the two opposite swaps from stars or two fixed eligible pairs, including the purely unit saving at most \(G/2\);
* the alternating groups of [the matching argument](unordered_occupied_matchings.md#3-alternations-without-an-upper-cost-per-step-on-the-axis), for which the end letters can be chosen in the current exterior orientation. The common sign there is stronger than we need.

The first two are in the original pairing. All diameter bounds are \(O(B)\). Systems use disjoint bins and only genuine column choices. If discarding a partial bin charge all its tips after the high-degree cutoff, costing at most \(O(MB)\) positions in [the notation there](occupied_repeated_setup.md#2-bins-and-cleanup). The losses \(O(M B n^{1-\lambda/4})\) in place of \(O(M B G T g_*)\) fit the same allowance by our choice of \(\beta\). The remaining estimates concern actual unit rows, arm closures and fixed-power projections, not a particular target power. Thus [the conclusion](occupied_all_spans.md#7-realignment-and-conclusion) applies to the complementary path, proving §1.
