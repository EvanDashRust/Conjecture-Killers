# Full cubic regions at an arbitrary prescribed scale

This applies the [boundary certificate](boundary_certificate.md) to the [bounded cubic pocket theorem](cubic_pockets.md). It gives a second choice of what must be packed at a finite minimum. The alternative counts the **number of high vertices**, even if their incidence count is much larger. Both the new effective assertions and the earlier inputs are written proofs. No terminal-order certificate has been evaluated.

Fix any integer \(b\ge4\). There are computable \(C_b,D_b\) such that at an actual one-defect minimum of order N, or unrestricted minimum of order m, writing n for the applicable order, one has
\[
                       n\le C_b(1+k+t_b).                          \tag{1}
\]
Here k counts vertices of ambient degree above three. The number \(t_b\) is the size of a largest vertex-disjoint family of connected **induced** sets W such that

* \(b<|W|\le D_b\),
* every site in W has degree three in the original graph,
* exactly two edges leave W, with distinct ends inside W.

In particular every W has two bivalent ports internally and all other internal degrees exactly three. The conclusion concerns true edge cuts. The two ordinary neighbors outside W are not claimed to have ambient degree three. One can use a maximal family, or forbid an additional set of sites by adding its size to the right side inside the parentheses. No independence of the two-defect and one-defect orders is assumed.

The alternative with a prescribed b is different from the [matching of two-contact regions](fixed_comparison_matching.md). The latter makes no upper degree assumption on the interiors and charges no k. Here a caller can make the minimum size as large as needed before computing the constants. One cannot pass to an arbitrary growing b inside (1).

## A bounded search for the needed subcubic coefficient

Call \((J,B)\) admissible if J is simple, subcubic and dyadic-free, all sites off B have degree three, and every nonempty connected V off B has at least two distinct outside neighbors, with \(|V|\le b\) when it has just two. For sufficiently large N in terms of b and the finite program below, every admissible pair satisfies
\[
                          |J|\le L(1+|B|).                         \tag{2}
\]
To compute L, loop through \(s=128,129,\ldots\). Put \(K_s=2^{\max(2^{70},s^4,3)}\). Look among admissible pairs of order \(p\le K_s\) for any with \(1\le |B|\le 2p/s\) and the two bounded local tests of [cubic pockets](cubic_pockets.md#two-local-conditions). Require the original detour test through \(3b+2\) and the single-power opening test on the indicated pockets through b. This is a finite test. Stop at the first empty round. Indeed by the written pocket theorem with its unknown constant C every candidate must satisfy \(p\le C(1+|B|)\le4Cp/s\). The loop terminates.

Set \(L=s^3\), and require \(N>\max(s^2+1,3b+2)\). Then the two local tests follow by the [detour theorem](detour_margin.md) and the fresh bivalent comparison. In the latter, if the two inward tips agree, omitting that one site leaves at most one further bivalent, impossible by the same small comparison. Otherwise join the two inward tips by a two-edge path and open the forced dyadic. Now if (2) fails, mark an additional vertex if needed and apply [bounded-degree extraction](closed_region_cutoff.md#finite-lemma) using the small-comparison hypothesis, with \(\Delta=3\). Every nonempty component of J meets B, since an unmarked whole component would have no outside neighbor. Thus the induced set extracted has nonempty damage and obeys the other conditions of the finite predicate. The outside-neighbor assertion for tests avoiding its damage follows because all tested stars are unchanged. This contradicts the empty round, proving (2).

## From two outside vertices to two physical edges

First take a 2-connected actual minimum H with the comparisons above licensed. Take S containing all high sites, the possible bivalent, and any further sites to be avoided. Pad to at least three sites. Let \(\varnothing\ne U\subseteq V(H)\) have \(U\cup\partial_H U\) missing S. Write \(J=H[U\cup\partial_H U]\) and \(B=\partial_H U\). The graph J is subcubic, and every U site has its entire cubic star. Each connected nonempty subset of U has at least two distinct exterior neighbors even if the rest of U is disconnected. This uses 2-connectivity of H and the padding.

If there is a connected set \(V\subseteq U\) of more than b vertices behind just x,y, they are both cubic in H. Each sees V once or twice. Three contacts at x would put \(V\cup\{x\}\) behind y with another exterior vertex still present. Add to V exactly the labels seeing V twice. Crossing edges of this enlarged set number at most two, as each label now costs at most one. The enlarged set avoids S and is proper, so bridgelessness gives exactly two edges. The inside ends are distinct by 2-connectivity. Hence this is a physical region of the desired kind except possibly the upper bound on size.

Take a smallest such region W inside it. We claim \(|W|\le D_b:=4L\). Otherwise inside \(H[W]\) mark the two edge-cut ends and a third site. If a connected set off these three sites of order greater than b lies behind two neighbors, the same enlargement gives a region strictly smaller than W, since one of the three marked sites must be omitted. All the stars of this new test set are true W and H stars, and all its neighbors are in W. One or zero exterior neighbors are impossible. Thus the marked W satisfies the conditions of (2), proving the claim.

## Hitting and the order comparisons

Enlarge S by the union of any maximal packing of the desired bounded regions avoiding the original S. Equivalently start with a prescribed global maximal family, include its union in S and then pad. In either case there is no further such region missing S. Every J above is now admissible. Hence
\[
               |U|\le L(1+|B|)\le 2L|B|.
\]
Use the [boundary certificate](boundary_certificate.md) at \(\rho=1/(3L)\) with sparsity parameter two, giving C and test order h. Sparsity follows at either minimum by the vertex deletion and equal-power projection arguments in [the effective proof](effective_embedded_loss.md#verification-of-the-returned-bound). Thus whenever \(N>\max(h,s^2+1,3b+2)\) this gives
\[
                      n\le C(k+4+D_b t_b).
\]
For the unrestricted class, \(m>2\max(h,s^2+1,3b+2)-1\) suffices by the wedge comparison. Absorb the smaller ranges directly in \(C_b\).

The one-defect minimum is 2-connected. If an unrestricted minimum has a cutvertex x, each component with x retained if it has at least two incidences there, or omitted otherwise, gives a one-defect graph. Its order is at least N. Since \(m\le2N-1\), there are exactly two components, x must be retained on both sides, and each side has order N. Each side has x as its sole bivalent by strict unrestricted order minimality. Apply the 2-connected result to the sides, charging x on each side when passing the original packing or an additional forbidden set into the comparison. Any eligible W in a side missing x is also eligible in H, so including the original packing vertices in the boundary suffices. Summing the two bounds and increasing \(C_b\) by a fixed factor gives (1) in this case as well.

## Making the remaining alternatives testable

Taking \(b\ge2451\) gives true ordinary qualifying shores, with two deficits, independent of any smaller minimum core. For any fixed larger b, (1) forces a positive density of distinct high sites or linearly many true two-edge regions of that scale above a computable threshold. In the one-defect minimum the latter regions have the exact aperture constraints of [the rigid decomposition](rigid_connector_budget.md) when treated as links, and long strings in them face [the simultaneous order and price test](string_trade.md). If the two outgoing edges share their outside end, 2-connectivity implies that end is the entire complement. The displayed lower bound is therefore useful with different outside ends once \(n>D_b+1\).

An arbitrarily long **series** of small bounded regions can produce large two-edge shores without large 2-connected blocks. The distinction matters when using a branching rank. This proof does not show that repeated pieces must have the right total price on any one cycle, or that the high-site alternative cannot occur.
