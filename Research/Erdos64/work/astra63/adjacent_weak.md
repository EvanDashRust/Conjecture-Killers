# Adjacent weak pieces, with no comparison of their sizes

This addresses the different-label and unequal-price exception in [short exterior connections](short_exterior_connections.md) for contacts close on the actual packing. It uses [the physical interval proof](physical_intervals.md), [the log-free count](r1.md#log-free-joint-count-including-unequal-prices) with [its polynomial version](low_density.md#polynomial-variant-of-the-same-scale-conclusion), and their stated dependencies. It is a written asymptotic result.

## Statement

Let \(X\subseteq H\) be finite simple dyadic-free, H finite simple 3-connected, and \(|X|\le N\) for the [one-defect minimum](terminal_comparison.md). Maximize the total order m of a packing A of at most h vertex-disjoint paths. Assume \(m\to\infty,\ h=o(m)\). Use a set C of \(o(m)\) sites. Take the weak records of [the spacer comparison](folded_spacers.md) with the following properties.

* Their entries x are distinct sites of \(A-C\). Each connected body U is off A and C, with all H incidences retained. It has just three outside neighbors x,y,z, with one or two edges at x and one each at \(y,z\in C\cap A\), with distinct inward ends. The supports \(U\cup\{x\}\) are pairwise disjoint. Folding y and z to one fresh site in the record leaves it dyadic-free.
* With one entry edge put \(e=1\) and take W to be U, with entry socket the inward neighbor of x. With two put \(e=0\) and include x in W with its two entry edges, taking x as the socket. Require the entry socket distinct from the two label sockets. The minimum, over records, of the maximum simple path length in U tends to infinity.

Take disjoint pairs with their x sites on one physical path of A per pair. Require their intervening packing segments to be vertex-disjoint, to miss C, and to have lengths l satisfying
\[
                             l+e_1+e_2\le3.                    \tag{1}
\]
Then the number of pairs is \(o(m)\). In particular there are \(o(m)\) neighboring pairs of such entries along the packed paths, even counting adjacent pairs sharing one entry, by taking a matching. Labels of different pieces can agree, differ or overlap in one site.

There is no assumption that the bodies have comparable sizes or that the source intervals have an independent change in advance. The conclusion does not by itself bound entries separated by four or more edges, or the cost of reaching a weak piece from the packing.

## Two counts for the long side

Use any such records with one chosen target y each. Let D be the dyadic floor of the maximum B of their x-to-y arms through W with the true lead and exit. Write \(L=\log_2(2D)\), and \(M\) for the maximum simple path length inside the body U. W is 2-connected, \(B\gtrsim\sqrt M\), and each of the x-to-y and x-to-z maxima is at least half the circumference of W. Indeed these are the [three-contact checks](short_exterior_connections.md#proof) using the full stars, the vine bound and disjoint approaches to a cycle. Thus D tends uniformly to infinity and the x-to-z formal span is \(\gtrsim\sqrt D\), using \(B\le2M+O(1)\). Bins at D always mean \(D/128\) consecutive sites of each packed path, with the usual final truncation. Call the x and y bins S and T. They are different.

We need these two consequences, summing over D.

1. If the number of records per given \(D,y\) is \(O(L^j)\) for any fixed j, the total number is \(o(m)\).
2. Even allowing unlimited repeats, the total number of **different** \((D,S,T,y)\) is \(o(m)\).

For the first, randomly separate the y and z sites by a single coloring across scales, retaining a constant fraction. Split each D into \(O(L^j)\) classes with private y. Each x is private globally. In one class the chosen long arm is the main price in \([D,2D)\), with a [unit menu](spare_unit.md). The two other passages have sum at least B and each costs at most \(3B+1\), by approaching a longest x,y passage from z along a cycle through the two label sockets on the arc avoiding the entry socket and stopping at the first hit. This uses the alternatives separately, as in [the short-arm count](r1.md#a-short-arm-extension-of-the-summable-bound).

For precision, apply the [scale accounting](low_density.md#polynomial-variant-of-the-same-scale-conclusion) with the grouping index equal to D itself. Outside both bins the per-class charge is \(O(mD^{-10^{-5}})\). Light pairs cost \(O(mD^{-2/9}L^{14/3})\). The heavy bin pairs number \(O(m/D)\) per class by noncrossing. When z is in S, use the fine-bin bound \(O(m/\sqrt D)\) in the class, since its span from x is \(\gtrsim\sqrt D\). All of these sum to \(o(m)\). When z is in T, use the [single global overlay](r1.md#targets-in-one-of-the-small-rail-bins) on individual y sites over **all** remaining classes and scales, counting heavy labels in the already summed bill. Its additional charge is \(O(|C|)\) just once. In particular this is not a separate \(O(|C|)\) term for each D. The argument does not require D to be the price of an opening. Its uses are the private assigned labels in each class, the price and separation bounds just checked and summability.

For the second count first take just one representative for each \(D,y\) and use the first count. The number of ordered bin pairs at D is \(O(mL/D)\) by [the three-socket estimate](physical_intervals.md#three-sockets), thus summable with vanishing normalized tail. For a fixed D,T and each different S take one record for each y occurring there. Put the list in y order. Its x sites are strictly decreasing in formal order by the [reversal test](fan_scales.md#separating-close-tips). Indeed the two within-bin gaps together are less than either large price.

Here are the details of the overlap charge for these lists. Charge the first two and last two entries of each list to its bin pair, all if shorter. Use the interval of y positions spanned by the remaining middle. In **any** other list at this D,T at most one y can lie in that interval. Otherwise use two there and two of the charged extreme entries of the first list. Choose the first two or last two so that the four groups (two in T and one in each source bin) alternate between lists in cyclic order. If the bins occur as T, first source, second source cyclically, take the first two, and in the reverse order take the last two. Each pair has opposite endpoint orders. The [four-ear replacement](gap_leaf.md#a-leaf-of-a-noncrossing-dissection) drops four gaps of total length at most \(4D/128\) and inserts four long arms of total at least \(4D\), contradicting optimality of the formal concatenation. All eight tips are distinct.

Overlay those middle intervals in any order as in [the interval charge](fan_scales.md#interval-overlay). Keep a partition of the covered positions into disjoint intervals belonging to previous lists. At most two old intervals are partially covered at each insertion, and every wholly covered interval is deleted. There are at most three new intervals per insertion including trims or splits. Each old interval touched can pay at most one new middle entry at a previously covered position by the preceding bound. Every previously uncovered entry is charged just once to that particular y. The total count is \(O(\#\text{lists}+\#\text{distinct }y)\). Sum first over the disjoint T at a fixed D and then over D. This proves the second count.

## Using the opening at its actual price

Suppose a positive multiple of m pairs satisfy (1). Designate the larger record of each pair as long, comparing the two values of M. In the [spacer comparison](folded_spacers.md#physical-reading-for-private-records), the two folded poles force an actual opening of power price Q between **different** labels, one from each record, using the physical intervening path. The order test has slack from the many unused sites of A. Openings have disjoint interiors outside C. At each Q their graph on C is simple and dyadic-free since a parallel pair or projected dyadic lifts. Orient with bounded outdegree (the projection is smaller than N, hence 2-degenerate). Retain a constant fraction with distinct tails at that Q.

Call the actual opening labels y on the long side and w on the small side. As in [short exterior connections](short_exterior_connections.md#proof), we can first discard the pairs with
\[
                   M_{\rm small}\ge(\log_2(2+M_{\rm large}))^F
\]
for a fixed integer \(F>2\cdot10^5\). Here are the hypotheses and summation explicitly, to avoid requiring any global sparse-damage hypothesis on X. At bounded Q we have only \(O(|C|)\) pairs per price, so take Q tending uniformly to infinity by a diagonal cutoff. Choose the W that supplied the oriented tail at Q. Since \(Q\le4M_{\rm large}+O(1)\), this W has circumference at least a constant times \((\log Q)^{F/2}\). Both its main price and the span to the other label are at least this large up to constants. Apply the proof of count 1 with private labels at Q, grouping its arms by actual dyadic price scale \(D'\gtrsim(\log Q)^{F/2}\). The outer and light bounds sum geometrically to \(O(m(\log Q)^{-10^{-5} F/2})\) per Q. For z in the source bin use the [fine-bin overlay across these scales](r1.md#targets-in-one-of-the-small-rail-bins) with common fine size a small dyadic multiple of \((\log Q)^{F/2}\), costing \(O(m(\log Q)^{-F/2})\). Sum both over dyadic Q. For z in the target bin again pay one global \(O(|C|)\) plus the summable heavy-label counts. This gives \(o(m)\). All three-neighbor and minimum-degree inputs here are local to the bodies by their full H stars.

For the surviving pairs use D for the long x-to-y maximum as above, irrespective of the other label. Because \(M_{\rm large}=O(D^2)\), the entire short arm from its entry b to w has maximum at most \(L^K\) for some fixed K. This includes its possible lead and its final label edge. It has a unit change by the spare lemma. Also \(Q\le 2D+3+L^K\), so only \(O(L)\) possible Q occur at D. If the tail of the orientation was y, we have \(O(L)\) records per \(D,y\), costing \(o(m)\) by count 1. Thus on a positive fraction the tail is w. At D there are then \(O(L)\) occurrences per w.

## Keeping the adjustment away from the return

Discard long sources within three sites of a source bin end at each D, costing \(O(m/D)\) per D. For the rest b is in S with x. For fixed D,S,T, list the records by x. The y's are weakly decreasing by reversal. The number of constant runs over all lists is \(o(m)\) by count 2.

If \(w\in T\), this record must be at one end of its constant run. Indeed otherwise the neighboring long sources on either side of x have the same target y and also straddle b, by disjointness of the source intervals. Compare the short arm b,w separately to each of these two long arms. Its endpoints are distinct from theirs because \(w\ne y\). Either long price alone pays both within-bin gaps. The earlier source forces \(y>w\) in the T order and the later forces \(y<w\), impossible. Thus discarding all these records costs only \(o(m)\).

The remaining long arms have a short ear b,w at distance at most three from the source and **outside T at its other tip**. For each D thin by a factor \(O(L)\) to make w distinct. All b's are distinct and outside C. The two arm systems are private off A. The long W has the required embedded losses, circumference and true price menu. [Physical intervals](physical_intervals.md) with \(J=4\) gives \(O(m/L^4)\) records in each thinned system. Restoring multiplicity costs \(O(m/L^3)\) per D, summing to \(o(m)\). This final contradiction proves the claim.

[Local checks](check_physical_intervals.py) · [receipt](check_physical_intervals.txt). The calculations only check finite routing and counting steps. No Lean verification or exclusion of a general finite minimum is claimed.
