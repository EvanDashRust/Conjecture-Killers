# Arbitrarily sparse damage in the logical detour theorem

29 December 2026 UTC. Written upgrade of [uncapped detour](uncapped_logical.md) using that theorem itself on **three damaged sites** at a time. The point is to prevent one lost site from producing two new mobile losses, over and over through the splitting levels. We change only one deletion in [the separation of distant rails](geodesic_slots.md).

## Statement

Use a connected logical subgraph G of a finite simple 3-connected graph H with the physical hypotheses of [the uncapped theorem](uncapped_logical.md#statement). The edges carry the actual private slots. The full expansion avoids dyadic cycles and has order at most N. At two distinct logical terminals write d for their unweighted **logical** distance and b for the largest **physical** length of a simple terminal passage. Count by z the logical sites losing any H incidence. Then
\[
              d\to\infty,\qquad z=o(d)
                   \quad\Longrightarrow\quad b/d\to\infty.       \tag{1}
\]
There is no fixed power saving in the damage hypothesis and no maximum-degree restriction. This does not use a bound on the physical price of a missing edge.

Suppose instead \(b=O(d)\). Take the original logical geodesic P. Use [the moving split](logical_geodesic_split.md#one-moving-split) with [the uncapped adjustment](uncapped_logical.md#2-one-more-test-on-a-child), including the terminal-core trimming, the hanging tests, and all prices at their actual contacts. Take k fixed sufficiently large for the exponents there. Its sections F contain a whole interval I of P, with its two-terminal core T, internal marks in T, and actual exterior labels S. A site off the internal marks retains every H incidence in F except for possible incidences to S. The initial number of marks is at most z. When applying those results, **do not use** the old multiplication of the initial damage by the number of levels.

## The one change at a gap

In a parent with nominal size D and gaps of \(L=\lceil D^{.92}\rceil\) omitted sites, use A and B for the whole prefix and suffix at one gap. A crossing runs from A to B with interior outside both. Take the original list of all cuts for all the gaps before performing deletions.

Recall [the second kind of crossing component](geodesic_slots.md#components-where-neither-rail-has-a-long-return). This W is a component of \(F-(A\cup B)\) off all of I, touching both sides. Every proper return through W to a single side costs less than \(L/3\) in logical steps. Its sets X and Y of contact sites on the two sides each have span less than \(L/3\), by logical isometry. All occurrences of this W in the following argument refer to one whole component of \(F-I\). Treat the W's with an incidence to S by the original exterior-label rule. Consider one without any such incidence.

For each crossing we use the bridging open region U of that second-kind proof, with outside neighbors x and y in F. The following details of the construction matter.

* On either side with at least two contacts take the union of the paths between its contacts inside that side's contacts and W. Its sites are within \(L/3\) of the corresponding rail using paths in that union. The two such cores are disjoint with no edge between them. A component away from either one has at most one neighbor in it, by the two disjoint approaches to different contacts. Thus the bridge between the cores has attachments x and y. We can take just the component between them used by the crossing, or the entire parallel union with the same attachments.
* A singleton side has its unique P site as that attachment. With just one nonsingleton side take the component off its core used to reach the other rail. With two singletons take the whole W. In every case U is nonempty, off I, with a path between the two attachments using only its interior. Its neighbors in F are exactly x,y.

U must contain a mark, or it is behind at most two sites in H. By the core rule every mark lies in T. There are two ways to pay.

### A single mark

If any such U in W has only one internal mark, use it as follows. Take one short approach from each attachment to its rail, in the respective contact core up to the first contact, allowing a zero-length approach. Call the two P sites a and b' and their separation r. We have \(r\ge L\). Inside \(U+x+y\) with just the edges touching U, the x,y distance is at least
\[
                         r-2L/3\ge r/3 .
\]
Indeed a shorter passage, combined with the approaches, would shorten P. The approaches are disjoint, avoid the interior of U and do not meet P earlier.

That x,y problem has at most **three** sites losing H incidences, the one mark and the two contacts. All its logical edges still have their full genuine private prices. Apply the **old** [uncapped theorem](uncapped_logical.md), whose damage condition at these distances is satisfied. Consequently for any lower nominal cutoff \(D_*\) sufficiently large the maximum price inside this region is at least \(C(D_*)r\), with \(C(D_*)\to\infty\). The statement is uniform by choosing a countersequence to any failure as \(D_*\to\infty\).

Retain one such priced crossing as a witness and remove **all of W**, now for every gap. Put a mark at each of its contacts on I, without cutting the interval. These sites lie on P, within \(L/3\) of a or b'. There is no other surviving neighbor to pay. If several original gap tests permit this operation on the same W, use it just once.

Across **all** levels down to \(D_*\), the W's so removed have disjoint open supports. In one parent these are distinct components off I. Child sections do not share open sites, and a removed W never appears in any descendant. The approaches use that same W and no part of P other than the two tips. Therefore whenever the closed intervals of the witnesses on P are disjoint, their substitutions on P are simultaneous physical ones, even between different levels. Price choices use genuine private slots and all remaining portions of P may take arbitrary prices.

Select a maximal such family greedily by nonincreasing r. Each selected interval accounts for contacts of all rejected witnesses assigned to it within a region of at most \(O(r)\) sites. Indeed their intervals intersect it, have no larger length and their contacts are at distance at most one third of their own length from the corresponding ends. The selected prices sum to at most the original b. Thus **all the distinct P sites newly marked by this rule over all levels** number
\[
                              O(b/C(D_*)).                       \tag{2}
\]
In particular the same site need not be paid again. These marks stay on the spine as long as they occur in a section. If a site falls in a deleted gap it incurs just the original gap bill. The marks are never in a later open region off its section's interval.

### Two or more marks

For the remaining second-kind crossings without incidences to S, take the [common deletion in T](geodesic_slots.md#common-deletion-for-old-marks), now restricted to maximal nonempty sets off I with at most two T-neighbors that contain **at least two** current marks. Every still needed U has two or more internal marks. Its intersection with T retains both and is behind at most two T sites. The portion used by the crossing lies in T, by extending that crossing to the ends of I. Thus the common deletion suffices. As in the previous proof, the maximal sets are disjoint by submodularity of the outside-neighbor count and 2-connectivity relative to the spine. Include all their private hanging parts. At most two new marks at surviving neighbors replace at least two old ones per set.

All the comparisons and maximal-set tests are on the **old** parent. Take the union of the deletions. If a maximal set meets a W removed by the single-mark rule, we can still pay the maximal set from its old marks. None of those marks was used to pay for (2). Equivalently, take the union over the required crossings only. The other losses in [the original separation](geodesic_slots.md) were fresh charges and do not use the old mark budget. Separation is preserved, since this is a larger deletion on every relevant crossing. Restore the interval sites at the indicated cuts with just their path edges as before. The [restoration and trimming checks](geodesic_slots_review.md) still apply. In particular no arm through a removed W is retained to restore a star. An old mark off I is carried into at most one child, paid away at the above deletion or transferred once to its unique attachment upon trimming.

## The cumulative account

At a split we now retain at most the parent's internal mark count plus the fresh terms of the original recurrence and the P-site additions in (2). A mark on I may be paid as an exterior label elsewhere only by the usual recorded P deletions. Adding a mark at a site which stays on the interval never makes that site an exterior label by itself. This distinction keeps the old bounds on the **numbers of labels**.

For clarity here are the bills, summing all sections of a level at nominal size D with the same fixed k and \(b=O(d)\). These are the original estimates with the indicated change in the coefficient of the old damage.

* The number of sections is \(O_k(d/D)\). The terminal-maximum cutoff \(D^{1.005}\) and the extended-cycle cutoff \(D^{1.04}\) cost \(O_k(dD^{-.005})\) and \(O_k(dD^{-.02})\) in discarded length, respectively. The latter uses the original proximity bound \(O_k(D^{1.02})\) to an adjacent label after the hanging test, and its overlap coloring. The separation parameter is \(O_k(D^{.12})\).
* The global off-P label list costs \(O_k(dD^{-.52})\) and the sum of adjacent off-P counts costs \(O_k(dD^{-.50})\). The corresponding on-P counts are \(O_k(dD^{-.08})\) and \(O_k(dD^{-.06})\). The new P marks from (2) were not put into these lists. The terms involving the number of adjacent labels and the separation parameter are therefore the same as in [the original split](logical_geodesic_split.md#rank-accumulated-costs-and-the-escaping-sections).
* The original tests of hanging components, low-rank cuts and the [extra price-cap test](uncapped_logical.md#3-the-extra-high-rank-discards) apply unchanged. For a previously marked joint discard the disallowed hanging groups directly. The number of newly charged projection failures is \(O_k(dD^{-.05})\), the low-rank cuts cost \(O_k(dD^{-.03})\), and the additional high-rank discard at the cap test costs \(O_k(dD^{-.23})\) in length. The testing order is essential. We restore cut sites with marks before trimming their hanging parts. Each hanging component containing an old mark pays only one new mark at its attachment in place of the old one, and a cut marker previously present is counted just once. No part of a marked hanging component is needed in an unmarked violation.

Consequently down to a sufficiently large fixed cutoff \(D_*\) all surviving internal marks together cost
\[
                z+O_k(dD_*^{-.03})+O(b/C(D_*)).
\]
The fresh terms sum geometrically with **no multiplier on the old mark count**. Ordinary losses, apart from active intervals, cost \(O_k(dD_*^{-.005})\), with initial end and rounding losses absorbed. These estimates suffice for the fixed-cutoff localization argument as \(D_*\to\infty\). No rate of divergence of \(C(D_*)\) is needed.

## Finish using the three-site case once more

Use the diagonal split into active and surviving mass of [the original argument](logical_geodesic_split.md#rank-accumulated-costs-and-the-escaping-sections). We recall both steps.

At a fixed sufficiently large terminal cutoff the surviving logical volume is \(O_{D_*,k}(d)\) by the component count with bounded path lengths, including the same geometric enlargement of the contact list. More explicitly the number of components per new depth is at most twice the previous marks and boundary together, by the logical 2-degenerate test and full stars off those sites. The number of depth-first levels is bounded at fixed cutoff. Retaining whole slots including incidences to outside labels at unmarked sites costs bounded physical volume per retained slot at this cutoff by the uncapped split's inherited price bound and the price-to-order test. Clip the physical designation lengths using \(\sum_{e\in P}p_e\le b\). The negligible initial marks and (2) leave exactly the boundary-to-length requirement tending to zero for [physical localization](uncapped_logical.md#4-physical-localization-at-every-fixed-surviving-cutoff). The [localized contradiction](logical_geodesic_split.md#no-localization-on-positive-logical-mass) only assumes \(o(d)\) original damage. Thus at a sufficiently slowly diverging stopping scale the remaining inactive mass is \(o(d)\). Concretely, diagonalize the active fractions by level counted up from the fixed bottom. Their limiting sum is bounded by one by disjointness. The surviving mass at the slow stop therefore misses the fixed-cutoff survivors only by a tail tending to zero, besides the ordinary losses, as required for that contradiction.

Every active interval at uniformly diverging D has at least \(D^{.97}\) distinct starts a. Each carries a private W from [the hanging test](logical_geodesic_split.md#testing-the-hanging-parts), with two exits to distinct actual labels. Here W denotes the successful three-contact graph, independent of the earlier use of W in the cut. Write h for either exit label, \(B_a\) for the maximum W turn to the corresponding inward site j from its entrance u, and f for logical distance from P's initial terminal. Then
\[
    B_a\gtrsim D^{1.02},\qquad
    |a-f(h)|\le O_k(D^{1.005})+\operatorname{dist}_{W}(u,j).
\]
The entrance-link bound, the single exit and the logical circumference estimate give these inequalities. W has at most three damaged sites, so again by the **old** uncapped theorem \(D+|a-f(h)|=o(B_a)\) uniformly.

Choose a return per active interval via a P label when available. Otherwise pair at an off-P label using another start at the same scale. Discarding singleton labels loses \(O_k(dD^{-.49})\) length at a scale by the off-P list bound and the \(D^{.97}\) starts per interval. This sums to \(o(d)\). Use as value the sum V of the one or two chosen inner maxima. Each span and each charged interval are \(o(V)\) in length. Select greedily in descending V, forbidding span intersection or reuse of a shared off-P label. Just as in [the small-record calculation](toll_routing.md#5-small-record-intervals-on-the-chosen-path), a selector accounts for intervals within \(o(V)\) of its start, including label conflicts by the common f-coordinate. All selected returns are simultaneous, using their private records and no P site except the tips. Therefore \(\sum V\le b\), which pays for only \(o(d)\) disjoint active mass. This final contradiction proves (1).

This proof depends on the original subpower-damage theorem but uses it only in bona fide subproblems with at most three damaged logical sites. It never applies the new assertion to an unproved child. The auxiliary localization, margin and split inputs remain written dependencies.
