# Bounded steps are excluded at every actual last label

2 January 2027 UTC. One can re-use a short activated entrance of the last first-kind geodesic to test **arithmetic progressions**, including even steps, in an individual last menu. This strengthens the hypotheses propagated from [the turn-to-menu calculation](radial_time_menus.md) into a possible repetition. We must keep an actual last label fixed, just as for intervals.

## 1. True prices at one label

For any fixed positive integer g, on the inputs of [the near-linear result](radial_time_menus.md#1-statement-and-inputs), require its pieces in addition to satisfy the following test. There is a common \(k=n^{o(1)}\) such that for each piece at each true last label its menu through \(m_{\rm first}/100\) contains no progression
\[
                        l+d[0,k]_{\mathbb Z},\qquad 1\le d\le g . \tag{1}
\]
One may fix g arbitrarily large before using this result. In particular any prescribed finite list of bounded steps is permitted.

Consider the last first-kind rail P, of length \(m=m_{\rm first}\), and the actual Y of that state. All further supported steps keep Y. At each position j in its middle seven eighths we have an actual approach from a label of Y ending at \(P_j\), containing no other Y site, of prices including
\[
                               e+[0,g]_{\mathbb Z},
                               \qquad e+g\le W
\]
for \(W=n^{o(1)}\) uniform in j. Its open support before that end can be kept off P on one prescribed side beyond j. All sites off Y are within W in \(X-Y\) of \(P_j\). This follows by translating the [local entrance](angle_cluster.md#2-a-reserve-and-a-macroscopic-clean-interval). More explicitly take the middle of the construction \(20W_0\) positions behind j, where \(W_0\) is its chosen local cost at g. Use the \(2W_0\)-site activation and enter from Y there or via the preceding ordinary entrance and the active P alteration. Continue to j with no further old visits beyond it. The total price and displacement fit \(W=1000W_0\) after rounding. The physical network itself has bounded size and hence also fits after increasing \(W_0\). Enlarge W to cover \(|Y|+1\).

Use a final component with a true access from the original position \(P_t\) to its joint of cost \(u=o(m)\) as in [the actual label calculation](radial_extreme_support.md#6-iteration-and-price-guards). The position is in the middle third up to \(o(m)\), and one available direction for a long ordinary flank avoids that final open component. Indeed it has only one joint off Y, lies outside the earlier retained poles and any visit on P can only be on an end portion off that joint. Take the direction opposite such an end portion. Shorten the access at its last P hit, changing t by \(o(m)\) at most by geodesicity. If the joint itself lies on P take t there and use the trivial access. Thus the retained access misses the P flank except at its first site. Orient so the available flank lies before t.

Choose a power \(\Pi\in[m/16,m/8)\). If (1) is present set
\[
                       j=t-\Pi+u+l+10W
\]
with W integral. Since \(l\le m/100\), this is an eligible position, earlier by more than \(m/25\). Take the activated approach there from the side before j. In \(X-Y\) it misses the fixed access and the joint by the displacement bound. It cannot enter the open component before the joint from this flank. Join its actual initial label to the tested actual last label by a simple path in Y, of length \(f\le W\), trivial for equality. The fixed part of the resulting cycle, using the two minimal prices e,l, costs \((t-j)+u+l+e+f\). Its deficit is
\[
                       8W\le 10W-e-f\le10W .
\]
With \(k=\lceil 11W\rceil\), use the integer quotient by d in (1) and the remainder in the activated entrance. Both options are simultaneously available on this one physical cycle. Its simplicity follows from the flank and first-hit conditions and there being only one Y contact on each approach. This contradiction proves the stronger test.

In fact it suffices that a menu through the same cap have successive gaps at most g on a sublist spanning \(11W\). Use the largest increment from its first price not exceeding the required deficit, and pay the remainder at the entrance. In particular no such sublist exists. This last conclusion is convenient for varying bounded steps.

## 2. A signed consequence on a free terminal route

Suppose a genuine terminal price test at one true label has the last conclusion of §1, with price cap D and maximum prohibited span k. Retain a single terminal path L, and a set of pairwise compatible replacement positions. One choice at every position must give a simple terminal route at the same label of cost through D, changing its price by the sum of the corresponding individual increments. Let each individual price menu \(A_i\) have diameter at most M. At any integer \(t\ge1\) we have
\[
         \#\{i:t(A_i-A_i)\cap[1,g]\ne\varnothing\}
                       <k F(t,M),\qquad
           F(t,M)=\lceil20t\log_2(2+tM)\rceil .                 \tag{2}
\]
Indeed disjoint groups of F failures each give two actual sums at a positive difference through g by [the translate lemma](signed_halving.md#1-a-finite-integer-lemma). Use the smaller sum at each group and change one group at a time. The successive attainable prices have increments at most g for a total span at least k. This argument asks for one choice at every occurrence in each price, even if the signed witnesses in the hypotheses have repeated terms. If only the progression denial in (1) were available, grouping the positive differences by value would cost an extra factor g.

Here is a way to obtain a simultaneous price guard **without geodesicity**, retaining the price of the cuts. Suppose L has length m and \(m+k F(t,M)M\le D\). Consider windows of at most M consecutive edges on L with replacements of prices at most M, meeting no L site outside the window. Keep the actual terminal label and exclude all other endpoint contacts required by that test. At a failed window choose at most \(2t\) witness routes certifying failure. Its support includes all their vertices and the window. Take a maximal disjoint collection of such supports, maximizing by inclusion over **all choices** of witnesses. They are compatible in (2). Thus their union Z satisfies
\[
          |Z|\le (2t+1)(M+1)\,k F(t,M),\qquad
       Z\cap L\text{ lies in at most }kF(t,M)\text{ windows}.    \tag{3}
\]
On every remaining window, **all** permitted replacements missing Z obey the t-difference test. Otherwise a support disjoint from the collection could be appended. Neither an actual Z contact nor an unguarded excursion into Z is included in this conclusion. The selected witness routes are genuine paths. In particular the off-L sites of Z can be covered by \(2tkF(t,M)\) paths before deleting their possible overlaps, regardless of their total order.

For \(t,k=n^{o(1)}\), a terminal L of polynomial order \(m=D^{1-o(1)}\) with \(m\le D/2\), and \(M=\lfloor D^{1-\delta}\rfloor\) at fixed \(0<\delta<1\), this leaves an uninterrupted subpath of length \(D^{1-o(1)}\) and costs \(|Z|\le D^{1-\delta+o(1)}\) sites. Even on a shorter L it suffices that the support bound be \(o(m)\). This conclusion alone does not make Z a connected small puncture.

## 3. Passage to genuine rigid openings

For the one-color occurrence of [the ordinary extraction](radial_affordable_rigid.md#1-statement), the fixed inexpensive terminal exterior transfers the gap denial of §1 with its price cap reduced by that exterior cost. In the [two-color reduction](shared_rank_colors.md#2-a-single-ordinary-block-and-the-two-ending-colors), minimize the other blocks at their true prices. If the last block itself has two possible ending colors, use a price test with the same last incidence there. In its rigid skeleton each nonmarker link at that pole uses just one physical incidence there. Along a chosen terminal path the color is therefore fixed under interior replacements missing the two pole sites. In (3) we may use the interior of a consecutive bare subarc, without ever changing the final incidence. At a component of a slot used with fixed flanks the entire true price menu has the same color.

These transfers permit a new signed guard at a narrow child. To repeat the turn argument one would still need a sufficiently long physical rail and control of excursions touching the deleted support. No angular metric bound follows from (3).
