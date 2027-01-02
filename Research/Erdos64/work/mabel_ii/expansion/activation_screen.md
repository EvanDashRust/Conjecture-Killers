# Selecting one subpath with repeated exits in every long ordered list

2 January 2027 UTC. This is the first step of [activation at a prescribed physical scale](activation_band.md). We only need the ambient distance estimate before choosing the new interval. All paths and substitutions will still be made in the original test. In particular the two new endpoints are not given a new minimality assumption.

## 1. Hypotheses throughout the argument

Use the [physical setup and private input](shared_anchor_local.md#1-path-and-price-data), with a genuine m-edge path P in X. The three test conventions are ordinary terminal paths, paths avoiding their specified closing edge, and proper passages in a full two-contact region. The working edges for off-P connections are exactly those allowed there. Use
\[
             0<\eta<1/4,\qquad k\ge1
\]
fixed. Suppose toward contradiction there is no permitted simple path carrying a bounded private network with its k independent unit changes simultaneously priced within
\[
                              [m-\eta m,m+\eta m].
\]
The order bound on this network is the constant of [the private lemma](finite_private.md#1-local-lemma). In particular P has no immediate adjustment of that kind for large m.

We make the following scale assumptions along a sequence, all with respect to m.
* \(m\to\infty,\ 1+z+\tau_s=o(m)\). Here z counts actual X sites below degree three and \(\tau_s\) is the missing binary cycle rank through s.
* \(R=\lceil C_k s\ln(2n)\rceil=m^{o(1)}\) with n the host order and the multiplier large enough for the [localized wave](shared_anchor_local.md#2-the-localized-wave), including the full support sizes.
* A site of any geodesic in **X** is within X-distance \(T=m^{o(1)}\) of any other simple path with the same ends. Use \(T\ge1\).

Write
\[
                 d=\eta m/100,\qquad
             D=\lceil1000(T+R+1)\rceil,\qquad L=100D.
\]
In particular \(D=o(d)\). An ordinary link is a simple P ear in the working graph, including single chords, with its interior off the entire P. Include consecutive P steps separately when studying access. An active ear through R is an ordinary link with the private options above, maximum cost and whole off-P support size at most R. Include the entire adjustable part in its support, which is off P except for the actual tips. All proper passages at a two-contact region use the original open set and avoid direct label-to-label shortcuts.

## 2. Keep the original matchings

Divide P into disjoint consecutive bins of coordinate diameter at most d, in number \(O_\eta(1)\). Use this same partition in every later choice. For each bin pair A,B in P order take an inclusion-maximal family of active ears through R with pairwise disjoint **closed** supports, including their actual tips. These choices are independent between different pairs. Active spans exceed \(\eta m\), so pairs carrying such a family have a middle gap.

For a nonempty family of size l, read A forward and B backward and write \(a_i,b_i\) for the tips of its ith ear. Both lists are strictly increasing in these orders by [the reversal test](shared_anchor_matching.md#1-finite-data). On either rail let the rank of a position count the matched tips strictly preceding it in that rail's order. The tips of ear i have rank \(i-1\). A rank class is consecutive on each rail. In the absence of activation the following facts hold.

1. An ordinary link through \(2d\) touching only the two rails at its ends changes rank by at most three, by [the physical rank test](shared_anchor_rank.md#2-every-short-ordinary-link-pays-rank-displacement). A P step inside a rail costs at most one rank. In particular, if an active ear from A to B meets a matched ear on its open support, its starting rank is within three of that matched rank. Indeed one can connect the same-rail tips through the meeting, simplifying a walk of cost at most \(2R\) in the two supports. Here and below the support-order convention can increase R by a fixed factor. Equality of tips needs no walk.
2. A short exit is a link through D from either rail to a P position **outside A and B**. Considering only ranks in \([6,l-6]\), for each other bin C either all origins of exits to C lie within seven consecutive ranks, or every such exit has the same actual destination h in C. This is [the two-rail exit test](shared_anchor_return.md#1-one-alternative-per-outside-bin). Record every such repeated h. There are \(O_\eta(1)\) recorded positions over all these lists. These positions need not have bounded degree.
3. For an integer r with \([r-L,r+L]\subset[6,l-6]\), write W for the two closed portions of the rails at these ranks. Removing W leaves a middle P interval V between them and two outer flanks. **If there is no short exit at any rank of W, then no ordinary link through D joins V to either flank.** See [the projection test](expander_rank_exits.md). A direct check follows in §3. Thus ordinary access from V at cost through D in one step can reach only V and W. This is an assertion about links and P steps, without a bound on arbitrary longer paths.

## 3. Project onto two physical paths

For clarity here is a proof of fact 3 using only the stated bisection estimate. Suppose E is a contrary link. On A take matched sites x,y of ranks \(r-40D,r+40D\) respectively. There is an x-to-y walk using just P sites of rail ranks outside the **open** interval \((r-40D,r+40D)\), exterior P sites, the two matched ears at x,y and E. Indeed the outer rung gives access from x to both outer flanks, the inner rung and middle give access from y to all of V. Erase loops. The resulting simple path J has no other sites than those listed. None of its possible off-P parts has to be disjoint from another for this metric argument.

Let Q be an X geodesic between x and y. Project every vertex of Q within T to the actual A interval \([x,y]\), choosing x,y themselves for the ends. Consecutive projections have X-distance at most \(2T+1\). A path in X through D beginning at an A or B site with rank within \(50D\) of r cannot enter P outside the rails. In fact split it at successive P visits. Until first exit it stays within \(3D\) further ranks by fact 1. Entry to the exterior by a P step is impossible at those ranks, and a first exterior link would contradict the assumed absence on W. The forbidden edge or any step out of a two-contact test would first require reaching a P endpoint, also impossible in that range. Thus the projections move at most \(3(2T+1)\) ranks per step. One projection has rank within \(3(2T+1)\) of r.

The same Q vertex is also within T of J, so that central projection is within \(2T+D/2\le D\) of a P site in the list defining J. For an off-P point continue on its original rung or E to the nearer end, allowing even a portion removed during loop erasure. The resulting P site is outside the rails or differs by more than \(3D\) ranks. Both are impossible. This proves fact 3, including an E at the full cost D.

## 4. The shortest interval with small end portions

Fix an exponent \(0<\beta\le1/20\), chosen before taking m large. For every bin pair and allowed r in §2 for which W has no short exit, consider the interval from the first to the last site of W, **including both portions of W**, only if
\[
                              |W|\le m^{1-\beta/4}.
\]
Take a shortest such interval I. If none is available use all of P with just the two endpoints as W. Write V for its open middle after dropping W. In this convention W always consists of the two closed end portions. We have
\[
       |I|\ge\eta m,\qquad |W|=o(m),\qquad
      \text{every P step or link through D from V ends in I}.       \tag{1}
\]
Indeed a matched active ear has its two tips in W in the nontrivial selection. The endpoints used in the default selection are the true P endpoints. The meaning of \(|I|\) is number of sites. **All ranks still refer to the original matchings**, with no truncation at W.

For any original bin pair, take a consecutive list of \(\lceil m^{\beta/2}\rceil\) matched indices all of whose tips are in V. There is a short exit from a rank strictly between the extreme ranks of this list, with both its rail position in V and its destination in I. To prove this, choose disjoint rank windows \([r-L,r+L]\) strictly inside the list and away from the six extreme ranks of the original matching. At least \(m^{\beta/2-o(1)}\) windows are available since \(L=m^{o(1)}\). Both rail portions of each lie strictly between the corresponding extreme tips. At most \(O(m^{\beta/4})\) windows have more than \(m^{1-\beta/4}\) sites in total by disjointness. If the assertion failed any remaining window would yield an eligible interval strictly inside I, contrary to selection. The destination lies in I by (1).

This proof pays for the end portions only once. It permits arbitrarily many actual incidences at a single site of W. In particular a repeated destination there will be an allowed arrival in the final path. No claim about the expansion of the subgraph on I has been made.
