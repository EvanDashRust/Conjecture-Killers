# Localizing full returns by signed price counts on one scale

31 December 2026 UTC. Written estimate for an actual longest path. No bound on the total number of prices over the whole path is used. The decisive localization in the mixed case uses **two disjoint tracks**, with the intervening part of the original path put back. An arbitrary crossing of two distant windows need not have a price comparable to their individual widths.

## 1. Statement in physical coordinates

Let Q be a longest simple path for its two specified ends, inside some finite simple dyadic-free graph of order strictly below the one-defect order N. Write m for its length and K for the set of prescribed-end prices, counting ordinary lengths only. The graph for this measurement may have arbitrary low sites. Take an integer \(H\to\infty\) and require
\[
 \sup_t |4(K-K)\cap[t,t+H]|=o(H).                                \tag{1}
\]
The notation allows repetitions only for counting. This pays any fixed translate of a set of sums of at most four prices with each sign in a window of length \(O(H)\): first balance the coefficients by using a fixed member of K as needed, then pad by zero differences. In particular K itself is sparse in every such window. One can instead use any larger K containing a translate of the whole tested menu.

Use disjoint, internally consecutive bins of Q vertices of diameter at most H. Let \(\mathcal A\) be a list of N' source bins and \(\mathcal L\) a list of \(O(N')\) bins, including those source bins. Use designated starts x in the source bins, at most one assignment per site. We consider the following records.


1. A record can be a connected nonempty open component U off Q, with every contact incidence at Q present in the measurement. Its open sites have full degree counting those incidences. The assigned x is a contact. A proper turn stops at its two different Q sites and visits no other Q site. Require that from x to any different contact the maximum proper price is \(O(H)\), uniformly. The other contacts must belong to \(\mathcal L\). This includes the high-end reduction of §4 below.
2. It can instead be a single private ear with assigned tip x and other tip in \(\mathcal L\), with a menu of maximum \(p=O(H)\). It suffices to have one power price in this range including one and two **when the other tip is in a different bin**, or one changed price from a fixed bounded list, or at least two prices and cardinality at least \(\lambda p\) with \(\lambda>0\) fixed. Changed means different from the original span in Q. The power and bounded assertions only require the indicated price, with the actual other choices unrestricted.

