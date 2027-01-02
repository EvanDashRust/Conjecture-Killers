# Long geodesics after deleting just one high vertex at a time

2 January 2027 UTC. We combine [the two-ended long-step test](shared_metric_hubs.md) with [the count of interrupted steps](expander_channel_forest.md). Two cost bounds are used for different purposes. Coverage and the number of ranks needed in a projection depend on the bisection cost. The exclusion at an actual station can be required over a much longer range. This gives many **single-vertex** angular geodesics, as distinct from [the common deletion](shared_metric_screens.md).

## 1. Price consequence

Take a path P of price m in any of the [three metric tests](metric_price_power.md#1-statement). Assume bisection at \(T=m^{o(1)}\) and that no permitted shortening drops fewer than g old edges. For the ordinary pair also assume \(m-s\ge g\), where s is its distance. In particular these conditions apply at **every** realization of an upper price m in a consecutive-price gap g. In a physical host use the [damage inputs](metric_damage.md#4-application-to-damage) to obtain this T at polynomial m and subpower original low count, including the separate short return where required.

Suppose
\[
                          g\ge m^\theta,\qquad 3/5<\theta\le 2/3 .
\]
There are two consequences.

* For any fixed \(0<\sigma<2\theta-1\), P contains at least \(g m^{-\sigma-o(1)}\) distinct sites of working degree at least \(\lceil m^\sigma\rceil\), each supplied by short links from as many different donors. The stars have [the simultaneous privacy](shared_metric_hubs.md#1-finite-statement), with separation as in §2 below.
* For every fixed \(0<\gamma<(5\theta-3)/2\), put \(d=\lceil m^\gamma\rceil\). There are at least \(g m^{-\gamma-o(1)}\) pairwise vertex-disjoint paths of length \(\Theta(d)\). Each is a shortest path in \(X-h\) between two neighbors of an actual P site h of degree at least \(d\,m^{-o(1)}\). There are at least \(g m^{-2\gamma-o(1)}\) **different** such h. Many paths may use the same deleted h.

The angular paths need not be on one cycle. Each one separately closes to a simple cycle with its two stated incidences. The unrestricted metric exponent is [two thirds up to logarithms](expander_metric_optimal.md). A [dyadic-free example with many low sites](expander_ladder_obstruction.md) attains that power, so a further improvement for the minimum requires more than the metric assumptions.

## 2. Two prices in the covering argument

Use the following integer parameters with D positive and r variable:
\[
 \begin{split}
   a&=\lceil100(T+1)\rceil,\qquad r\ge a,\qquad
   b_0=10^4 r,\qquad R=10^9r,\qquad q=10^5 a,\quad Q=q+10,\\
   k&=1+\lceil m/g\rceil,\qquad H=\lceil10^5\log_2(2m)\rceil,\quad
   J=(kH)^{3/2+\delta},\\
   G&=10^8 D r R,\qquad W=QG,\qquad
                         rJ+kH^2 W=o(g).                       \tag{1}
 \end{split}
\]
Here \(0<\delta\le1/2\) is fixed. In particular \(g\gg rH\) with diverging ratio and \(mT/g=o(g)\). A short link is a permitted P ear of cost at most a cheaper than its P span. The second list uses the price bound \(2r\). All such spans are at least g.

Select the [initial interval I and inner span](metric_price_power.md#2-the-initial-domain) using the **second list**, hence clearance \(20r\) for a robust crossing and enlargements \(40r\) at the ends of the selected span when needed. Every second-list link with both tips strictly in the inner span has a robust crossing through \(2r\). A second-list link starting more than \(40r\) inside the span ends in I. Existence in the ordinary case follows even at the short bound a by the ordinary projection proof. Write b for the number of bins of I of diameter at most \(g/(100H)\), with \(b=O(kH)\), using an equal grid and a final remainder.

We need coverage by the **short** price a outside \(O(b)\) extra center neighborhoods of radius \(1000r\). Here are the details.

When I is the full path closed by the prescribed return in the robust case, use its original coverage proof at a. Otherwise cover the inner span by the second-list link whose span defined it, or, for a whole component of the union of link spans, take an inclusion-minimal subcover by such intervals. This has depth at most two. Indeed of three intervals sharing a point one would be covered by the other two, after excluding containments. Each interval has length at least g and the bins are shorter, so the sum over the bins of the numbers of intervals meeting them is \(O(b)\). Include the endpoints of all these intervals among the initial centers.

Fix a covering span and a bin. Consider its positions more than \(50r\) inside the span without a short link start within a, with both tips required in I. They have P diameter at most \(2r+4T\). To see this, the window of \(2\lceil T\rceil\) steps either way from such a position is an X geodesic. A shorter connection would give a first cheaper P leg of cost through a near the position by splitting at P visits. Before that first saving, a pole cannot be reached, and any such link stays in I by the domain clearance. Return by the P flanks to the ends of the covering span and its actual link E. By bisection the position must be within T of this return. A hit on either old flank, including either tip of E, would again require such a short link. Hence it reaches an open E site through T. On the approach, P visits stay within T of the position.

For two tested positions join their approaches between their last P visits via the intervening part of E, simplifying. If the tested positions differed by more than \(2r+4T\), these last visits would be separated by more than \(2r+2T\) and less than g. The joining ear costs at most \(2r+2T\), impossible. This proves the diameter bound. Add one of the positions as a center for each nonempty list. The total number of initial centers used for this coverage, including the ends of I, bins and inner span, is \(O(b)\).

## 3. How many pairs can be cut?

Use [the thick and thin pairs](expander_channel_forest.md#1-hypotheses-and-the-two-lists) of the second list inside I with threshold r there. A thick pair has five mutually private links with all tips at mutual P distance greater than \(20r\). There are \(O(b)\) thick pairs, by noncrossing. On thin pairs take the inclusion-maximal separated family of that proof. It has \(O_\delta(J)\) members by dividing it into four lists with distinct bin pairs and using [the ordered count](metric_channel_count.md) at \(2r\). Its tips are the additional centers. From outside their \(1000r\)-neighborhoods any second-list contact of a thin pair gives a passage through \(4r\) to such a neighborhood.

We use simultaneously separated intervals \(L_i\) and \(K_i\) as in [the joint calculation](shared_metric_screens.md#1-ordered-donor-intervals). Require the following data for each occurrence.

1. Both intervals are inside I and belong to different bins. Their lengths are at most G and \(R+4r+1\), respectively. Across the whole family, including within each occurrence, all intervals have mutual P distance above W.
2. There are D donors in \(L_i\), at mutual P distances greater than \(2a\), with short links to one actual site in \(K_i\). These links are private off their common landing and miss the open parts of all other chosen donor links. Their costs are at most a.
3. There is an interval \(S_i\subset L_i\) of length at least \(G/30\), with margins at least \(G/20\) in \(L_i\). Each position of \(S_i\) and its two \(20r\) margins is within a of a short link start in \(L_i\) to \(K_i\). **Every** second-list link starting in \(S_i\) ends in \(K_i\), including any starting away from the designated donors.

Take a maximal family of size f. We show
\[
                              f\gtrsim_\delta g/(HW).            \tag{2}
\]
Suppose \(fHW=o(g)\) on a contrary subsequence.

Insert the W-neighborhoods of the \(L_i,K_i\) in I as Z, as in [the original star test](shared_metric_hubs.md#2-mark-whole-old-stars). Make their endpoints further **initial** centers. Use the [witness ranges](expander_channel_forest.md#2-the-ordered-rectangles-built-before-the-additional-centers) on all second-list links of thick bin pairs. Construct their rectangles on just the short links of cost through a with both tips outside Z and farther than \(1000r\) from initial centers. As before these rectangles have disjoint projection interiors, the recorded coordinates have errors at most \(2a\), and the split at initial centers keeps each projection off Z. There are \(O(b+f)\) rectangles. For their anchor steps use the same advance threshold R. A full step is interrupted if either projection is within \(2000r\) of any additional center.

There are \(O((b+f)H)\) interrupted steps. This is the [interruption count](expander_channel_forest.md#3-forming-a-bipartite-graph) with \(O(b+f)\) source rectangles. In detail the graph at that step has \(O(b+f)\) vertices even after the extra initial cuts. Each removed end group and each charge interval costs \(O(H)\) steps. The coloring, two switches and merger argument use the same separated second-list links at thin pairs and actual anchor spacing \(R-4a\), with the same strict savings. Restricting the short link cost to a only improves the estimates on the anchor errors and prices. The number of possible vertices is \(O(m)\), so H still suffices for the logarithmic girth test. For a charge to an additional center inside a projection, the link from that center is indeed to a different bin from both rails, because its own bin pair is thin. Z need not be used on any physical switch in this count.

Call a departure ordinary when it can reach Z or a \(1000r\)-neighborhood of an initial or additional center by an allowed P ear through \(4r\). Every second-list link out of a position not having such a departure, itself outside this distinguished set, has a thick bin pair and misses all distinguished positions at both ends. It therefore respects the unique destination bin condition of the thick witness ranges.

## 4. The two sources of ordinary departures

On an uninterrupted full step with a projection longer than G, we can use an ordinary departure at distance between \(9R\) and \(G/3\) inward from either end of that projection. Otherwise take the whole failed offset interval as L, and offsets \([G/8,G/6]\) as S, rounding inward. The gains and margins in item 3 hold. Indeed the [long step proof](shared_metric_hubs.md#3-long-steps-yield-two-ordinary-choices) applies on this projection, since its sources are far from all additional centers by the interruption rule. Coverage by short links within a gives at grid spacing \(5a\) over \([10R,G/4]\) more than \(D(R+4r+2)\) donors, all paired to one interval K of at most \(R+4r+2\) sites. Take K to include all opposite tips of the short links from L. Their recorded positions are within R of the opposite initial anchor, since the recorded sources are more than R after the initial anchor in the orientation used to define steps. These new intervals are clear of Z and more than W apart. As in the cited proof the selected D links have disjoint open interiors and miss all old star links. An old open hit would allow an ordinary departure to the old center in Z.

For the last requirement of item 3, a second-list exit from S stays in I by its clearance. Since its start is in the open thick witness range it can go only to the original opposite bin. A landing outside K there would interleave strictly with a short link chosen to the appropriate side of the source at distance between \(10r\) and \(15r\). Such a link exists by coverage. An open meeting would connect two nearby starts at price through \(3r\), impossible by direct shortening. Otherwise the reversal pays for both links just on the source displacement, again impossible. Thus the additional data are available, violating maximality of f.

On q consecutive uninterrupted steps with both advances at most G, [projection supplies an ordinary departure](expander_metric_optimal.md#4-departures-with-the-new-grouping) between the second and penultimate anchors on one of the two sides. We check the use of the smaller q carefully. Use the robust crossing E of a middle anchor, whose price can now be as high as \(2r\), with all three interleaving gaps over \(20r\). As in [the original projection](metric_price_power.md#4-projection-forces-a-stellar-exit-in-a-run), the crossing meets at most one of the two bins at its tips. Use a subrun of \(\lfloor q/4\rfloor\) steps to the appropriate side. The inner E tip lies inside every anchor span of that subrun, and its outer tip lies outside them all. Take two A sites x,y near the quarter and three-quarter anchor ranks and their exterior return using E and the necessary two bounding rungs. All the P positions on it are outside the two bins or at ranks outside the interval strictly between x and y.

Suppose the desired ordinary departure does not exist. Any X walk of price at most a from a rail site at more than \(10a\) ranks from the subrun ends moves at most \(3a\) ranks on P. Indeed at each leg to a rail one uses at most three ranks, by same-bin displacement and the inversion test on opposite rails. A first exit to another bin would give the prohibited ordinary departure or violate uniqueness of the thick destination bin. Here a hit away from the two bins has a link with span greater than its cost, since the last rail site is farther than \(2r\) from either bin end. In this central part of the run the source is also farther than \(1000r\) from all centers and outside Z. Neither leaving the prescribed working graph nor using a forbidden edge can occur without reaching a terminal first.

Project an X geodesic between x,y to their A interval within T. Consecutive projections move at most \(3(2T+1)\) ranks by the preceding argument. Some central projection is therefore within \(2T\) of the exterior return. Its approach through \(2T\) uses the small displacement bound just proved. When it reaches an open E or rung site, continue to the nearer original tip. This final continuation costs at most r but has **no intermediate P visit**. Thus from the last rail visit on the approach, one single leg through \(r+2T\le2r\) suffices after erasing loops. At the central ranks even such a leg cannot leave the two bins, by the same second-list and ordinary departure test. A leg within the bins moves at most three ranks, by the actual anchor spacing \(R-4a\) and the same inversion inequality, allowing cost \(2r\) on this leg. In all cases the rail displacement is at most \(3a+3\), impossible at the ranks on the exterior return. This proves the assertion. The long part of E has not been charged as a succession of r rank changes.

## 5. End choices and total cost

Peel the interrupted steps and all tails. On each remaining run of full steps do the following. If there are fewer than \(4Q\) steps, peel them all. Otherwise keep all as one central pair. There are \(O((b+f)H)\) central pairs and \(O((b+f)HQ)\) peeled steps and tails. Take the original [hub intervals](shared_metric_hubs.md#4-checkpoints-and-end-choices) including all initial and additional centers and Z. They cost in total
\[
                O_\delta\big(fW+Jr+(b+f)HQR\big)=o(g).
\]
A central projection is still trimmed only at its ends, by at most \(b_0+1200r\) per end. The additional centers are more than \(2000r\) from it and all initial marked material is outside its open projection before thickening.

At noncentral segments use coverage through a for the usual offers \(2b_0\) to \(3b_0\) inward. A start without an ordinary departure must use a short paired record at a thick bin pair. It then lies in the interior of a peeled projection away from its initial R positions, so the other tip is in a hub by the earliest anchor rule. At a central end use the [two cases and additional singleton](shared_metric_hubs.md#4-checkpoints-and-end-choices). Section 4 gives both required kinds of ordinary departure. The mixed rung when used is the actual anchor 1. Its tips lie outside Z and the center neighborhoods. Mixed choices on different ends cannot meet by [the two-price conflict test](metric_sparse_power.md#3-no-two-of-these-mixed-rungs-meet), using the thin-pair rule for an ordinary departure and the unique thick destination otherwise. Hence [the physical assignment](shared_metric_hubs.md#5-simultaneous-realization) applies, including conversions at cost \(5r\). All end clearances and displacements used there hold with \(b_0,R,Q,G\) above.

The old-edge losses beyond the hub intervals are
\[
              O_\delta\big((J+(b+f)HQ)b_0+(b+f)HW\big)=o(g).
\]
The saving is strict by the same offsets. This contradiction proves (2).

## 6. Many actual turns

For the first conclusion of §1 take \(r=a,\ D=\lceil m^\sigma\rceil\) and sufficiently small fixed \(\delta\). The first term \(rJ=o(g)\) uses \(\theta>3/5\). The other term in (1) uses \(\sigma<2\theta-1\). The stars selected in (2) have the claimed powers and privacy.

For the second conclusion take \(r=d,\ D=1\) in §2. Now \(G=10^8 rR\) and \(a=o(r)\). The first term in (1) uses \(\gamma<(5\theta-3)/2\) with sufficiently small \(\delta\). The second uses \(2\gamma<2\theta-1\), implied because \(\theta\le2/3\). This gives \(f\gtrsim_\delta g/(HW)\).

Sample short links to \(K_i\) at starts within a of a grid on \(S_i\) of spacing \(5a\), omitting endpoints if needed. The starts differ by more than \(2a\), and their landing coordinates are nonincreasing in P order. Indeed an open meeting shortens directly between starts. An increase would give the ordinary two-link reversal, dropping fewer than g edges and saving strictly on the two-link cost. Thus the sequence has at most \(R+4r+2\) consecutive constant portions. Discard the \(30r\) margins of each portion and take disjoint windows of length \(20r\) separated by at least \(20r\) in the remainder. One can take \(\gtrsim G/r\) windows per i, since the total loss including the short leftovers is \(O(200r(R+4r+2))<G/100\). A constant portion uses the P interval between its first and last actual start. The gaps between adjacent sampled starts are at most \(7a\), so these inter-portion gaps and end rounding are also absorbed in that loss.

Fix a window with common actual landing h. Every cheaper leg through \(2r\) from a position in the window can only go to h. It goes to \(K_i\) by §3. For a different target in \(K_i\), choose a sampled origin at distance between \(10r\) and \(15r\) to the appropriate side, possible by the margins. The same meeting or interleaving argument as §4 excludes it. Consequently **in \(X-h\)** every walk through r starting in the middle half of the window pays its displacement between P visits. Before a first violation the visits remain inside the window and away from true terminals.

Take two sampled starts in this middle half at separation in \([r/4,r/3]\). Remove the h incidences of their links, leaving feet adjacent to h and possibly trivial initial portions. The distance between the feet in \(X-h\) is at least \(r/4-2a\) by displacement, and at most \(r/3+2a\) by the actual two portions and P. A geodesic between the feet is a genuine angular path of the claimed length. Every site on it can be reached in \(X-h\) within \(r/2\) from the first sampled start. The degree of h is \(\gtrsim r/a\) by the many different short sampled links in the same window and their open disjointness.

Such paths for distinct windows cannot meet. Every approach from its sampled start just described also avoids all other selected h sites, by displacement and the separation of the \(K_i\) from all windows. Thus a meeting would give a walk of length at most r starting at one sampled start in its own deletion and ending at the other start, impossible. This proves simultaneous vertex disjointness. The number of paths is at least a constant times \(fG/r\); different i have disjoint \(K_i\). This gives the two counts of §1. No path through one h has been used as a path in the graph deleting that same h.

[Finite controls](shared_metric_angles_check.py) and [receipt](shared_metric_angles_check.txt) cover the two discarded scales, the final rank leg and the constant-landing windows. [The singleton checks](shared_metric_hubs_check.py) and [interruption checks](expander_channel_check.py) apply separately to their respective finite operations.
