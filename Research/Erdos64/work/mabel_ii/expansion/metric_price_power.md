# A power bound at the actual upper price using only ambient bisection

2 January 2027 UTC. We improve [the relative mesh](metric_jump_mesh.md). The graph argument uses no degree hypothesis, order comparison or dyadic exclusion after one ambient metric input. We adapt [the quantitative strip partition](../../astra63/quantitative_strip_partition.md), replacing the isolated-pair test by projection and resolving conflicts among end changes in two stages.

## 1. Statement

In a finite simple graph X suppose that every vertex of every geodesic is within distance \(T\ge1\) of every simple path with the same ends. Let P be a simple path of m edges in one of these settings.

* **Ordinary.** Prescribe its two different ends. Let s denote their X-distance.
* **With a return.** Use prescribed paths avoiding a given closing edge, or proper passages in a full two-contact opening with these ends. In the second case every open site retains all its X incidences. Suppose there is a fixed external return between the ends of length at most T missing the open region internally, using no opening edges. For the edge case use that edge itself.

There is an absolute C such that
\[
                        G=Cm^{4/5}T^{3/5}                     \tag{1}
\]
suffices for the following assertions.

1. In the ordinary case either \(m-s\le G\), or there is a shorter simple path with the same ends dropping at most G of the undirected P edges.
2. In the return case every \(m>G\) admits such a shortening **in the same test**.

Thus adjacent attainable prices \(a<m\) differ by at most G. For the return case one may start at zero and in the edge case add the edge back, increasing C. This also bounds the gaps between consecutive simple cycle lengths in the whole graph by prescribing any edge of a least high cycle. The lower price need not be attained through that edge.

