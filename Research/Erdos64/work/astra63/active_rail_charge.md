# Charging all adjustable rail pairs on a path at once

This is a simultaneous physical consequence of the [signed path cover](signed_path_cover.md). It permits different scales in the same charge. It does not require an optimal path or a common parity for the chords.

Take one actual simple path P of length m. On it mark pairs of disjoint closed subpaths \(X_i,Y_i\) with \(X_i\) first. All the subpaths across all pairs are vertex-disjoint and each has positive length. Allow extra paths joining P sites, with interiors off P and pairwise disjoint. No extra path ends strictly inside any marked subpath. Their endpoints may coincide. Use a simple path-plus-chords graph G on the P sites, retaining just one extra path per chord and using no chord duplicating a P edge. Give every edge its true length, in particular one on P, and take the bits to be their parities. Write T for the sum of the chord lengths.

For i put \(f_i\) equal to the xor of use of one fixed edge in X and one in Y. On a simple cycle this tests whether **exactly one** of these entire subpaths is used. Say i is active if this holds on some balanced simple cycle of G. Different tests may have different witnesses.

Suppose when one of \(X_i,Y_i\) is traversed and the other unused, one may replace it between its own ends at **all even gains** from an even \(u_i\) to an even \(v_i\) with
\[
                        0\le u_i\le v_i/8,\qquad v_i>0 .
\]
Replacement paths are simple and may use the interior of the other rail but not its endpoints. They use no P site outside these two rails. Require their off-path sites private across i and disjoint from the interior of every extra path. Only one path per pair is used in a replacement.

**Conclusion.** In a dyadic-free graph
\[
                    \sum_{i\ {\rm active}} v_i\le64(m+T).          \tag{1}
\]

On a balanced cycle of length L in actual edges, perform all its indicated replacements. A simple physical cycle stays simple since no unused rail interior occurs elsewhere on that cycle. All even lengths from \(L+\sum u_i\) to \(L+\sum v_i\) occur independently. If the latter gain sum is at least \(2L\), the interval extends to at least twice its start and hits a dyadic. The original cycle is physical and simple, so even L is at least four. Thus \(\sum v_i<2L\) on each balanced cycle. The weights of the signed path theorem give (1) by summing. The budget \(m+T\) is paid just once up to an absolute factor, regardless of the number of witnesses or projected prices.

## What survives the charge

Include the chord between the **outer** ends of each rail pair in G when available. Call it the outer rung. Its interval on P contains both rails. At an inactive pair i every chord covering exactly one rail has to be odd, meaning that its fundamental cycle has odd length. Moreover, if there is such a chord then the outer rung of i must be even. Indeed that chord interval intersects the interval of the outer rung in an edge, and the two fundamental cycles test differently. If both were odd, their symmetric difference would be a simple balanced cycle testing one.

In particular **among pairs with their outer rungs retained, all inactive pairs are noninterlacing**. For interlacing pairs the outer rung of each covers exactly one rail of the other. If both pairs were inactive both outer rungs would have to be odd and even. More generally, within the edge-overlap component of a retained outer rung an inactive test has either no singly covering chords, or its singly covering chords are exactly the odd ones. For necessity use the successive-interval argument of the signed path proof. Overlapping odd intervals give a balanced symmetric difference, and a shortest chain between two odd intervals with only even intervals internal gives the same test. Hence if a singly covering chord exists at an inactive pair, even a single fundamental odd cycle lying entirely in its middle gap is impossible.

## Realization at different rung scales

Use disjoint matched ladders as in [pooled ladders](pooled_ladders.md), allowing different D and number of ranks at each i. All maximum rung prices lie in \([D,2D]\), with the bounded menus of width K there. Keep outer and inner extremal rungs separate from the r interior ones. Trim the rails to the extreme tips. Those extremal chords are permitted in G when they do not duplicate path edges, as are any further paths satisfying the stated privacy and endpoint requirements.

Suppose first \(r\ge C_K D\), and allow rail diameter up to \(rD/10^4\). Thin by the two bits, keeping at least \(r/4\) interior ranks. Take consecutive pairs in this list. Discard pairs with either within-rail gap exceeding D, losing at most \(2r/10^4\) pairs. They give detours from X to X or Y to Y by the opposite interior gaps, missing the other rail's extreme endpoints. Reserve an even number of ranks rounding \(r/100\) down to even, crossing all their pairs at the bounded menus. The baseline has even gain and the even grid of sums above it has width \(>10D\) for sufficiently large \(C_K\). The first available even gain is at most \(2(r/100)D+rD/10^4\), by the opposite rail bound. Add the other pairs at maximum. Their gains are even, at most \(5D\) each, and they use at least \(r/4-r/100-4r/10^4-2\) long rungs altogether, losing at most \(rD/10^4\) in omitted same-rail gaps. The translated grids overlap. Thus one may take the same even range on either rail, for example from \(.024rD\) rounded up to even through \(.21rD\) rounded down to even, increasing constants if necessary. The ratio test holds. A negative initial gain does not matter.

For shorter ladders one may assume the rich prices of [thin traversals](thin_traversals.md) but allow one parity. For fixed K, \(D\to\infty\), \(r\ge D/\log^5D\), rails of diameter at most D, and at least \(\log^{200}D\) bare prices in each rung, use the two small banks of [shifted powers](shifted_spoke_windows.md) on either rail. Thin by the three bits there. On the first u retained ranks use bounded menus and on the next u the moderate even pairs, with u the even rounding down of \(D/\log^{33}D\). The even grid width first reaches \(\Omega_K(u)\), then \(\gg D\), at total cost \(O(uD+D)=o(rD)\). Add remaining pairs of maxima up to at least \(r/8-2u-2\) additional long rungs with jumps at most \(5D\). This gives all even gains between \(.005rD\) and \(.09rD\).

Thus the active ranks in either application have **total weighted count** \(\sum r_iD_i=O_K(m+T)\). At uniform large D with just the reserved outer rungs one has \(T=O(D\cdot\#\text{ladders})\). A small-fraction conclusion follows if the minimum r tends to infinity and \(m/D=o(\sum r_i)\). Additional triggers can be included within budget. A path with only one reversed ladder may have no cycle traversing just one whole rail. No conclusion that all remaining nested pairs are active is justified. A list containing formal concatenation edges does not meet the path hypothesis.


The outer-rung condition cannot simply be omitted. On the path 0 through 11 use \([0,2],[3,5],[6,8],[9,11]\) in the order \(X_1,X_2,Y_1,Y_2\). Add a private four-edge bypass of each rail, used only for the gain options 0 and 2. This cactus has only six-cycles. Taking the base G to be the path alone, both pairs are inactive and they interlace.