Open supports of different resources are disjoint, and no edges are shared. A resource may be assigned in more than one bin but only **once per source bin**. The conclusion is
\[
                         \#\{\text{assignments}\}=o(N'H).         \tag{2}
\]
If using a full component several times within a bin, the same conclusion holds for the number of different sites there that could be assigned, subject to the same bounds. Indeed the subset of Q in a bin is longest in the system of those components with just their within-bin contacts. Its entire price set is in an interval of width H and lifts, so has size \(o(H)\). By [the tree count](tree_normalization.md#an-ordinary-terminal-count) any a components cover at most \(4a+o(H)\) different sites there. Use a maximal matching of sites to eligible components. All unmatched sites with an eligible assignment can see only matched components among their eligible choices. This gives the assertion, summing the uniform within-bin error.


## 2. Few destination bins

For two turns of different records with strictly interlacing ends \(a<b<c<d'\) and pairs \(a,c\) and \(b,d'\), write their separate savings as \(s_1,s_2\), and the joint saving with the middle reversed as \(s_{12}\). Then
\[
                           2(c-b)=s_1+s_2-s_{12}.                \tag{3}
\]
This applies to any simple reference whose end-to-end prices on these edits lift up to a common translation into K. It uses no price bound on the turns and no power hypothesis.

Order bins by Q. Project all available pairs of the form x to a contact in a **later** bin as directed edges between the bins. At a source bin A look at edges from strictly earlier bins ending strictly after A. If any, keep one with the earliest such ending bin B. Discard the possible one assignment in A sharing the resource of this edge. For every assignment in A having an option to a bin strictly later than B, use (3) against that one kept edge. The quantities twice the distance from x to that fixed tip are distinct across starts, and lie in a common interval of width \(2H\). This costs \(o(H)\) assignments by (1); discard them too. Do all these tests on the original lists.

No strict crossing of projected rightward edges remains, by considering the later of the two source bins. Hence their graph, counting a bin pair just once, has \(O(N')\) edges by the elementary noncrossing bound. Repeat after reflection for leftward edges. Include the diagonal pairs as well. Thus outside \(o(N'H)\) discarded assignments only \(O(N')\) different ordered bin pairs occur. This conclusion uses just the location of the contacts, not the short-price hypotheses.

If (2) fails, after those losses pass to a sequence of **one** source bin A per graph with a linear-in-H number of assignments and a bounded number of destination bins. Indeed the number of bins with more than C destinations is \(O(N'/C)\), each with at most \(H+1\) starts. Choose C large at the fixed failure density. We now work solely with the assignments in that one A, so resources are different and their open parts are private.


## 3. One remote power, dense menu or changed bounded price

First consider any list of distinct starts x in one bin A and other tips z in one fixed different bin B with private turns. Orient Q so A precedes B. Order the starts increasingly. Whenever the current z strictly exceeds the running minimum of preceding tips, use (3) with a record attaining that minimum. Twice that minimum minus twice the current x is strictly decreasing over all these uses, and lies in an interval of width \(4H\). Consequently these records number \(o(H)\). The remaining z form a weakly decreasing list.

For a power \(p_i=O(H)\) at each retained x, the single-turn savings \(z_i-x_i-p_i\) are now different. For equal savings, the difference of the powers in absolute value would equal the sum of the two actual coordinate gaps. Closing both turns along the gaps would give twice the larger power, at least four since the x gap is positive. This also works at a tied z. These savings are all in an interval of width \(O(H)\), so count \(o(H)\). The reversal and power arguments work also when the reference is not longest, using the actual reference coordinates and a common translation of all tested terminal prices. They apply in particular after a replacement in A when its length remains \(O(H)\).

For a bounded list of prices one fixed price suffices after a further fixed loss. The spans \(z_i-x_i\) are strictly decreasing, so the conclusion holds directly. For dense menus of maxima \(p_i=O(H)\), use the intervals \([z_i-x_i-p_i,z_i-x_i]\). Pick disjoint intervals greedily by decreasing length. Their total length is \(o(H)\), since the offered savings of those picked include at least \(\lambda p_i\) per interval and lie in one translated window of length \(O(H)\). Their threefold enlargements cover all the distinct integer spans. Thus there are \(o(H)\) records.



For ordinary private chords inside A use the [unit charge](power_ear_count.md#1-two-kinds-of-private-ears). More generally the two other private-ear alternatives of §1 inside A use [bounded changes](short_path_changes.md#1-bounded-changes-at-distinct-positions) and [dense menus](one_deletion_fan.md#2-two-counting-tools) on A itself. All tests have prescribed A-end prices at most H by substitution in Q. Thus (1) again suffices. No bound for arbitrary lone near-span power choices inside A without the full-component data is needed.

## 4. Allowing long powers with few large destinations

Here is a useful preliminary before the full-component argument. It need not be used when the short-price bounds in §1 hold initially. At the chosen A allow the assignments to have arbitrarily high maxima, provided the following three conditions hold.

* For a fixed \(C\ge2\), all **large destinations** of x, meaning contacts with an x-to-contact proper maximum above CH, belong to a set B of \(o(H)\) actual Q sites for this source bin. Assume the bounded list of destination **bins** from §2. This is a bound on bins containing any contact, not just those used as large endpoints.
* When the set of large destinations of an assignment consists of just z, there are other destinations besides z and x. In the notation of [terminal cap prefixes](terminal_cap_prefix.md#1-scope), take x as initial site, z as the sole high end and all remaining contacts as low. On a longest proper x,z passage the final part after leaving the x-to-low core, including any final slot, has length \(O(H)\).
* The component with these contacts as labels satisfies the physical hypotheses of that prefix estimate, with interior damage zero. A single high label already meets its merger requirement.

Then all but \(o(H)\) assignments of this bin can be required to have the bounded maxima of §1, with another fixed constant.


A large destination lies outside A by longestness. Any assignment having large destinations on both sides can be tested using a fixed first such occurrence to the right, against each later occurrence to the left. The intervening inner contacts are the two x sites, so (3) counts \(o(H)\). On the right-only assignments scan by x. Exclude every assignment whose largest large destination is strictly beyond the least large destination of all earlier assignments. As in §3, the overlaps give distinct values, lying in boundedly many intervals of length \(4H\), one per possible bin of that preceding least site. This costs \(o(H)\). In the remaining ordered list, the sets of large destinations are weakly decreasing in the strong sense that the minimum of an earlier nonempty set is at least the maximum of a later one. At most \(|B|\) sets can have more than one site, by charging a strict step in the ordered B list. Reflect on the other side. None of these reversal tests required the price itself to be short.

At a remaining assignment with just one large destination, the cap-prefix estimate gives \(\Omega(H)\) actual proper prices in \([1,C'H]\) if the largest x,z price exceeds \(C'H\), for a sufficiently large fixed \(C'\). Insert those individually in Q to contradict (1). This proves the claimed reduction. All other pair prices of each selected component are at most twice the x-based maximum by reaching a longest proper turn at a first interior hit from x. In particular this reduction covers powers of arbitrarily high original height.

## 5. When a powered pair reaches outside A

Work now with the short-price hypotheses of §1. In each full U the contact set has at least two members by the one-defect test after pruning a possible leaf, and some two contacts are joined through U at a power price including two by [the full-component fold](linear_terminal_unbounded.md#2-keep-the-assigned-foot-and-every-powered-tip). Choose a powered pair with an end outside A if possible. Assume linearly many assignments allow this choice. If x itself is on the chosen pair use §3. Otherwise call its contacts y,z. Every pair has an available proper price at most \(O(H)\), including the chosen power by the first-hit bound.


If y and z are on different sides of A, the two-direction test of §4, now regardless of prices, counts \(o(H)\). If both are on the right, write \(y<z\). Scan in increasing x. Whenever z exceeds the least earlier y, charge (3) for that earlier x,y turn and the current x,z turn. Twice the minimum y minus twice x is strictly decreasing and is in one of boundedly many windows of length \(4H\). The remaining \([y,z]\) have disjoint interiors by the scan. At most boundedly many span two different destination bins. In a single bin the powers give strictly positive savings against those spans by dyadic avoidance. Each such saving can be added independently, even at a shared boundary contact, and their total is at most H in one bin by longestness. This counts only \(o(H)\) records there. Reflect if both are on the left.

We are left with y in A, z in one other bin, which we may take on the right. For each record attach x by a path in the open component to the first interior hit of its powered y,z passage. The power has an interior site since this was a full open component. We get an actual tripod with leaves x,y,z, with the specified y,z power. Its three turns are all proper, so all prices are still \(O(H)\). By the running-minimum scan of §3 on x,z discard \(o(H)\) starts to assume that z is weakly decreasing in increasing x.

## 6. Ordered block calculation for the mixed tripods

We first treat \(x<y\) on a linear sublist. We will use the following injectivity. On any records with y weakly increasing and z weakly decreasing, the y,z single-turn savings are distinct. Indeed equality would give the forbidden power comparison of §3. If both tip sites coincide this would close a dyadic at twice the common power, since every y,z passage has length at least two. Thus such a sublist has size \(o(H)\), all savings lying in a single interval of length \(O(H)\). The same count holds within a list where y alone is fixed or z alone is fixed, sorting the other coordinates.


Form a greedy cover of the intervals \([x,y]\). Use the first x as first pivot. After a pivot with right endpoint b, if there are intervals starting at or before b and extending strictly beyond b, choose as next pivot one of them with greatest right endpoint. Otherwise start anew at the first remaining start after b, if any. Write \([a_i,b_i]\) and \(c_i\) for the intervals and z tips of these pivots in order. Both \(a_i,b_i\) increase strictly and
\[
                                 a_{i+2}>b_i .
\]
Indeed every start up to \(b_i\) had its reach covered by \(b_{i+1}\), and to advance beyond that endpoint a later pivot must start farther. By the injectivity just proved the number of pivots is \(o(H)\).

Assign nonpivots to their last preceding pivot in x order. Then \(a_i<x\le b_i\), and \(y\le b_{i+1}\) if \(y>b_i\). Discard possible \(x=b_i\) at cost one per pivot.

**Protruding y.** Consider \(a_i<x<b_i<y\) in block i. The two local turns \(a_i,b_i\) and x,y have strict reversal. On the subinterval \([a_i,b_{i+1}]\), the three prices of the individual and joint substitutions supply by (3) all the different values \(2(b_i-x)\) for these records in a fixed signed sumset of the local prices. Include zero by using the unchanged traversal too.

Group block indices modulo four. Within a class these enlarged intervals are pairwise disjoint. All the relevant single and joint substitutions in different intervals can be taken together with fixed gaps in A. Thus the sums of one indicated overlap quantity per interval, or zero, all belong to \(2(K-K)\). In detail concatenate the first substitutions, the second substitutions, the joint ones and the unchanged path separately. The latter expression cancels the common translation. The sum of the overlap quantities is at most \(2H\), by disjointness. Ordinary integer addition gives at least one more value than the total number of these records in the class. Hence (1) discards \(o(H)\) such records.


**Internal y.** Take the remaining records in blocks of one parity. Their pivot intervals are disjoint. In each retained block remove the records with \(y=b_i\), or \(z=c_i\), or z equal to the pivot target of the **next retained block**, if any. In each of these three families the total loss is \(o(H)\). Within a block one coordinate y or z is fixed and the other can be sorted in the proper direction. Across blocks the ranges of y are disjoint in order and the z ranges weakly decrease. Thus the one-turn injectivity applies to each whole family. We still retain the pivot itself for the following layout.

Now every helper in block i has
\[
                         a_i<x<y<b_i,\qquad z<c_i.
\]
The z ranges of distinct blocks, **including pivots**, are disjoint in reverse order. On A use increasing coordinates. On the right-hand bin B orient from the right toward the left. In each block with helpers we can provide two disjoint through paths from the two initial sites of these ranges to the two final ones, with exchanged pairing.

* Use the pivot y,z turn from \(c_i\) to \(b_i\), consuming just those endpoints on the rails.
* Use all the helpers as the input of [the mixed power tripod theorem](mixed_power_tripods.md#1-statement), on the X range strictly before \(b_i\) starting at \(a_i\), and the Z range strictly after \(c_i\) in its orientation. Prescribe the first X and last Z ends. All hypotheses hold: x are distinct, the powered y,z pairs are real and supported in private tripods, and all helper tips avoid the pivot's two used contacts. The X and Z subranges may be trimmed at genuine sites, with straight extensions toward the prescribed ends if necessary. The theorem gives at least a fixed positive multiple of the number of helpers as distinct prices on this path. They give that many different **totals** on the two paths.

All selected blocks concatenate in order on the two rails. Use both through paths between consecutive blocks and join the last two outputs by the old middle portion of Q. Extend the first pair of inputs to the original ends by Q.


This is a genuine simple path regardless of the number of exchanges. Relative to Q only the two bin ranges were changed, so every resulting price is at least \(m-2H\) by nonnegativity and at most m by longestness. The local through totals add independently. By (1) their summed excess cardinality is \(o(H)\), and the number of blocks was already \(o(H)\). This accounts for all the helpers.

For \(y<x\) reverse the scan orders on **both** bins from the start of §6. Now x is scanned decreasing on A, z is weakly increasing in the original coordinates, y is beyond x in the new A orientation. The monotone injectivity reverses both inequalities; the interlacing calculations on the first bin are unchanged by reflection. The same blocks now give through paths in the reverse direction on both bins; read them backwards and order the blocks reversely to perform the same terminal construction. This proves that all mixed cases cost \(o(H)\).

## 7. All powered pairs local, other contacts still restored

It remains that every powered pair of a selected component has both ends in A, although the component may also have contacts in other bins. Use [the ordinary power-hull argument §§2–6](linear_terminal_unbounded.md#2-keep-the-assigned-foot-and-every-powered-tip) on A in the following form.

* Keep the assigned site and all powered tips in forming the hull of a record; they are in A. All retained individual savings are measured against Q as before. With \(q_A\) the cardinality of the A-end price menu using the selected components with their contacts in A, \(q_A=o(H)\) since all choices lift and have maximum at most H by substitution. Thus the [wide-record proof](linear_terminal_unbounded.md#3-a-cut-and-a-divisor-for-the-wide-records) gives \(O(q_A)\) records. Its tests use only the retained tips inside each hull.
* For the narrow construction use **every** contact outside A as an exterior label, just as in [the prescribed-entrance proof](proper_terminal_count.md#3-the-last-class). A duplicate or new dyadic in its restricted fold would open to a power involving an exterior contact, impossible by hull choice. The same argument applies to contacts in A outside the hull as there. No exterior contact is used as an interior site of a physical terminal choice.


* Consequently the [disjoint replacements and thinning](linear_terminal_unbounded.md#6-charging-all-the-new-arms-on-one-genuine-path) give one real replacement of A, of length at most H, with a linear-in-H number of separate powered offers if the narrow records had linear size. They have distinct internal stations of the replacement. Offers returning to this replaced A still have the unit step and positive relative diameter of that proof. The same nonmaximal ear calculation in its §6 charges them to \(O(q_A)\).
* Each remaining powered offer ends at one original Q contact outside A. Its power is \(O(H)\): follow the replacement inside its particular component from the old left hull endpoint to this station, and then use the offer. It reaches that different old contact in a proper passage, with no earlier Q visit after the indicated endpoint. Indeed the replacement lies in the open component between the two old extreme endpoints, the offer has no intermediate old contact, and the two parts meet just at the station. This price is bounded by the original proper-pair bound, regardless of the size of an arbitrary path inside the open component. Apply §3 on the new path using its actual coordinates and each of the boundedly many possible remote bins. All tested prices still belong to K, by the same physical privacy; the reference path itself need not be longest. This accounts for only \(o(H)\) such offers.

This proves (2). Conditions about low heights and availability of short prices are external to the proof: the bins in \(\mathcal L\) can be anywhere on Q. No estimate of size \(o(H)\) for K on its entire support was assumed or concluded.


The [mixed-tripod checks](check_short_price_localization.py) and [receipt](check_short_price_localization.txt) exercise greedy pivot selection, 14,607 protruding reversals, and 5,497 swaps in 2,323 simultaneous path layouts. The inputs are geometric controls, not asserted to be dyadic-free full graphs. These checks do not certify the long-price or asymptotic arguments.
