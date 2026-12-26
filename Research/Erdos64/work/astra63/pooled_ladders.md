# Physical amplification on pairs of large bins

The [ordered-turn lemma](ordered_turn_fraction.md) lets one pool the short menus of **different** ladders, even with one parity and just a bounded menu on each rung. It needs neither a rich bare traversal spectrum nor an opening to any third label.

Use disjoint directed unit paths with m sites in a finite simple dyadic-free graph. Use disjoint consecutive bins within the paths, each of diameter at most H. On each of two distinct bins place disjoint rail intervals, one per bin. A ladder consists of these rails and rungs, the first endpoints increasing and the second endpoints decreasing in the respective path orders. Across the whole system all rail intervals are disjoint. A rung is a private family of simple paths between its tips with interior off the paths. Different rungs have disjoint supports, including their tips. Each has an allowed maximum in \([D,2D]\) and includes prices \(p+T\) below or equal to that maximum, where \(0\in T\subseteq[0,K]\) is integral and has gcd one or two. Other routes are irrelevant. Each rail has diameter at most D. Require at least \(4(R+1)\) rungs per ladder. Fix K and use integers D,R with
\[
                    R_0(K)\le R\le D,\qquad H\le RD/4096.
\]

**Conclusion.** In the simple graph of occupied unordered bin pairs the number of edges is
\[
                        O_K\big((D/R)\#\text{bins}\big).
\]
Only one ladder per pair need be available. Neither optimal packing nor any bound on host order is needed for this conclusion.

## Local choices and parity

Thin each ladder separately to \(R+1\) ranks of constant two bits: the maximum plus the two endpoint coordinates, and the menu baseline p plus the same two coordinates, modulo two. Use coordinates along each directed path. Trim both rails to the chosen extreme ranks. Call the first bit b of the edge.

At a bin the usable side of an incident ladder is the side facing the other incident ladder on a given simple logical cycle. The gap from one facing extreme to the other is a physical path of length at most H. If both facing sides for one edge are left or both right, the two facing tips are at **opposite ranks** 1 and \(R+1\). Otherwise both are at the same extreme rank. This is why equality of the later/earlier bits in the local orders of the rails is the useful condition.

For opposite sides use just the extreme rung at maximum. For equal sides start at the rank 1 tip on the appropriate rail. Cross an even prefix of the first R rungs, advancing along each rail in increasing rank, travel on the starting rail to the last rank, then use that last rung at maximum. All these are simple paths. No rail interval on this edge is used except within its own route. The visited portions advance strictly in rank on each rail. The last exit is fresh even if the last return to the starting rail used rank R. The facing boundary tips are visited only at the specified ends. In such a route, its length plus its two endpoint coordinates modulo two is the sum of the corresponding bits of the chosen rungs, since intervening rail lengths cancel intermediate coordinates. This also holds for the single-rung choice.

Choose one ladder for each occupied bin pair. Assign a bit to each bin to retain at least half the edges with b the sum of endpoint bits, by independent fair bits. Retain the inherited local orders. For any simple logical cycle of retained edges we will take baseline routes with bit b, so after adding the gaps the physical length is even. Gap lengths cancel their two coordinates and each bin bit occurs twice.

## The pooled menus

Suppose a simple logical cycle has l edges, g of them equality-good, \(g\ge l/64\). On each good edge reserve an even number u of initial crossings, rounding \(R/100\) down to even. Use the bounded menus on these ranks. Use maxima on the last rung and on each additional pair of crossings, initially taking no such pairs. At baseline the first u bits are all the same on that edge, so the route bit is b.

Across all \(gu\) menu occurrences there is an **even-step grid of sums of even increments** with endpoints between 0 and the sum of all available maxima of the normalized sets, and of width at least \(c_K gu\). Indeed a fixed T occurs a positive fraction of the time. Divide it by its gcd. Boundedly many copies represent every residue modulo the normalized maximum because the residues generate the full cyclic group. Pad with zeros and use further copies of the maximum. This gives an interval of linear width. Restore the gcd and take only the even offsets. Use zero in every other occurrence. The constants are uniform over the finite list, after increasing \(R_0(K)\). This grid is on **total** price and suffices for the evenness of the cycle. The bits of individual routes may change in an even number of places.

Take \(l\ge C_K D/R\), with \(C_K\) large enough that the width exceeds \(10D\). Add the remaining pairs of crossings at maxima on the good edges, one pair on one edge at a time. No reserved choice is changed. Each increment of the baseline has absolute value at most \(6D\), since at most two rungs and sections on the two rails change. It is even by the bits. The translated grids overlap. The union contains all even integers from some value at most
\[
                l(H+4D)+2guD
\]
to at least \(g(R-2-u)D\). The first estimate covers all gaps, the last or single rungs and both full rails even with the largest prices in the initial grid. The last uses only additional maximum crossings. For large enough R the second bound exceeds twice the first since \(l\le64g\). Thus a dyadic at least four occurs.

For each choice the physical cycle is simple. In each bin there is one gap meeting the two port regions only at the facing ends. There is no third region used in that bin. The logical cycle visits each bin once. Different bin gaps are disjoint, and all selected rungs are private off the paths. No concatenating or bookkeeping edge was counted.

Apply the ordered-turn lemma with \(K'\) the larger of 128 and \(\lceil C_K D/R\rceil\). A subgraph of minimum degree \(32K'\) would give the contradiction above. Peeling and the factor two from the parity filter prove the bound.

## Repeated pairs in an optimal packing

If the paths maximize total order among at most h disjoint paths, and the two large bins of a pair are fixed, distinct ladders on the pair must occur in **opposite orders** within those bins. Otherwise use the left-left woven passage of the earlier ladder and right-right passage of the later. Use a largest even prefix at maximum prices, not the bounded menus. Remove the two gaps from the earlier facing extreme to the later one in each bin, retaining the endpoints. Here use the *outer* extremes, so both ladder interiors are in the removed gaps or off the paths. Join the earlier ends by the first passage and the later ends by the second, reversing the retained middle of the formally concatenated list. Each passage is longer than H. The two gaps have length at most H each. Opening at used formal joins yields at most h paths and increases total order, impossible. This is an order comparison only. It does not use formal edges in a physical cycle.

Consequently every occupied pair can be treated as one longer ladder by concatenating the rank orders. The widened rails now have diameter up to H rather than D. Enlarged rails of **different** pairs need not be disjoint unless one first takes a matching of bin pairs.

For example, with \(L=\log D\), the matched small-bin ladder selection of [thin traversals](thin_traversals.md) has \(\Omega(m/L^8)\) ranks, at least \(D/L^5\) per ladder. Take \(R=\lfloor D/L^6\rfloor\) and large bins of order \(\lfloor RD/4096\rfloor\), aligned by rounding down to a multiple of the small bin width. There are \(O(m/(RD))\) bins, using the weaving bound on h in [shifted powers](shifted_spoke_windows.md). For all ladders whose two rails land in different large bins the number of occupied pairs is \(O_K(m/R^2)\). Thus at most \(O_K(m/L^{10})\) ranks there can be on pairs supporting fewer than \(R^2/L^{10}\) ranks. This conclusion needs only the bounded menu assumption on the ranks. In particular it does not require the second parity, the \(\log^{200}\) bound, or good individual folds used in earlier tests. When applying this statement, the indicated small-bin ladder selection or its physical hypotheses are still required.

A ladder whose two rails land in the **same** large bin is outside the count. So are multiplicities of rungs within a long reversed ladder. There is no conclusion yet about interior third incidences or the terminal prices of the whole graph. This is a written proof.
