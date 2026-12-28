# Cut flags on one score-maximizing rim

Use the graphs and the one rim of [score selection](score_selection.md), with \(m\to\infty\) logical rim sites, bounded logical degree \(\Delta\) and the escape conclusion of that proof. The loss set consists of the original marker ends. Equivalently one can use \(o(m)\) initial marks under the same three-neighbor, degree and comparison hypotheses. Pad to three sites.

## A finite piece on the scale m

For fixed \(\eta>0\) choose R so large that eventually at most \(\eta m\) vertex-disjoint rim ears with distinct endpoints reach logical distance R from the rim. Set A equal to its sites and B equal to the sites at distance at least R, with \(R\ge2\). By [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3), some set X of at most \(2\eta m\) sites hits every such path. These are exactly the A–B–A paths in that test, as A and B are disjoint. The graph test involves no weights.

Delete X, restoring its rim sites with just the rim edges. Mark all retained sites that lose an incidence, keeping the earlier marks. There are at most \(2(\Delta+1)\eta m+o(m)\) marks. Retain just the block containing the rim. Each branch set dropped from a site of this block contains a mark strictly away from its attachment, since otherwise it would be a nonempty undamaged set with only one exterior neighbor. Mark the attachment now. This does not increase the mark count. All claims concern logical graphs, keeping the intervals on surviving edges.

Every off-rim vertex of the kept block lies on an ear by two-connectivity. A restored rim site can be no end of such an ear, so the ear misses X and hence misses B. Thus the block has order at most \(D_R m\) for one fixed \(D_R\) by the degree bound. Any surviving unmarked set retains its original stars and therefore passes the same three-neighbor test with the original padded marks outside it.

## Return the flags to the original graph

For any \(b>0\) first choose \(\eta\) with \(2(C_\Delta+1)(\Delta+1)\eta<b/3\), where \(C_\Delta\) is the fixed coefficient in [price fragmentation](price_fragmentation.md). Choose R as above and then take \(\epsilon D_R<b/3\). Fragment the kept block by that theorem. Flag in the original graph both the sites removed in the fragmentation and **all** the final marks of the kept block. Their count is at most \(bm\) eventually. Every flag-free component meeting an unflagged rim site is a subgraph of a bounded piece. Indeed a missing incidence in the kept block would have its surviving end flagged, so no such component can extend outside the block through an omitted edge.

Perform this for countably many b decreasing to zero. Take a common subsequence converging locally at uniform rim sites with all those flags recorded, jointly with orientations and all price data. For each level the finite-component assertion at the root transfers by a local test since there is a fixed size bound at that level. It applies at every visible line site by visibility or by the bounded-degree neighborhood count. Mass transport between line sites follows by finite double counting, first on finite neighborhoods for finitely many decorations and then by the usual monotone class extension. Prices can be recorded by their membership at each finite value together with compactified endpoints and maxima. A fixed-radius ball at a uniform rim site sees a level-b flag with probability at most \(O_{\Delta,r}(b)\), by counting possible centers of a ball of radius r.

The [two-level argument](fragment_m.md#the-two-level-use-at-a-line-root) gives at most two ends almost surely. We use only its last abstract paragraph of hypotheses and proof, **not** its two-defect comparison. For later use denote all the visible lines together by \(\mathcal P\), let \(Z_b\) be the flags and \(C_b(o)\) the clear component at an unflagged root. For any two levels,
\[
   \mathbb E\left[\mathbf1_{o\notin Z_\theta}
         \frac{|C_\theta(o)\cap Z_\eta|}{|C_\theta(o)\cap\mathcal P|}\right]\le\eta .
\]
Read the term as zero at a flagged root. This is a bounded local test at fixed \(\theta\). In the finite count each \(\eta\)-flag is paid at most once, since the denominator counts all rim sites of the same component.

Finally every nonempty finite vertex set has at least three exterior neighbors almost surely in the limiting component. Any failure occurs inside some fixed ball with all stars tested. Original damage and the two ends of the opened marker are absent there with probability tending to one. The finite set leaves at least three original sites outside since the rim lengths diverge. This proves exactly the cut and visibility hypotheses needed for the passage from one finite rim to the limiting lines. Nothing in the flag construction permits traversing a deleted slot at length zero.