Apply [ambient bisection](metric_damage.md#4-application-to-damage) to a simple 2-connected dyadic-free host of order \(n\le2N\) with actual low count z. One can take \(T=O_c(z+n^c)\) for every fixed \(c>0\), or \(O(z+\exp(C'\ln^{3/4}(3n)))\) with the additional quantitative inputs there. Increase T to cover the actual return when needed. For a connected opening with a bypass and \(\tau_s(X)=0\) at a short-cycle scale s, a bypass of length at most s exists. The incidence parity on the opening edges at one contact is nonzero on a cycle using this bypass, so some s-short cycle uses exactly one such incidence. It passes through the opening to the other contact and back outside. Thus at bounded z and \(m\ge n^a\) with fixed \(a>0\), the gap and the indicated edit budget are at most \(m^{4/5+o(1)}\), even with much larger terminal maximum. This is still a growing cost.

## 2. The initial domain

Suppose (1) fails by unbounded factors. There is an integer \(g\le m\) such that
\[
                    g^5/(m^4 T^3)\to\infty                     \tag{2}
\]
and no strict shortening drops fewer than g original edges. In the ordinary case also \(m-s\ge g\). Indeed use the minimum of \(m-s\) and the least edge loss of any strict shortening there, and use m in place of \(m-s\) in the return case, allowing an infinite minimum over no shortenings. Write
\[
                   r=\lceil100(T+1)\rceil,\qquad k=1+\lceil m/g\rceil.
\]
Then \(k^5 r^3=o(m)\). A link is an allowed simple P ear of cost at most r, otherwise off P, strictly cheaper than its span on P. Its span is at least g. A specified closing edge is forbidden and in the opening case use only the required working edges.

In the ordinary case there is at least one link. Otherwise project each site of an X geodesic Q between the poles to a nearest P site within T. Consecutive images differ by at most \(2T+1\) in P positions. Indeed join them by the two approaches and the Q step, simplifying first. Split at P visits. Every leg pays its span by the absence of links. Divide Q into intervals of at most \(\lfloor g/8\rfloor\) edges. On any such interval stop at the first image displacement from its initial image at least \(g/3\), if such exists. All images up to that time have diameter at most \(2g/3+4T+2<g\). The walk from the initial image along its approach, Q and the last approach visits P only at these images, since the approaches are shortest. Every part between successive P visits pays its span, since a cheaper part would drop fewer than g edges. Thus displacement is at most \(g/8+2T<g/3\), impossible. Applying this comparison on each full interval gives
\[
                      m-s\le 2T(1+16m/g)<g
\]
by (2).

Within a link span, or the span closed by the specified return, any site farther than r along P from both tips is within r of some link tip. Otherwise take \(2\lceil T\rceil\) steps on either side of that site. Their union is geodesic in X since any shortening would yield a link on splitting at P visits. Before the first shortcut each move pays its span, so it could not reach an original endpoint on this budget. Thus all needed links would be allowed. Return the other way by the two P flanks to the ends of the span and the link or specified return. By bisection the middle site is within T of this route. For a contact on its closing portion continue to the nearer tip at cost at most \(r/2\) more. This gives a walk to a P site farther away along P than its cost. As before the first cheap leg would yield a link within r of the middle, impossible.

A robust crossing is a strict interleaving with all three successive gaps above \(10r\). If a link has no robust crossing, take a shortest span \([a,c]\) of one such link. Enlarge by \(20r\) at both ends within P to form I. A link from more than \(20r\) inside \([a,c]\) ends in I, and every link strictly inside \([a,c]\) has a robust crossing. If all links have a robust crossing, take \([a,c]=I\) equal to P in the return case and one component of the union of closed link spans in the ordinary case. No link leaves this domain from inside. In all cases I has length at least g and every position more than \(50r\) inside I is within r of a link tip with both tips in I. Use only links entirely in I below, except for the crossing used as a metric witness.

## 3. Centers and ordered lists

Partition I into consecutive disjoint bins of diameter at most \(g/50\) and number \(O(k)\). Apply [the center and rectangle construction](../../astra63/quantitative_strip_partition.md#3-a-finite-list-of-centers-and-ordered-rectangles) with the present r,g. We recall the inputs and count.

* Two link starts at separation above \(2r\) and below g have disjoint open parts. An intersection gives a shortening through the meeting. Also a P ear between sites of one bin costs at least their separation. For two ears between the same bins which interleave strictly in P order, the sum of the two within-bin separations is at most the sum of their costs. For disjoint interiors reverse the middle path. For a meeting join the two same-bin pairs separately along the four portions to one meeting. These inequalities also apply to ears which fail the strict link definition.
* Start centers at the ends of the bins and I, and at a,c. For each ordered bin pair a witness is a pair of links with source separation above \(20r\) and different targets. If none exists cover the channel by one center within \(40r\) of all sources or one common target. Otherwise add the minimum larger source and maximum smaller source over all witnesses as centers, and apply the no-witness covering to the parts strictly before the first and strictly after the second, separately. Thus there are \(O(k^2)\) centers. A link is stellar if either tip is within \(500r\) of any center, and paired otherwise.
* Write l,u for the two witness extrema on one source bin. Paired tips lie in \((l+500r,u-500r)\). For two different target bins the intervals \((l+400r,u-400r)\) are disjoint. A common interior point permits witnesses on opposite sides with the target bins ordered cyclically, interleaving the two families. Their open parts are private by source separation. Both families have reversed order by the interleaving inequality. The [four-link reversal](shared_anchor_matching.md#4-actual-third-destinations) drops fewer than g old edges while the source gaps alone pay more than the four links, impossible.
* For each unordered pair take the earlier bin A forward and later bin B backward. Sort paired links by sum of coordinates, using running coordinate maxima for the two recorded coordinates. Each is within \(2r\) of its actual position by the interleaving inequality. Split this list whenever either coordinate leaves a chamber between consecutive centers. There are \(O(k^2)\) resulting lists. Indeed a split needs a center strictly between successive recorded positions on at least one rail, and each such center can serve at most once by monotonicity and separation for different targets. The two projection ranges of each list constitute a rectangle, allowing singletons. All projection interiors are disjoint and contain no center or other singleton projection. These are bookkeeping coordinates only.

## 4. Projection forces a stellar exit in a run

Put
\[
 b=10^4r,\qquad R=10^9kr,\qquad
 U=\left\lceil\sqrt{mR}/k\right\rceil,\qquad
 q=\lceil10^5 r\rceil,\qquad Q_0=q+10.
\]
From (2), \(R=o(U)\) and \(q k^2 U=o(g)\). Starting at the first pair of a rectangle, repeatedly take the earliest next pair advancing **both** recorded coordinates by at least R. Call it the next anchor. These transitions are full steps, small when neither advance exceeds U. There is also a last tail. On each step or tail any record of this list strictly between its bounds in one coordinate has at least one coordinate within R of the initial anchor. This follows from monotonicity and earliest choice.

Any q consecutive small full steps have a stellar departure on at least one projection, between the second and penultimate anchors of this group and more than \(100r\) from them.

Indeed take the middle anchor L and a robustly crossing link E, available because the paired tips lie strictly in \([a,c]\) by clearance from the centers. E has at most one tip in the union of the two bins. Two would lie in different bins by span, and give interleaving at separations above \(10r\), impossible. If its inner tip (inside the span of L) is in a bin, take a subrun of \(\lfloor q/4\rfloor\) steps earlier than L at least five steps from both L and the group beginning. If the outer tip lies in a bin take such a later subrun instead. If neither tip is in a bin either choice works. All anchor spans of this subrun contain the inner tip of E and exclude its outer tip. Both E tips lie off the subrun's two closed projections and this holds for the actual anchor positions by the robust gaps.

Use the actual anchors of this subrun. Throughout the rank argument the two rails are the **two entire bins**, so positions outside the subrun have rank zero or full when beyond all its tips. Successive tips are separated by at least \(R-4r\) on both rails. As in [the activation screen](activation_screen.md#3-project-onto-two-physical-paths), measure the rank of any rail site by the number of these tips strictly preceding it on its oriented rail. For a P ear through r with tips on **opposite** rails, the rank change is at most three. A larger change gives an intervening anchor with strict inversion in the oriented coordinates, strictly interleaving in P order with a separation above \(2r\), contrary to §3. For a same-rail leg the rank change is at most one by its cost, and likewise on a P step. Thus a walk through r from a rail site changes rank by at most \(3r\) up to the first P visit outside the two rails.

Suppose there is no stellar departure as claimed. Starting at a rank more than \(10r\) ranks from either subrun end, no such short route can visit P outside the two rails. Otherwise take its last P visit before first exit. Its position lies between the bounding anchors on its projection with the required margins, farther than \(500r\) from any center and farther than r from either bin end. Neither reaching an original pole nor leaving the test is possible before this exit. The exit leg is a link and ends inside the domain by the \(20r\) rule. If paired it would belong to this same destination bin by the separated ranges in §3. Hence the other tip lies within \(500r\) of a center.

Choose x,y on A at one quarter and three quarters of the subrun ranks, rounding to matched tips. Join x to y around the exterior using the two anchor ears if needed, the P portions toward the two ends of E and E, erasing loops. The only P sites on this return are at ranks at most that of x or at least that of y, or outside the two rails. Project an X geodesic from x to y within T of the A interval from x to y. Consecutive images move at most \(3(2T+1)\) ranks by the preceding no-exit observation. One image has rank within that bound of the central rank. The same geodesic site lies within T of the exterior return, hence this image is within \(2T+r/2\le r\) of a listed P site by continuing to the nearer tip on a link if necessary. The rank difference is above \(3r\) or there is an exterior exit, both impossible. This proves the stellar assertion in both subrun directions.

## 5. Exposed parts and the number of offers

Use the [flank and hub construction](../../astra63/quantitative_strip_partition.md#5-trimming-the-flanks-without-paying-per-small-step) with \(Q_0=q+10\). In each rectangle use the earliest start and latest finish of \(Q_0\) consecutive small steps. If this entire range contains at least \(2Q_0\) steps, retain all the full steps between these bounds as one central pair, including both end groups. Otherwise retain none. Peel all other steps and tails. The number of central pairs is \(O(k^2)\), and the number of peeled steps is
\[
                         O(q(k^2+m/U)).
\]
Indeed a remaining flank has no run of \(Q_0\) small steps except possibly two overlapping end groups now counted separately, and there are at most \(m/U\) nonsmall steps by disjoint projection interiors.

Put into a closed subset of I the \(600r\)-neighborhoods of the centers and all projected endpoints of rectangles, central pairs and peeled steps. Include also the first \(R+10r\) positions of each peeled projection in its own orientation, or the whole if shorter. Enlarge by b in both directions and fill all gaps shorter than \(10b\), clipping to I. Use the resulting intervals as hubs. The sum of their lengths is
\[
       O(q(k^2+m/U)R)=o(g),                                    \tag{3}
\]
since both \(qk^2 U\) and \(qmR/U\) are \(O(k^{3/2}\sqrt{m r^3})=o(g)\). The domain endpoints are in different hubs. A segment is the remaining P portion between successive hubs. Each central projection contributes a whole segment, trimmed only at its ends by at most \(b+600r\) per end. Indeed there is no internal center or other rectangle end, a peeled portion extends away from such a projection, and its length before trimming is at least \(2Q_0 R\).

Give each segment end either one ordinary departure toward a hub, or a list of mixed alternatives as follows. These are the [two end types](../../astra63/paired_strip_parity.md#one-ordinary-change-can-pay-for-its-opposite).

1. On an ordinary (noncentral) segment take one departure between \(2b\) and \(3b\) inward from either end, using link coverage. Its link reaches a hub. This is immediate for a stellar link. For a paired link its recorded source is strictly inside a peeled projection and farther than R from its initial position. The other end is therefore within \(R+2r\) of that step's opposite initial position. In a gap between projection ranges there is no paired choice. The thickening by b pays for the coordinate error at all these boundaries.
2. At either paired end of a central pair read both projected lists inward, reversing near the far end. Apply §4 to the q steps beginning with the **fourth** step here. Use its stellar departure on one projection X, going to a hub. On the other projection Y take \(B=100k\) possible link starts, separated by more than \(10r\), more than \(100r\) inside the second step. This is possible by coverage and the choice of R. If any is stellar, use it as an ordinary departure. Otherwise take the B links as candidates for a mixed move. Their recorded positions on X are in its closed second step, by monotonicity. Each of their actual X tips therefore precedes the designated stellar departure by at least \(R-4r\) in the inward direction. The Y and X tips are both at least \(R-b-602r\) from their own hubs along those segments.

End portions at the two ends of any segment are disjoint. For central pairs this uses the two disjoint end groups, and their lengths used are at most \(Q_0U+2r\) each. All candidate Y starts across **all lists** have mutual coordinate separation above \(10r\), including between lists by the margins from their segment ends.

## 6. Conflicts and real landings

Select one candidate per mixed list with no two selected open parts meeting. A candidate meets at most k choices internally from all other lists. Indeed the Y starts of any two choices so met could be joined at cost at most \(3r\) otherwise off P, through the common candidate. Their separation exceeds \(10r\) and therefore must be at least g. At most k such positions fit.

Choose independently uniformly in every list. A conflict event specifies one conflicting pair selected, of probability \(B^{-2}\). It has at most \(2Bk\) neighboring events using either of its lists and is independent of the collection of all others. With \(p=2/B^2\),
\[
                    p(1-p)^{2Bk}\ge B^{-2}.
\]
Thus avoidance of all events has positive probability. Indeed inductively any event given avoidance of a specified smaller set of other events has conditional probability at most p. For a new conditioning set first impose the nonneighbors, preserving the unconditional numerator bound. Then divide by the conditional probability of avoiding the neighbors, at least \((1-p)^{2Bk}\) by sequential exposure and induction. All avoidance probabilities used are positive by this same product argument starting with the empty set.

Now consider the original ordinary choices including those on X. If a selected mixed link meets one of them internally, **convert** its Y end to an ordinary departure by following its approach to this meeting and the ordinary link to its hub, simplifying. This costs at most \(2r\). Keep the corresponding X departure ordinary. All ordinary choices now avoid the open parts of every remaining mixed choice. The converted case requires no movement on X by the Y departure.

Ordinary choices may share interiors. Make a graph of just their off-P interiors, their final edges into actual arrival sites of hubs, and those arrival sites. Use no P edges and omit first edges at the departures. Take a shortest-path forest toward all the arrival sites, with each such site a separate root. For each ordinary departure keep its first edge and follow this forest from the other end. Keep single chords directly. These are true paths otherwise off P of cost at most \(2r\). Two of them with different landing sites have disjoint interiors. No departure can now lead to its own hub, since the P distance to its hub is above \(2r\) and the whole span to it is below g by (3) and the end-length bounds. Such a passage would have given a direct shortening. Assign actual target hubs **after** this forest operation.

## 7. One path and the old edges actually lost

Give each end its unchanged name and alternative name, using the forest target for an ordinary choice. For a remaining mixed end on Y label the alternative by the hub at the near end of X. It differs from the original Y hub by the span of the paired link and the end-length bounds. Apply [the endpoint assignment](../../astra63/gap_parity.md#1-permuting-endpoint-assignments) in the order of the hubs to obtain a nonidentity spanning path with the same extreme names.

At a mixed pair write \(a_1\) for the offset of the ordinary X departure from its hub, \(a_2,b_2\) for the X and Y offsets of the rung. If both stay, keep both segments. If only X changes use its ordinary option. If only Y changes, the two segments meet at the X hub in the assignment. Suppress that join and use the rung from their two interiors. This cannot suppress an extreme name by its degree. If both change use the ordinary X option, and from Y use the rung and then the portion of X **toward** its hub, left free by the X change. The old edge losses in the three changed cases before hub joins are respectively
\[
                        a_1,\quad a_2+b_2,\quad a_1-a_2+b_2.
\]
Each is greater than the new link costs by the margins of §5, even paying \(2r\) for an ordinary option. Each other ordinary change drops at least \(2b>2r\) edges. All suppressed joins are compatible because they involve disjoint segment ends with middle portions retained.

Where two ordinary requests meet at the same physical landing site, join directly through their tree path at the first meeting of the forest paths. This costs at most the two proposed prices together. There is no other incidence at that hub in the assignment. No other site of either path can be needed elsewhere, since forest paths with different targets are disjoint. At other unsuppressed hubs join the two true arrivals by the intervening P portion within the hub, with the domain endpoint as one position for an extreme hub. This includes unchanged incidences. Each such hub is visited at most once.

Restore P outside I. This gives one simple permitted path. Some operation changed, the newly used links cost strictly less than the dropped edges of the segment ends, and no hub join costs more than its hub. The number of omitted old edges is bounded by (3) plus
\[
              O\big(q(k^2+m/U)b+k^2 Q_0 U\big)=o(g).
\]
This contradicts denial and proves (1). The proof does not claim that a path within G of ordinary distance can be shortened with that same edge budget. In the price conclusion one may use the distance itself in that range.

[Finite tests](metric_price_power_check.py) and [receipt](metric_price_power_check.txt) exercise the projection and assembly estimates and potential intersections of ordinary options. The asymptotic claim is a written deduction.
