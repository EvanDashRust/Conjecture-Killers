# Persistence at inverse-logarithmic density within the prescribed return core

This strengthens [the deletion theorem](label_rims.md) to a bounded-degree hypothesis **only in the original return core**. The two changes are a charge for every excursion outside that core and a four-access test inside the large ladders. No charge is made to an assumed degree bound in an omitted branch.

Keep the setting of that theorem and \(F=L^{4096},\ L=\lceil\log_2(2M)\rceil\). In an opening G attaining the maximum circumference M choose any M-cycle C. Let H contain the missing marker ends. In \(G-H\) take \(D_0\), the induced return core on \(V(C)-H\), including those sites and all sites of simple paths between distinct such sites. Then, for fixed \(\Delta\) and all sufficiently large M,
\[
                  \Delta(D_0)\le\Delta\quad\Longrightarrow\quad
                  |H|>M/F^2.                                     \tag{1}
\]
The margin, arithmetic, structural and limiting inputs are as in the deletion theorem. The threshold is not computed.

## Optimize against the original core

Assume the contrary along a sequence and put \(h=|H|\). Use the same rim families as in [the label optimization](label_rims.md#cycles-allowed-to-share-label-sites), with these additional conventions.

* An H-free rim lies in \(D_0\). On a rim visiting H, each segment between successive H visits, including the full traversal when there is one visit, must either be a direct edge or meet \(D_0\). Rims must still be disjoint at **all** sites outside H.
* Use the same positive edge scores w. In addition to the charge F per H visit, charge L for each edge occurrence outside the edge set of \(D_0\), even a direct edge joining labels.

Every component off \(D_0\) in \(G-H\) attaches at at most one site of \(D_0\) by the return-core property. Thus any allowed H-to-H traversal through \(D_0\) has a contiguous portion there, possibly a single vertex, and external edges only at its two ends. The total number of external **runs** is \(O(v)\) for v label visits. Every occupied off-core vertex in \(G-H\) belongs to a component which touches a packed \(D_0\) site. Prohibiting H-to-H traversals wholly in an external component ensures this last assertion.

The original C is available at value at least \(M-(F+2L)h\). Use S for the raw score, m for the number of vertex occurrences, q for the number of rims and e for the number of external edge occurrences. Removing one rim is always legal, so \(Fv+Le\le S,\ Fq\le S\). As in the deletion theorem, the per-rim estimate \(S=O(m)\) follows by [price trimming](route_trim.md) on each **full** simple circuit, including its external edges. Hence \(e=O(m/L)=o(m)\) and \(v+q=O(m/F)\). Now take A to be just the packed sites in \(D_0\). Then \(|A|=m-o(m)=\Omega(M)\). Cutting at external runs, label visits, one opening per rim and price exceptions requires \(O(B)\) breaks for \(B=1+mL^2/F\). The interior sites of the external runs are omitted outright. The retained stretches lie wholly in \(D_0\) and have total true price \(O(m)\).

Use \(R\), the return core on A in \(D_0\). It is also the return core on A in \(G-H\), by the one-joint property just used. All degrees in R are bounded. All unused arms at bases in \(R-A\) are disjoint from the packing off H. Indeed any occupied part of a component hanging from R must touch A because each allowed H-to-H traversal reaches a packed site of \(D_0\), and that site belongs to A. Its one joint in R would then lie in A. For a direct H contact the conclusion is immediate.

The [folding and flagging tests](label_rims.md#escape-and-price-transfer) therefore work on R exactly as before. For the pure arithmetic tests, arms at bases in A may use old external runs, but they always miss the rest of R and the groups of other bases. For a packing exchange we use only arms at bases in \(R-A\) and accesses otherwise missing the packing. The simultaneous two-contact construction uses terminals strictly inside its selected open pieces, giving precisely this condition. Each such access leaves \(D_0\) only in a final portion leading to its one H label.

## Why ordinary improvements persist

Apply all old single-ear, multi-ear and tripod improvements solely to ears lying in R, with open interiors off A. They introduce no new external edges or H visits. For the forest test and the inter-rim projections, use the label-free, external-run-free stretches, now without the price cuts when only score is tested. Their break count is \(O(q+v)\). Thus the number of bins at scales \(D\le F\) remains \(O(m/D)\). Single-rim comparisons can keep full unaffected arcs of any original rim. Splitting at repeated labels preserves all charges, and every newly spliced H-to-H segment which is not an old segment contains a site of \(D_0\). Every changed H-free cycle is in \(D_0\). A duplicate direct H edge forming a digon can still be dropped. These observations verify the restrictions for the forest test, the two order comparisons, the inter-rim merger, the tripod count and the final bounded-score improvements.

## A short actual access in each large ladder

Continue the two-tip proof with supports as in that proof, with their long and adjusting ears in R. The access alternatives, which come from the two-contact construction, satisfy the preceding privacy requirement and the stated signed-cost bound. Scales \(D\ge F\) cost \(O(m/F)\) supports in total by the forest test. The smaller-scale argument for \(D<\sqrt F(\log_2 F)^4\) still uses only \(O(B)\) breaks, the same labels and the original mixed-price tests, so is unchanged. We need to replace [the large-ladder exchange](label_rims.md#the-large-scale-exchange) on
\[
                     \sqrt F(\log_2 F)^4\le D<F,\qquad
                     d=\log_2 D,\qquad W=1+DL^2/F.               \tag{2}
\]
External-edge charges make a purely logical route of unknown cost insufficient here.

Suppose more than \(m/d^2\) supports occur. Use bins of diameter at most \(D/128\) in both score and chosen lower price, cut at all breaks. There are \(O(mW/D)\) bins, even at \(D\) near F. Different-rim ears were already controlled with score bins. The light pairs in the new bins cost
\[
             O(m W D^{-2/9}\log^{14/3}(2D))=o(m/d^2),
\]
using \(W\le1+L^2\) and (2). The heavy pairs are noncrossing on each opened rim, numbering \(O(mW/D)\). Dropping pairs with fewer than \(D/(Wd^3)\) rungs costs \(O(m/d^3)\). By the distinct-tip greedy matching on bins there are at least \(m/(Dd^6)\) matched ladders with
\[
                  k\ge D/(Wd^3),\qquad k/L\longrightarrow\infty,
                       \qquad kD/F\longrightarrow\infty.        \tag{3}
\]
For the last bound use \(D^2/(F W)\ge\frac12\min(D^2/F,D/L^2)\) and (2). All matching and nesting assertions are on real disjoint bins.

Record a lower interval price \(a_i\) of each access and the indicated lower long price \(b_i'\ge D\) from the score convention. For the latter the signed cost is at most \(2D\), even when high prices are used as singletons on the edges scored at their true maximum. The [six-rung test](gap_free_ladders.md#six-very-costly-rungs) using the first and last access of a ladder does **not** require any bound on those two access prices. Thus all but \(O(Z)\) ladders, \(Z=1+hL\), have at most five internal long prices above \(200D\). The power-opening payments use actual label realizations, private off H across the matching.

Here is a further test on one remaining ladder. Call an access costly if \(a_i>10^6 D\). If at least 80 such rungs occur, use the first two and the last two costly **positions** in the x order. There are at least 76 middle rungs, so choose 64 of them with \(D\le b_i'\le200D\). Write a and b for the fixed lower-price x lengths from position 1 to 2 and from 3 to 4. Connect positions 2 to 3 by the usual weave of the 64 middle rungs, using their fixed long prices. Its actual length g satisfies
\[
           a,b\le D/128,\qquad 64D\le g\le 13000D.
\]
The turns together cost at most the two bin lengths, as the passages have disjoint supports. The path on these four positions uses actual disjoint rail segments and misses all four chosen accesses except at their bases.

Test the pairs \(12,34,13,24\) by the path portions and the two endpoint access intervals separately. For a pair with path length y the resulting interval has signed cost at most \(2t+y\), \(t=2D+1\). If none contains a dyadic then its lower endpoint exceeds the preceding power P by an integer error r satisfying
\[
                        1\le r<t+y/2 .
\]
Each preceding power exceeds \(10^6D\) since the lower endpoint exceeds \(2\cdot10^6D\). But
\[
          P_{13}+P_{24}-P_{12}-P_{34}
                     =2g-r_{13}-r_{24}+r_{12}+r_{34}
\]
is positive since \(r_{13}+r_{24}<2t+g+(a+b)/2<2g\), and it is at most \(2g+2t+(a+b)/2<30000D\). This contradicts divisibility by the smallest power. The test uses one fixed middle weave, with no requirement that endpoints at different prices use the same H label. It produces a forbidden dyadic or one private power opening. Discard \(O(Z)\) such ladders. The total discarded is negligible since \(ZDd^6=o(m)\) throughout (2).

In each surviving ladder reserve the outermost and innermost rungs as before. Among the other rungs there are at most 79 costly accesses. Use the first and last remaining cheap ones at their indicated prices. Each actual route to H has **logical** length at most \(10^6D\) since every logical step has positive physical price. In between, weave at least \(k-84\) long rungs, losing at most one to parity. This is valid even if some middle access is costly, since none of those accesses is used.

There are more matched routes than H labels. Choose a multigraph circuit on H and perform the simultaneous repair with the reserved rungs as in the original exchange. The new H-to-H segments contain sites of \(D_0\) and the new off-core portions are disjoint from the old packing and from one another outside H. Per selected ladder the additional external charge is at most \(2\cdot10^6 LD\). The new comparison is
\[
               (k-84)D>3F+2D/128+2\cdot10^6 LD,
\]
by (3). Thus the large scales are impossible too. This is the required two-tip result in R.

## Closing at the same reference

Run [escape, price transfer and the final line proof](label_rims.md#escape-and-price-transfer) on R. Its two cuts need no degree bounds outside R. In particular all visible ear-price tests take place on the internal stretches. The simultaneous price-insertion argument keeps all other original arcs, including external portions, and still uses at most q full circuits of total logical length \(O(m)\) after inserting any bounded-size family per site. No score optimization is used for that price test. The bounded local optimum on the unique visible line follows from the ordinary improvements above.

In the final tiling count, mark starts outside \(D_0\), or close to an excursion, as failed tests. The fraction lost tends to zero even when the individual external runs are long because their total edge count is \(o(m)\). The physical fallback on those arcs is the original weak interval or bare cost per slot of G. Use the unchanged actual simple rim to complete the tiling, never an artificial path replacing an excursion. This proves (1).

## Distinct high targets after a cut

For example put \(r=\lfloor M/(4F^2)\rfloor\). For any S of size at most r, in the return core on \(V(C)-S\) of \(G-S\), more than r vertex-disjoint paths link those starting sites to distinct sites of degree above \(\Delta\) **inside that core**, allowing trivial paths. Otherwise take a separator Y of size at most r by vertex Menger, allowing either kind of endpoint, and set H to be S, Y and the two marker ends. Its size is at most \(2r+2\le M/F^2\) eventually. The new core is contained in the preceding core minus Y, and each of its vertices reaches a surviving start there. This is the [return-core transfer](persistent_linkage.md#no-relative-gap-bound). Hence its maximum degree is at most \(\Delta\), contrary to (1).

This raises the persistence budget to M divided by a fixed power of its logarithm. Applying [the marked-ear construction](marker_free_centers.md) still loses a square root. A linear packing of high targets need not place them all on a single simple cycle by that argument. The thresholds here remain asymptotic.

## Checks

See [the companion control](check_core_rims.py) and [receipt](check_core_rims.txt). It exhausts a reduced four-access arithmetic range, checks the large-scale slack and tests actual allowed visits in a finite family with long private excursions. No claim of formal verification or unrestricted resolution follows.
