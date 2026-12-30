# An occupied adjustable receiver must cost almost the span of a power crossing

30 December 2026 UTC. This is a price comparison on the actual stopping rail. The previous station tests use small endpoint prices or specially aligned discounts. Here the applicable price can be almost the whole crossing span, and no actual power is needed at the receiving label. The horizontal crossings in this statement have one common fixed power price.

## 1. Data and result

Use the [maximizing stopping rail](far_bare_returns.md#1-result-and-placement) A with parameter m and the permitted domain there. Fix \(\kappa>0\) small enough that the consecutive terminal width and the arbitrary simple path bill on nonbare slots off the protected ones are \(O(m^{1-\kappa})\). We use \(O(m)\) bare rail steps and have at most \(O(m^{1-\kappa})\) breaks into intact bare runs, counting the nonbare rail steps and protected steps. Take
\[
  U=m^{o(1)}\longrightarrow\infty,\qquad
  \log\log m=o((\log U)^{.01}),\qquad
  F=2^{(\log_2 U)^{.01}}.
\]
Integer rounding is harmless. Use labels H on or off the original rail, \(|H|\le m/U\). The wire starts and all the crossing tips are outside H.

Take a bank of internally off-rail proper crossings of one common price p, a fixed power of two, at distinct x,y pairs, with all tips distinct. Each crossing misses H. From x take a proper arm to a **fixed** receiver \(h\in H\) of this record. It avoids every rail site other than x and possibly h, and every label except h. Supports of different records, including all choices, are private apart from their H ends. The arm and crossing of the same record may overlap. No arm or crossing uses a protected slot or a forbidden outside contact. All choices use whole actual slots. Require the following at a common scale P.

* \(P\ge F^5\). Every record has arm maximum in \([P,CP]\) for fixed C. The arm menu has a unit change, at least \(P/C\) values, and maximum minus twice minimum at least \(P/C\). It covers every residue modulo \(2p\).
* The number of these arm occurrences usable on one simple path within the logical domain, with different receivers and two uses per receiver allowed, is \(O(m^{1-\kappa}/P)\). For this condition we need only paths formed by replacing disjoint subintervals of an unprotected section, including any nonbare steps, with **pairs** of these arms at a common receiver outside that section. The condition must hold also in a smaller section with receivers outside only the part being tested.
* Either the two tips lie in different pieces obtained by splitting at protected steps, or their **physical separation at true prices on the old rail** is at least \(P U\). Logical distance at least \(P U\) suffices. In addition \(P=O(m^{1-\kappa})\).

Then the bank has fewer than \(m/F\) records for large m. All counts use actual occurrences and not a requirement that an arm attain different prices on one traversal.

For example the price and path requirements hold for an arm consisting of an \(o(P)\) fixed approach followed by a genuine nonbare slot of maximum comparable to P. Use [the slot estimates](rigid_width_exit.md#2-a-bounded-number-of-real-splits), the [ordinary runs](terminal_runs.md) for the fixed modulus after removing any terminal leads, and the true slot bill. They also apply to a private [three-contact restoration](three_contact_bill.md) reached by such an approach, with one incidence at each of two distinct label sites. Fix one actual label and omit the other final edge. As in [the fixed-label test](extra_pole_prices.md#2-the-last-attachment-is-an-actual-small-boundary-piece) this gives the margin and cardinality. Pruning leaves at a cost of at most three edges and applying [the run theorem with a spare](spare_progressions.md) gives all residues. For the path requirement use the three-contact bill, charging the proper passages actually selected, under the compression and disjointness hypotheses of that result. A required near-field loss of \(O(1+|H|)\) largest restorations in this case is affordable separately by [three-contact stopping](three_contact_descent.md#5-application-to-sparse-label-restorations). These examples allow unbounded approach length if it is negligible relative to P.

## 2. One actual price for counting, all prices for variation

Set \(N=\lfloor m/U^{1/4}\rfloor\). Use the **whole** rail at actual scores between the bounded protected steps, cutting greedily at physical diameter N and skipping a step causing an overflow. This gives \(O(U^{1/4})\) sections. Indeed under the stopping hypotheses the total true price on the unprotected edges is \(O(m)\) by the bare count and the nonbare bill. Even a single skipped long step is paid by the same rule. The internal steps are realized at full price. Ends of omitted exceptional steps can be discarded at bounded cost. Work on these sections in §§2–3. No requirement on the number of full N intervals in the intact bare runs is made.

Consider the records whose arm receiver is on its own section. They number
\[
                          O(N\log^2(2m)).                     \tag{1}
\]
For each section sort the logical sites in order and bisect recursively down to singleton sites. Assign each record to the first node separating its start and its receiver. In any node put in its horizontal menu the ordinary lengths between its two extreme sites on the original rail augmented by all its assigned arms at the available prices. Such choices are simultaneous at a fixed depth, including between sections. Each uses only the node's sites and private arms inside its support. Even if two arms have the same receiver, each individual route is simple. All routes are capped by the section diameter, since they replace only unprotected parts of A, preserving the maximizing comparison. A node with any assigned arm has a unit step by using just that arm.

At a node with r records some exact price occurs on at least \(c_C r\) different arms, by the lower cardinality and common upper bound. It need not be a power. Use one such price across the node, and retain the more numerous orientation of the crossing from one side of the bisection to the other. Apply [linear two-rail counting](power_rail_count.md#1-statement-and-the-only-pair-test) with distinct origins on their own half and arbitrary repeats on the other. The equal prices make its pair test immediate, since the sum of the two within-rail gaps is strictly positive. A skipped step between the two halves is not needed on these paths. Every resulting path is an option in the menu, so the menu cardinality minus one is \(\gtrsim_C r\), using the unit step also at bounded r.

At any fixed depth the sum of these excess cardinalities is \(O(N)\). Otherwise, for a sufficiently large constant factor, [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) on the independent diameter-N menus of difference gcd one gives an interval much longer than the terminal width, which is \(o(N)\). The terminal price outside the nodes can stay fixed. Summing over depths proves (1), with one logarithm to spare.

## 3. Counting the remaining labels in this class

In each of the sections separately all remaining receivers are exterior to that section. Partition it greedily into bins of physical diameter at most \(P/(8C)\). The total number of such bins over all sections is \(O(U^{1/4}+m/P)\). For a given section, form the **simple** incidence graph of its bins and the exterior labels of the class. It has bounded degeneracy, independently of the number of coincidences at each label. Take one representative arm per pair. Any simple circuit gives a genuine physical cycle by bin turns and the single uses of exterior labels. The arm menus on it are independent. Each pays at least \(P/C\) in maximum minus twice minimum, before the horizontal costs, and a turn costs at most \(P/(8C)\). A cycle with more than a fixed number of arms gives positive excess after the two endpoint losses of \(O_C(P)\) in [the full-menu interpolation](rigid_width_exit.md#4-the-weighted-cap-on-all-other-incidences), hence a dyadic. Apply the same argument in every subgraph and take an endpoint of a longest simple path.

Discard pairs with multiplicity one. Their total record count is
\[
                       O(U^{1/4}(1+|H|)+m/P)=o(m/F).
\]
In the remaining graph of each section take a maximal matching. Each match has two arms at different starts in its bin to one common label. Substitute them together for the intervening path. This is a **single** simple path along that section since the matched bins and exterior labels differ, and all the arm interiors are private. By the path requirement there are \(O(m^{1-\kappa}/P)\) matches per section. Drop every record starting in a matched bin, costing \(O(U^{1/4} m^{1-\kappa})\) in total by the bound on bin diameter. The remaining records of the class now have their labels in one actual set \(H_P\), where
\[
                              |H_P|=O(U^{1/4}m^{1-\kappa}/P).
                                                                    \tag{2}
\]
Only \(H_P\) needs to be avoided on the horizontal routes that follow. Other old labels on the rail will not be used as endpoints. This localized bound, rather than a bound by \(|H|\), permits the larger test scale in §5.

## 4. Small bins and disjoint choices of turns

Assume \(m/F\) records originally. After the preceding losses take
\[
             B=\lceil 2^{(\log_2 U)^{.25}}\rceil,\qquad
             Z=\lceil 2^{(\log_2 U)^{.08}}\rceil,\qquad
             W=\lfloor P U^{1/2}\rfloor .
\]
Use the previous full-price sections, subdividing each at physical diameter W and skipping an edge causing overflow. This gives \(O(U^{1/4}+m/W)\) new pieces in total. Discard those meeting \(H_P\), costing \(O(W|H_P|)=o(m/F)\), and retain any shorter final pieces. The loss of physical price on the skipped edges causes no contact identification and all retained pieces are genuine physical intervals. The two ends of every surviving crossing lie on different W-pieces, provided their **physical distance on the original unprotected rail is at least \(P U\)**, or they are in different protected sections of the original rail.

Inside these pieces split into intact B-site bins, discarding incomplete bins, bins containing a nonbare step and the ends of protected steps. Use physical coordinates to make these cuts, so there are no more than \(O(m/B)\) full B-bins; after discarding bins touching a nonbare step all remaining sites are actual logical sites. The site loss in the cuts and at nonbare steps is
\[
                   O((m/W+U^{1/4}+m^{1-\kappa}) B+m^{1-\kappa})=o(m/F).
\]
A crossed nonbare edge of price above B is paid by its own physical length and the possible two adjacent bins. There are \(O(m^{1-\kappa})\) such edges and the total price is of the same order.

Pairs of B-bins with at most \(B/Z\) crossings cost \(O(m Z^{-.001})=o(m/F)\) by [power-link projection](SignedTripodSaving.md#statement), with the fixed common p and multiplicity parameter \(B/Z\). The logarithm condition follows since \(\log B=Z^{o(1)}\). On the other pairs select a maximal matching of B-bins. This gives \(\gtrsim m/(BF)\) disjoint pairs since each selected pair blocks at most \(2B\) records. In each such pair retain an orientation with at least half its records, so the arm tip lies in the first bin. Select seven crossings with their two coordinates in fixed classes modulo \(2p\) on their respective bins. There are enough since p is fixed. Designate one x as its marker, reserving the corresponding arm as the endpoint option. Color W-pieces independently red or blue and retain pairs with the first bin red and second blue, preserving a positive fraction. The blue intervals are mutually disjoint and off all the red pieces.

Use any five of the remaining crossings as in [the signed turn calculation](station_projection.md#4-larger-multiplicities-in-arbitrary-order). On the red bin we can stay straight or take the two-crossing detour for **any** pair through its own blue bin. The gains have absolute value \(O(B)\) and gcd exactly \(2p\). Indeed they are multiples of \(2p\) and the two adjacent gains minus the outer one on a monotone triple give \(2p\). Retain at least half the pairs with a common available sign \(\sigma\), positive or negative. All gains are still available.

## 5. A larger horizontal scale

There are \(\gtrsim m/(WB)\) red pieces each carrying at least \(W/B^2\) retained markers. Indeed the other pieces together carry \(O((m/W+U^{1/4})W/B^2)=o(m/(BF))\) markers, and there are at most W markers in any one piece. The argument permits short pieces.

In one such piece order its marker coordinates \(x_i\) along the physical path. For two endpoints with \(j-i\) sufficiently large compared with \(B^2\), the horizontal prices include
\[
                     x_j-x_i+\sigma\,2p\,a,\qquad
              C_1B^2\le a\le(j-i)/4,\quad a\in\mathbb Z,       \tag{3}
\]
for fixed \(C_1\). To see this reserve the first \(\lceil 10^5 C_2 B\rceil\) intervening bins for a seed, where \(C_2 B\) bounds the diameter of each normalized menu after multiplying by \(\sigma/(2p)\). Include zero in every menu. By uneven interpolation this seed gives an interval of length \(>2C_2B\), whose initial position has absolute value \(O(B^2)\). Add the remaining positive normalized gains or zero by overlap. This proves (3) even when the seeded interval starts negative. All these changes are simultaneous by disjointness of the red bins and of the blue bins. Neither endpoint's reserved bin contributes to a changed portion.

There is a dyadic subinterval of this piece's coordinate range, allowing padding by empty sites, of length \(2R\) with
\[
               P U^{1/8}\le 2R\le P U^{1/3},
\]
having at least \(R/(4B^2)\) markers and total variation from uniform less than \(1/1024\) across its \(2^{\lceil10\log_2 B\rceil}\) equal children. Use the entropy argument of [the two-turn proof](ordered_donor_turns.md#6-choosing-the-turns-without-a-price-regularity-assumption) with a covering interval of dyadic length between W and \(2W\). Its initial marker density is at least \(1/(2B^2)\), so total available entropy increase is \(O(\log B)\). At each tested subdivision, at least half the marker mass lies in parent cells of the indicated density. If all such cells have the stated discrepancy or larger, the conditional entropy increase at that step is bounded below by a positive constant. The number of disjoint steps is \(\gtrsim\log U/\log B\gg\log B\). The subdivision reaches only integer scales since all tested lengths are much larger than \(B^{10}\). This proves the claim.

With e the physical length of a child, place a child in the first quarter and its translate by \(R-\sigma\,2e\) within the same parent, both occupied. There are such choices since the empty fraction is less than \(1/1024\). For two respective markers \(i<j\),
\[
                   e\le\sigma(R-x_j+x_i)\le3e,\qquad
                              j-i\gtrsim R/B^2 .
\]
The second inequality uses the mass of whole intervening cells by the same discrepancy bound. Choose actual arm prices \(a_i,a_j\) at the two fixed H labels so that \(R-x_j+x_i-a_i-a_j\) is divisible by \(2p\), using all residues at either one of them. Their sum is \(O_C(P)=o(e)\) since \(e\gtrsim P U^{1/8}/B^{10}\). Hence
\[
                    \sigma(R-x_j+x_i-a_i-a_j)/(2p)
\]
is an integer in the range (3). Here p is fixed, \(e\gg B^2\), and \(e=o(R/B^2)\). We have obtained a real opening of power R between H labels, or a simple dyadic cycle if the labels agree.

All chosen openings use disjoint red pieces, distinct endpoint records, and different blue bins when they use the opposite rail. The labels in \(H_P\) occupy none of these pieces and no other H site is an open endpoint in this test. The actual power has \(O(\log m)\) possibilities. The fixed-power projection therefore bounds the number of such pieces by \(O(|H_P|\log m)\). But
\[
             m/(WB)\ \gg\ U^{1/4}m^{1-\kappa}\log m/P
\]
by \(U,B=m^{o(1)}\). This contradicts (2) and proves the assertion.

A common fixed p with arbitrary odd factors is also possible if the same crossings offer menus qualifying for [private menu projection](menu_projection.md#1-a-projection-for-private-link-menus) at the parameters of §4. For instance a menu of maximum at most B and with gcd a power of two suffices. All of these choices must have the same actual tips and preserve the privacy requirements. Use the menu projection for the light pairs and retain only p in the subsequent heavy test.

The essential separation assumption is at the larger price scale of the access, not just the scale of the short crossing. In particular the proof does not cover a genuinely expensive slot leading from a very local pair. Nor does it assign angular prices across terminals that change between options. In the simple-rung application one may group the actual arm maxima dyadically over \(O(\log m)\) classes, which changes the count by at most that factor, and take a slightly smaller fixed exponent in the choice of F if necessary.

The [finite controls](check_long_span_activation.py) and [receipt](check_long_span_activation.txt) exercise the common-price count, all orders in the five-crossing test at four prices, and the final residue choice for both signs of the adjustment. The asymptotic argument is not a formal verification.
