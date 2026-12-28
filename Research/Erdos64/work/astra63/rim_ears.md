# Finite prices near one long rim, even with other visible lines

Work with an oriented logical rim of m sites in a simple bounded-degree graph, with the independent [weak intervals](weak_bins.md) and all other edges bare. Suppose that after omitting at most a fixed c of its edges, the sum of the lower prices along the rim is at most \(K_0 m\). No upper bound is imposed on the omitted prices, or on any price off the rim. In any local limit rooted uniformly on this **one rim**, as \(m\to\infty\), all finite logical ears between rim sites have finite prices almost surely. Their ends can be on different limiting lines.

Here and below a logical ear has both ends in the rim, no rim edge and open interior off the whole rim. What is gained over [the single-line result](finite_line_prices.md) is that no information is needed about which sites further round the same finite rim remain visible at bounded distances. The additional price-sum hypothesis comes from [a real choice of atom](descendant_jump.md#a-maximal-circumference-choice). We also prove a finite counting estimate.

## Parallel ears at two bins

Let a family of pairwise vertex-disjoint ears have at most h logical edges each, \(h\ge1\). Let \(B\ge h\) be an integer. Cut the rim at every omitted edge, and at one edge if none were omitted. Within each resulting path partition into consecutive bins of lower-price length at most B by starting at the first site and continuing until the next step would exceed B. The number of bins is at most
\[
                           q\le c+1+K_0m/B .
\]
The last rejected edge between bins is included in the charge for the earlier bin and never used for the next charge. A giant edge creates no subdivision sites in this count.

Restrict to ears of lower price at least \(32B\) joining **different** bins. The number of occupied bin pairs is at most \(Kq\) for an absolute K. Keep one ear per pair and use [the large-ear test](weak_bins.md#large-ears-and-separated-tips), which needs just the logical length bound and the large lower prices. Positivity puts each bin's logical length at most B.

For a single pair of bins, write \(x_i,y_i\) for the coordinates of the tips of ear i, measured in lower price on the two bins separately. The x's are distinct integers in \([0,B]\), as are the y's. Put \(p_i=l(\text{ear }i)\). Two ears and the intervening bin arcs give a simple logical cycle. At its preceding power \(D_{ij}\), holding the bin arcs at their lower prices, we have
\[
 \frac{d_{ij}-2h}2 <D_{ij}-p_i-p_j<d_{ij},
        \qquad d_{ij}=|x_i-x_j|+|y_i-y_j|.                   \tag{1}
\]
The upper price of each ear is at least twice its lower less h, so the two strict endpoints give (1). Each power is at least \(64B-2h+2\) since the two ear widths add. Thus for any four different ears
\[
                         D_{12}+D_{34}=D_{13}+D_{24}.
\]
Indeed these opposite sums differ by a multiple of at least \(64B-2h+2\), whereas (1) bounds the absolute difference by \(4B+2h\). The four lower ear prices cancel. This is the [common-label calculation](activation_hubs.md#three-elementary-path-tests) with a two-coordinate distance in place of one turn.

Put \(a=\lceil B^{2/3}\rceil\). Four points with
\[
                  d_{12},d_{34}\le2a,\qquad
                  d_{13},d_{24}>4a+2h
\]
would contradict this identity.

There are at most \((1+B/a)^2\) cells in the grid indexed by the floors of \(x_i/a,y_i/a\). More points force a first close pair. Discard all points whose first coordinate is within \(4a+2h\) of either of those two first coordinates. This costs at most \(16a+8h+2\) by distinctness. A further grid collision would supply the forbidden second pair. Thus each bin pair has \(O(B^{2/3}+h)\) such ears, for a total
\[
                     O\big((c+1+K_0m/B)(B^{2/3}+h)\big).       \tag{2}
\]

## Ears in one bin

For fixed h, the supremum over disjoint families of the fraction per m of ears of lower price above H tends to zero as H increases after taking the upper limit over the sequence. To see this, first fix B. Use (2) for the different-bin pairs once \(H\ge32B\). For the same-bin ears, separate into at most \(B+1\) classes with at most one ear of each class per bin. Within a class use [the switch inequality](line_variation.md) on the indicated subarcs, with path bound B. All switches keep simple cycles once the rim is large. Indeed the segments are disjoint, the ears have disjoint supports and no other hits on the rim, and the untouched portion prevents a degenerate closure. For a single replacement the excluded arc has at most B edges. The count in each class is at most
\[
                         2+ O_B(m)/(H-B)
\]
when \(H>B\), since the old subarc has lower cost at most B. Let H tend to infinity, then B to infinity at fixed h. Equation (2) contributes \(O(K_0(B^{-1/3}+h/B))\) in that last limit.

## Conditional local conclusion

In the bounded-degree setting above, the limiting component of the root has only finite chosen prices on all rim sites and edges and on every ear between decorated sites. For a fixed inspection radius and ear length bound, any positive density of roots seeing unbounded lower price on one such ear would give positive density of disjoint ears above arbitrarily large fixed thresholds by thinning in bounded balls. In the finite graphs all the visible decorated sites belong to the **same actual rim**. This contradicts the estimate. Likewise the original sum assumption controls line-edge prices by truncation and averaging, including line edges at any fixed distance from the root. For upper prices use \([l,2l+1]\) at each selected edge. Even if using the original upper prices, every limit edge on a finite cycle has bounded excess by the signed circuit test.

In particular on the event that the component is 2-connected every edge has finite prices. Subdivide an edge outside the lines once and use a two-fan to the set of all line sites, as in [the single-line proof](finite_line_prices.md). One may choose paths to the set stopping on first arrival so the segment through the subdivided edge is a genuine ear. The argument applies also when the ends already belong to lines. Delete the subdivision in reading the ear.

This theorem does not assert uniform integrability in the finite samples or control a price in the remote part of the actual menu. In the real choice of an atom of largest logical circumference with weak descendants, the [two-slot result](descendant_jump.md#a-maximal-circumference-choice) puts the mean chosen prices of the limiting root line under a finite bound even without assuming a single visible line.
