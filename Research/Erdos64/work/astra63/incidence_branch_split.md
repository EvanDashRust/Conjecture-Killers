# Physical expander splitting for branching short-cycle incidence

29 December 2026 UTC. Written reduction using [the physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md) with its stated absolute tolerance for bivalent sites, and [the one-defect comparison](terminal_comparison.md#exact-reduction). The argument works on physical vertices even when the short-cycle classes in the original graph have no size bound.

## Witnesses

Fix \(L\ge4\), and call a cycle of length below L short. Two edges are together if some short cycle contains both. Use a vertex-disjoint family of either kind of witness.

* A vertex with three incident edges, no two together.
* A 2-connected subgraph B with at least three vertices, an anchor edge in B, and three extra edges incident to B at three distinct vertices and leading out of B. None of the three extra edges is together with the anchor.

Include the extra edges and their ends in the support. Also require anchors of different witnesses not to be together. These tests only forbid specified short cycles. Surviving witnesses and the tests persist under edge or vertex deletion when their indicated supports are retained.

Write b(F) for the number of vertices of F of degree below three, counting each such vertex once. Use finite simple dyadic-free graphs F of order **strictly below** the one-defect minimum N. The asymptotic application to orders at most N tending to infinity has every fixed comparison licensed. Alternatively, deleting any nonempty set from a graph of order at most N gives the strict bound directly.

### All cycles short

If every cycle of F is short then a family has size at most b(F). Use the ordinary block-cut forest with cutvertices and block nodes, including bridges as blocks. Any two edges of a 2-connected block lie on a common simple cycle, by subdividing the edges and applying two-vertex connectivity. Therefore a first-kind witness gives a cutvertex of block degree at least three, and a second-kind witness gives a block with at least three cutvertices. Two anchors cannot give the same block. The number of these branching nodes is at most the total number of leaves among nonsingleton tree components.

Every such leaf block pays a deficient site away from the joint. This is immediate for a bridge. Otherwise, if all its other vertices were full, the block by itself would already have minimum degree at least two and only its joint could be bivalent. This contradicts strict order. The charged vertices are all different. A component with a single block has no branch witness.

## A quantitative bound before a degree cut

For every \(0<a\le1\), \(\Delta\ge3\) there exists a finite \(K_0(a,\Delta)\) with the following property. Suppose F has maximum degree at most \(\Delta\), order n and **no** cycle of a length in \([L,K]\), where \(K\ge\max(L,K_0)\). Then the size m of any such witness family satisfies
\[
                           m\le C\bigl(b(F)+an\bigr),                       \tag{1}
\]
for an absolute C. The absolute constant is independent of both the degree cut and the expansion profile chosen. In particular the gap threshold \(K_0\) does not depend on L.

Starting with connected components, split on cuts with fewer than \(a s/\log_2^2(2s)\) crossing edges for smaller-side order s. Delete these edges, again taking components, and stop when every piece has the claimed lower profile. At most \(2an\) edges are deleted. Indeed charge a split equally to sites on the smaller side. Along any fixed site its successive charged side orders drop by at least a factor two. Each dyadic scale is charged at most once and the series of charges is at most \(a\sum_{j\ge1}j^{-2}\). Each deleted edge loses at most one packed witness. The total number of deficient sites in the final pieces is at most \(b(F)+4an\).

For one resulting piece W of order at most K all cycles are short. The previous count suffices. Consider a piece of order above K. Put \(B=B(a,\Delta)\) so large that
\[
                  a s/\log_2^2(2s)>\Delta\qquad (s>B).
\]
Use the incidence tree with a node at each real site and a center for each block, including bridges. Give each real node weight one and each center weight zero. Choose a weighted centroid. Each component off the centroid contains at most half the sites. A real centroid would give \(|W|\le1+\Delta B\) by the cut profile, since each component after deletion has boundary at most \(\Delta\).

Choose \(K_0\) larger than \(1+\Delta B\), so the centroid is a block J. Each component D of \(W-V(J)\) meets just one site u of J by its incident edges. The centroid condition puts \(|D|\le |W|/2\), so \(|D|\le B\). Hence
\[
                     |W|\le(1+\Delta B)|J| .
\]
Take \(K_0>(1+\Delta B)\max(3,N_0(a/4,\Delta))\) where \(N_0\) is the order threshold of the physical expander theorem. This makes J 2-connected and large enough for that theorem. It retains maximum degree at most \(\Delta\). A cut of J extends to W by assigning D to its joint's side. The crossing edges are unchanged and the smaller side can only increase. The function \(s/\log_2^2(2s)\) stays above a quarter of its value at any earlier positive integer argument, by differentiation or the dyadic bound. Thus the cut profile holds on J with constant \(a/4\).

Each D contains a site deficient in W. Otherwise keep \(W[D\cup\{u\}]\); if u has degree one, prune it. The remainder is nonempty and has at most one bivalent, contradicting strict order. Consequently
\[
                       b(J)\le b(W).
\]
Indeed any additional deficient vertex in J lost an incidence to at least one of these pendant components, and different affected vertices use different components. By the [physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md), since J is dyadic-free,
\[
                            |J|< b(W)/\varepsilon
\]
for its absolute bivalent tolerance \(\varepsilon>0\).

The number of surviving witnesses meeting J is at most \(|J|\) by disjointness. Any other witness lies inside a single D. The graph on \(D\cup\{u\}\) has order at most \(B+1\le K\) and hence only short cycles, with at most \(1+b_D\) deficient vertices where \(b_D\) counts the original deficiencies of W inside D. It contains at most \(1+b_D\le2b_D\) of the other witnesses. Summing gives at most \((2+1/\varepsilon)b(W)\) witnesses in W. Crucially we pay this much for **branch witnesses**, while the orders removed behind individual joints could depend on B. Summing over all pieces and restoring the cost of the split edges proves (1).

## No gap is needed for the branch obstruction

There is a stronger formulation. Take **any** F as above with maximum degree \(\Delta\), with no requirement on its cycle lengths other than dyadic avoidance. Use the witnesses with “together” meaning on a common cycle of length **at most \(K_0(a,\Delta)\)**. Then (1) holds unchanged. Indeed the only uses of the gap were for pieces of order at most K. All cycles there are automatically of length at most \(K_0\) when the split between small and large pieces uses \(K_0\).

Now consider a sequence \(X_i\) of dyadic-free graphs of growing order \(n_i<N\), with \(b(X_i)=o(n_i)\), degrees uniformly integrable at a uniform vertex and a locally finite rooted local limit. In applications the low-degree assertion must be proved on the **actual retained graphs**. It cannot be inferred solely by deleting a set of vanishing vertex density.

Fix \(\Delta\) and delete all vertices with degree above it. The number of lost witnesses is bounded by the number of deleted vertices. The new deficiencies cost at most the sum of their original degrees. Thus for either form of (1), if one can find \(\beta n_i\) disjoint witnesses, uniformly in the fixed together threshold in the no-gap form, first choose \(\Delta\) with degree tail much smaller than \(\beta/C\), then a much smaller than \(\beta/C\), then the finite together threshold. This is impossible.

Consequently, in the local limit almost surely

1. no vertex belongs to three or more blocks,
2. no **finite** nonbridge block has three or more distinct ports, meaning vertices incident with an edge outside it.

For the first claim choose three edges in distinct blocks at such a vertex. In the limit no pair is on any finite cycle together. At each finite threshold the restriction is local and has the same lower probability bound at the root, if this event has positive probability. For the second claim fix a bound on witness size with positive probability and let the witness contain the whole finite block and three edges to the outside. Require also that the anchor be on no cycle of length at most the threshold with **any edge outside that block**. This holds in the limit for all finite thresholds. It is a finite-radius test for each fixed threshold. It guarantees the required anchor separation between vertex-disjoint witnesses even in the approximation.

In either case the supports have a fixed bounded radius r **independent of the together threshold**. By tightness choose B such that, still with probability bounded below independently of that threshold, the ball of radius \(2r+2\) has size at most B. Transfer this positive fraction of roots and greedily select disjoint supports. Each selected support costs at most B such roots. This gives the uniform \(\beta\) above. The usual visibility argument by mass transport rules out witnesses anywhere in the rooted component. Infinite blocks need a separate argument for the second claim, since two different anchors in the same infinite block can lie on a common finite cycle.

This provides an independent replacement for the branching step of [bounded interval packing](bounded_interval_packing.md). There all limit blocks are finite. The proof uses no bound on their sizes in the limit, and invokes the physical expander theorem on **one actual block**, without needing a simultaneous multiple-passage rule at an abstract center.
