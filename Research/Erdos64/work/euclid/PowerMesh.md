# A power bound for gaps in a graph with an ambient distance bound

2 January 2027 UTC. This strengthens [the logarithmic estimate](LogMesh.md) by stopping the ordered partition at different places in different rectangles. The key is a single first contact that advances on both axes. A later star on **either one** of the two axes can settle both end choices. In its absence all but a few contacts in the next portion are eligible for [the isolated cover](TwoRails.md#4-what-an-isolated-ordered-family-can-contain).

## 1. Finite theorem

Let X be a finite simple connected unweighted graph. For an integer \(T\ge1\) suppose that for every two vertices, every vertex on every geodesic between them has distance at most T from **each** path between them. Use [the three physical tests](TwoRails.md#1-price-test-and-metric-input). On a simple path of length b, let \(0<g\le b\) with no admissible length strictly between \(b-g\) and b.

1. For ordinary prescribed endpoints assume a strictly shorter path exists.
2. When forbidding an actual edge between the endpoints use X including this edge in the distance hypothesis. Subtract the one closing edge when measuring b.
3. For a path with all internal sites in a connected open region and ends of different prescribed classes of its true exterior labels, assume as before a nonempty interior, no other label use, and that the labels are connected together off the open region. Either extreme can change its actual label in its own class.

In cases 2 and 3 no lower witness is required. In all cases
\[
                     \boxed{g\le 10^{12} b^{4/5} T^{2/5}.}       \tag{1}
\]
The inequality is uniform over X and the tests. The exponent on T is relevant. A hypothesis \(T=o(b)\) alone does not give a decaying relative bound by this theorem. No rank, dyadic, label-count or minimum-degree hypothesis is used in proving (1).

## 2. The cap can be fixed before the ratio

We improve the first-test selection in [TwoRails §3](TwoRails.md) to
\[
                              q=400T,\qquad g\ge1000q.
\]
Suppose there is no real jump of price at most q. Then every path of price at most q between P sites pays their P displacement. Use exactly the same division into \(\lceil3b/q\rceil\) pieces and project to the shortest path Q. Write \(c_i\) for the division coordinates and \(t_i\) for the projected coordinates along Q. The projected points are within T of the respective division sites, increase in order, and satisfy
\[
             c_{i+1}-c_i-2T\le t_{i+1}-t_i\le c_{i+1}-c_i+2T .
\]
This part of the earlier proof needed no inequality on \(b/g\). Each P piece has length between \(q/5\) and \(q/2\).

Take the first i with \(c_i-t_i\ge 5q\), possible since the final loss is at least g. The current loss is at most \(5q+2T\). Compare the prefix of Q through \(t_i\) and the suffix of P from \(c_i\).

* If they meet, take a common site of largest P coordinate c, writing t for its Q coordinate. The path using the prefix through t and suffix from c is simple. We have \(c_i\le c\le c_i+2q\). Indeed if \(c\ge c_{i+4}\) take the division point immediately at or before c, with index j. Its image is within \(q/2+T\) of the common site, while \(t_j-t\ge4(q/5-2T)>q/2+T\). This is impossible on a geodesic. With fewer than four pieces left the stated upper bound holds anyway. Also \(t_i-t\le 2q+T\) by going through the \(c_i\) site in X. Thus the saving \(c-t\) is between \(5q\) and \(9q+3T\).
* If they are disjoint, join them by a subpath of the actual connector of length at most T between the division site and its image. Use the last visit to the prefix before first reaching the suffix. The P coordinate of the join differs by at most T from \(c_i\) by the absence of a jump. The Q coordinate is within T of \(t_i\) by geodesicity. The resulting simple path has saving between \(5q-T\) and \(5q+4T\).

Both violate the gap. Thus the real jump exists, without a factor of \(b/g\) in its price. All three conclusions of TwoRails §3 apply at the displayed cap. In the last two tests the existence argument for the first test is unnecessary.

## 3. The price of coincident approaches

We use the end assignment of [LogMesh §6](LogMesh.md#6-one-actual-path) with a weaker cost guard. Partition the working interval J into at most m bins of length at most \(g/20\), where
\[
                       m=\lceil40 b/g\rceil+2.
\]
Assume there are closed integer hubs including both ends of J, with at least one intervening gap. In each gap choose two jump starts in order, one for each end, and let each of their other tips be in a hub. The two end pieces of the gap are stubs, the enclosed portion is its middle. Require

* all stubs and all middles have length at least \(s=100mq\),
* the sum of hub widths and stub lengths is less than g.

There is **no** bound needed on the total number of gaps in terms of s. In an open-intersection group of more than m selected jumps take any connected subfamily of exactly \(m+1\). Two starts share a bin, have coordinate distance at least s, and can be joined off P through those interiors for price at most \((m+1)q<s\). The starts are strictly internal, so this would be a prohibited saving. This also applies to virtual exits using the real interior before the final label. Thus each group costs at most mq. It cannot assign a destination to a start's own hub, by exactly the single-saving check in LogMesh §6. The parity and physical lift there apply. Each **used** group costs less than one changed stub and has at least one changed stub, distinct across groups. The total saving is positive and below g. This is impossible.

## 4. Parameters and initial cuts

Suppose now that (1) fails. Then \(m\le43 b/g\), so
\[
            b>10^{60} T^2(b/g)^5 >10^{40}q^2m^5 .
\]
Put \(L=q\sqrt{b/m}\), using L for a real length in this proof. Thus \(L>10^6s,\ g\ge1000q\), and
\[
                   10^{16}m^2L <g,\qquad
                   m q^2 b/L=m^2 L.                            \tag{2}
\]
For the first inequality use \(g\ge 40b/m\) and \(q m^{5/2}/\sqrt b<10^{-20}\). All later rounding is outward.

Use the populated J of TwoRails §3 with §2 above. Use the initial \(H_1\), rectangles, and monotone curves of [LogMesh §2](LogMesh.md#2-a-finite-ordered-partition). Here and below the large \(U_0\) and the dyadic h of that note are unnecessary. Only the bin width, \(q=400T\), the gap margins and the order tests enter that partition. A star site means a coordinate with a jump to \(H_1\), including a virtual jump to an extreme. For its use as a start it will have to be outside \(H_1\).

Use as initial cuts the component endpoints of \(H_1\) and the rectangle ends, **without** further star cuts. As in LogMesh §3 take both ends of the full preimage of each such coordinate, on either axis of each curve. Add both coordinates of these cuts to the hubs, including their radius \(100q\) neighborhoods. Retain \(H_1\) itself. There are at most \(10^4m^2\) pairs of consecutive cut positions, and at most \(10^4m^2\) initial marked intervals of total width at most \(10^7qm^2\). The count follows there with \(n_h=0\).

Use the two coordinate intervals of each consecutive pair of curve cuts. Their interiors are disjoint across the whole partition. An axis wholly inside \(H_1\), or one of length zero, already covers the paired contacts on that piece. In every remaining pair neither open interval meets \(H_1\). Process just these pairs as in §5. Contacts are represented on the curves with coordinate errors at most \(2q\), and **all** subsequent parameter cuts also have both coordinates marked with \(100q\) margins. Hence a contact missing the final marks belongs to one piece, with both actual tips and their representatives in its two open axes. This remains true for new cuts on flats.

## 5. Processing one pair

Keep an active closed parameter interval on the curve. Its axis displacements are the lengths still in play. We will either cover all its contacts cheaply or leave just two long gaps with explicitly chosen starts at both ends. A mark at a real coordinate always includes the adjoining integers. New marks from the inside of a piece can be clipped to the piece with rounding out to integer ends. At its endpoints the radius \(100q\) margin is retained. This convention prevents a large mark in a finished piece from consuming an end in the next one.

If either remaining length is at most \(10L\), mark the entire shorter axis with an extra \(100q\) at the ends and finish. All remaining contacts have then been covered. Otherwise run the following step from the left parameter end. Read both axes in increasing order from there. The identical step works from the right by reversing both. Distances from the working end below are nonnegative displacements.

**First advance.** Find the first represented contact r in this active interval at which **both** displacements are at least \(20s\). This is an actual rung represented by its adjusted pair, not a point inserted by interpolation. The list is finite. If it does not exist, the first \(21s\) on each axis cover all remaining contacts. Mark those intervals and finish. When r exists, every earlier contact is covered by these same two intervals. Write \(x_r,y_r\) for the **actual** displacements of its two tips. Each is at least \(20s-2q\).

**Large first advance.** If either represented displacement of r is at least L, cut at r. Mark the first \(21s\) on each axis of the finished portion, clipped to that portion, as well as the cut margins. The r contact is itself covered. Continue on the remainder. This step finishes a portion with sum of lengths at least L.

**Small first advance with a star.** Now both represented displacements of r are less than L. Test each axis, say the x axis, for a star at displacement
\[
                               x_r+5s\ \le x_*\le\ 2L .
\]
If there is one, the current end can be settled for **both** segments. Reserve the star as the x start and the actual y tip of r as the y start. Plan to extend the x hub from this end through \(x_r+100q\), so the jump from the y start lands in it. The star's destination is already in \(H_1\). This extension replaces the preliminary \(21s\) marks at this end. No prefix cut is made. Freeze this end and run the step from the other end until it too can be settled, or the entire remaining portion can be covered. If the star was on y, exchange the names in this rule. We use the **physical** r tip when extending a hub, also when reading from the right.

Reservations are provisional. Discard them if the remaining portion is covered outright. If instead both ends are settled, put in both planned extensions and stop. At this point the remaining lengths are each greater than \(10L\), since the short-axis rule is checked before every step. The reserved sites lie at most \(2L\) in from either end. They are separated from their own hubs by at least \(5s-100q-2\) on a star side and \(20s-102q-2\) on a rung side. There are no other marks inside these two gaps. Indeed all earlier additions were clipped to their finished portions except for the \(100q\) margins, and the open coordinate intervals contain no initial marks away from those margins. This gives two long gaps, each with two legal starts separated by more than s. No choices made elsewhere can cut them.

**Small first advance without a star.** Cut at the first parameter where the larger displacement reaches L, which exists by continuity. This finishes a portion with sum of lengths at least L, with no axis length greater than L. Mark the cut margins, the first \(21s\) on each finished axis, and the radius \(10s\) neighborhoods of both actual r tips, clipping as before. Every still unmarked contact on this portion comes after r. Both its actual coordinates are beyond the respective r tips by at least \(5s\), by monotonicity with error \(2q\). Both are at most \(L+2q\). In particular **neither of the enclosing coordinate ranges between these tips contains a star** on either rail. This uses the unsuccessful star test on both axes, even if a star has a partner far outside the rectangle.

Take the first and last remaining contacts on this portion. Use exactly the small-span or the two-rail cover of [LogMesh §4](LogMesh.md#4-pairs-sparse-on-both-sides) on this list. To check the hypotheses, the closed trims are star-free, off \(H_1\), and at least \(90q\) from the ends of the portion. Hence every jump touching a trim is real and goes to the opposite original rectangle axis. The bounding rung has a coarse crossing in the full J test. Both larger axes are in bins of width at most \(g/20\). The argument also works with both axes reversed by using their original orientations for the cover. Add the resulting at most \(11q+7\) intervals of radius at most \(60q\). They cover the remaining contacts and stay inside the portion. Continue on the remainder.

These rules terminate. Each nonfinal progress step uses at least L of the available sum of lengths, and each end can be frozen just once. If a step from the far end consumes a previously reserved site, either the entire pair is covered at termination or both ends would have to be settled with remaining lengths greater than \(10L\). The latter precludes that consumption because the earlier reservation was within \(2L\) of the frozen end. Thus no provisional choice is used unless it survives.

## 6. Simultaneous budget

There were at most \(10^4m^2\) initial pairs. Progress portions have disjoint open coordinate intervals and use at least L of total length each. Thus there are at most \(b/L\) progress steps. Per progress step there are at most \(100q\) new intervals of total width at most \(10^4 qs\), including the contact cover, endpoint margins and rounding. Each final treatment costs at most \(30L\) in width and at most twenty intervals. These inequalities use \(q\ge400,\ s=100mq\).

In the union of all marks there are at most \(10^6 q(m^2+b/L)\) components. Its width is at most
\[
                 10^7\big(m^2 L+ q s (m^2+b/L)\big).
\]
Use the two chosen pairs of starts in each final pair of long gaps. Any other remaining gap has every jump from it landing in the marked set. Otherwise, since both tips avoid \(H_1\), its represented pair would be in the interior of a unique remaining piece. All pieces outside the explicitly settled pairs have their contacts covered.

In every such other gap of length at least \(10s\) choose starts by the \(5q\) coverage of TwoRails §3, at distance \(2s\) from either end up to this error. Their alternative targets are marked. Absorb each shorter gap into the marks. This does not change any retained gap. All stubs and middles now have length at least s. The cost of short gaps and of stubs in ordinary covered pieces is at most \(10s\) per gap before absorption. Each settled pair of gaps costs at most \(9L\) in stubs. The total cost of hub widths and stubs is therefore at most
\[
       10^9\big(m^2 L+ q s (m^2+b/L)\big) < g.
\]
For the last inequality \(qs=100mq^2\le L\) and \(qsb/L=100m^2L\), so (2) applies. Since J has length at least g there is a retained gap. Section 3 now gives the contradiction.

This finishes the proof of (1). The only external ideas needed are identified in [the finite gap dependencies](DependencyMap.md#finite-quantitative-gaps). In particular this argument starts from a distance property on the original host. It does not need that property after removing a rail, a junction or an owner.

## 7. Consequences in a real bank

Put \(C=10^{12}\). For any \(m_0\ge (4C)^5T^2\) set
\[
         I_{m_0}=[m_0-2C m_0^{4/5}T^{2/5},\,m_0].
\]
Every true label cut reaching \(m_0\) in its proper maximum realizes a price in this band. Otherwise take the first b above \(m_0\) and use the lower endpoint of \(I_{m_0}\) as the proposed gap boundary. Since the bound in (1) is at most \(b/4\), we have \(b\le4m_0/3\). But \(C b^{4/5}T^{2/5}<2C m_0^{4/5}T^{2/5}\), a contradiction. In particular a nonempty cut menu has its first price at most \(C^5T^2\), directly by \(g=b\). The ordinary fixed pair still requires a lower witness for its gap estimate.

As in [LogMesh §8](LogMesh.md#8-a-common-test-at-many-scales), at \(m_0\le M/2\), M the overall proper maximum, the label graph of the band is connected. In fact put \(D_0=2C (M/2)^{4/5}T^{2/5}\). For \(M/4\ge(4C)^5T^2\) take the target list from \(M/2\) down to \(M/4\) in decrements of \(2D_0\). Each band has width at most \(D_0\), so they are disjoint. This gives at least
\[
                     (|L_{\rm labels}|-1)
                          \frac{M^{1/5}}{16C T^{2/5}}
\]
distinct ordered records consisting of an unordered pair of labels and a price. A record requires a genuine path. Separate records need not coexist.

For a dyadic-free physical X with an independent common exterior interval \([l,u]\) across any one prescribed cut, the same reflection at the least power at least \(2u\) gives
\[
       u\ge(4C)^5T^2,\quad u-l\ge 8C u^{4/5}T^{2/5}
                           \quad\Longrightarrow\quad M<8u .
\]
Indeed take \(m_0=D-l\) for that power D. Then \(u\le m_0<4u\), so the band is in \([D-u,D-l]\). Any actual price in it closes to D at that very pair. The conclusion is empty when the required width exceeds u. The earlier marking test with possibly different powers at different pairs and prices works verbatim with \(I_{m_0}\).

In applications with Mabel's guarded \(T=O_c(z+n^c)\), bounded z and \(b\ge n^\delta\), the conclusion is \(g=O_{\delta,\epsilon}(b^{4/5+\epsilon})\) for each fixed \(\epsilon>0\). Take c small after fixing the two exponents. On a two-contact minimum this is still an estimate about the original host. It does not allow a new metric bound in a strip after deleting the old contacts. At a subpolynomial price, control at every fixed positive power of n does not justify an arbitrary substitution into (1).

## 8. Audit and remaining question

The model checks in [check_power_mesh.py](check_power_mesh.py) examine the two-direction procedure with arbitrary long flats, small order errors and 985 consumptions of a provisional reservation. They supply tiny covers in the star-free cases. The proof that such a cover exists in X is TwoRails §4. For the coincidence bound in §3 the order comparison is among actual starts in the same bin, independent of the potentially remote landing sites. At no point is a formal curve step taken as an edge. These observations concern price coverage only. Even at constant T this proof permits a growing additive hole near a prescribed dyadic price.
