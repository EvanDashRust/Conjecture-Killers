# Exact reflection at the middle source

This removes short accesses to interval-rich successful folds from [the repeated-label alternative](two_path_targets.md). The local hit is finite. The density argument uses the earlier written ladder estimates and the damaged detour margin, including their dependencies. No comparison in the two-defect minimum is used.

## A finite hit with three approaches

Let \(a_1<a_2<a_3\) be edge coordinates on one physical simple path P. Let R be a power of two at least four. From each source suppose that all lengths in
\[
                    [R-(a_3-a_1),R]
\]
are available as simple arms to **either of two fixed actual labels** y,z on P. The choice of label may depend arbitrarily on the price and on the source. Require that neither label lie in the closed source interval, that arm interiors miss P, and that different records be private off P.

Then a simple cycle of length \(2R\) exists. Choose at each source the single length
\[
                         R-|a_i-a_2|.
\]
Two of the three arms end at the same label. For **each** possible equal pair the sum of the two discounts equals the distance between those two sources. Closing by that source interval is simple and costs exactly \(2R\). For a common single label two sources suffice, choosing the full price at one and discounting the other by the gap. The argument works on any physical tree with the three distances measured from the median, if the joining paths miss the labels and all other arm interiors.

## A private three-contact system

Take a finite simple dyadic-free graph and a simple path P longest between its two given ends, with \(m=|V(P)|\to\infty\). The comparisons below require the indicated graphs to have order below the [one-defect minimum](terminal_comparison.md). Take a label set Y on P with \(|Y|=o(m)\), and distinct sources a on P outside Y. Each record has the following structure.

* There is a connected physical graph B of order below N, with three distinct sockets \(u,v,w\) of degree at least two, all other sites of degree at least three. There is a fixed simple access of cost e from a to u, possibly trivial. The two real edges \(vy,wz\) lead to different \(y,z\in Y\). The access meets B only at u. Access and B miss P except at a. Distinct records are disjoint outside Y. If \(u=a\), require \(B-u\) connected.
* Write \(P_y,P_z\) for the complete price sets from u inside B to v or w, respectively, plus the corresponding one edge to the label. Put \(M=\max(P_y\cup P_z)\).

**Claim.** For any fixed \(\delta>0\) there is a fixed \(\epsilon>0\) such that only \(o(m)\) records can satisfy all three conditions
\[
 M\to\infty\text{ uniformly},\qquad
 e\le\epsilon M,\qquad
 [l,h]\subseteq P_y\cup P_z,\quad h-2l\ge\delta M.                \tag{1}
\]
Equivalently take any sequence of growing lower cutoffs on M. Only the records satisfying that cutoff and the other two tests are counted. In particular the access bound is a small fixed fraction, not an absolute bound. No ratio of the two individual label maxima is assumed.

### Scales, bins and real arm prices

Decrease \(\delta\) to at most \(1/2\). The translated interval \([l+e,h+e]\) has excess at least \(\delta M/2\) if \(\epsilon\le\delta/2\). Take R to be the largest power at most \(h+e\). Then
\[
       \delta M/2\le R\le 2M,\qquad
       [R-\rho R,R]\subseteq (e+P_y)\cup(e+P_z)                  \tag{2}
\]
for any sufficiently small fixed dyadic \(\rho\). Indeed \(R>(h+e)/2\), leaving at least \(\delta M/4\) below R. Call a label active if it offers some length in this last interval. At least one is active. Each active arm maximum b is in \([R/2,C_\delta R]\), eventually, and has span at least b by longestness. Thus its label is outside the whole source bin of width \(\rho R\). These bins are consecutive groups of sites, beginning at one end of P, with the usual final truncation. Take \(\rho\le 1/256\). Use bins of \(\rho R/4\) sites throughout the counts below, refining the source bin just described. These smaller bins will still be called source and target bins.

Two facts concerning each active choice, named y with other label z, will be useful.

1. The a,y passage menu has a unit change by [the spare theorem](spare_unit.md). The two other passages can be chosen with sum at least b and each of cost \(O_\delta(R)\). To see this take a maximum a,y passage. Reach its B part from w by first hit, avoiding u if \(u=a\), and append the edge from z. Such a path exists, since in the latter case \(B-u\) is connected. Its part inside B is no longer than a longest w,v path, by first taking a w,v path and stopping. That maximum is at most the sum of the two maxima to u, by approaching a longest w,v path from u and using either side. Now use the two sides of the chosen a,y passage. No route meets P internally, including the z,y route. This test does not require the same physical path to realize different alternatives.
2. The physical difference between the maximum and twice the minimum cost on an active arm is at least \(\kappa R\) for some fixed \(\kappa>0\). Indeed inside B the [damaged detour margin](damaged_margin.md) gives \(b_0\ge(2+\eta)d_0-K\) for the internal maximum and minimum, with absolute \(\eta>0,K\). Thus \(b_0-2d_0\ge\eta b_0/(2+\eta)-O(1)\). The lead and label edge together subtract \(e+1\) from this excess and \(b_0=b-e-1\). Use \(e\le 2\epsilon R/\delta\) and choose \(\epsilon\) sufficiently small in terms of \(\eta,\delta\), before taking the order limit. Reduce \(\rho\) further so \(\rho<\kappa/4\).

### The two incidence bounds

First, the number of occupied ordered **bin pairs** (source bin X, active target bin T) at scale R is
\[
                         O_\delta((m/R)\log(2R)).                 \tag{3}
\]
Use one orientation between any two bins and one record per resulting pair. To prevent a single record furnishing two edges, color the physical labels in two colors and keep a choice only when y has the first color and its other label the second. Some coloring retains at least a quarter of the chosen directed records. The simple graph at the bins now has private edge interiors and may use a common target in two edges. Every simple bin cycle lifts with independent price choices. Its bin turns have lengths at most \(\rho R\), including a zero turn at a repeated target. Only the two used incidences in each bin need to be joined. The other label of an arm is never traversed in its interior.

For q edges on this cycle the upper total exceeds twice the lower by at least \(q(\kappa-\rho)R\). The unit changes and [logarithmic amplification](logarithmic_amplification.md#physical-conclusion-with-arbitrary-sizes) give a full interval with total endpoint loss \(O_\delta(R\log(2R))\). The fixed leads and turns merely translate it. Thus \(q=O_\delta(\log(2R))\), or the interval would contain a dyadic. This gives (3) by a longest-path endpoint in each subgraph, restoring a factor two for orientations. There are \(O_\rho(m/R)\) bins since R is at most twice m.

Second, on any subset of s labels, the number of **distinct unordered pairs** carried within it by records of scale R is
\[
                             O_\delta(s\log^2(2R)).              \tag{4}
\]
Use one record each. Here form a simple graph on the actual labels, lifting through B between v and w with the two final edges. This passage **may use u even when it equals a**. No portion of P is required in this projection. Its maximum is \(O_\delta(R)\) by the detour triangle inequality above. It has a unit change. Group maxima by dyadic floor H. For H sufficiently large the same margin with the two extra edges gives excess \(\Omega(H)\), and the same amplification bounds the circumference at this H by \(O(\log(2H))\). The bounded remaining prices give \(O(s)\) edges by the [point projection](ui_scales.md#point-projection) with a bounded unit menu. Sum over H. A single record with widely separated arm maxima therefore causes no problem.

### Counting distinct incidences within source bins

Count the distinct triples
\[
                              (R,X,y)                            \tag{5}
\]
of scale, source bin and actual active label. We shall need two estimates.

* Over all scales the count is \(o(m)\).
* Restrict to records with **both** labels active, and with z outside the bin of y. Even with weight \(\log^2(2R)\) per triple, their total count is \(o(m)\).

We give the counting details to specify exactly where the weight can be paid.

For each distinct triple (5) fix a witnessing record, with the indicated restriction when proving the second assertion. Color all labels independently with two colors, and keep the triple if y has the first color and the other label z of that witness has the second. The expected retained weight is one quarter of the original for either weight. In the retained list **each record supplies at most one triple**, even if both labels were active in a single target bin. Choose one representative per \((R,y)\) from this list for the next count. Within each R the main pair a,y now has private tips. Use [the ladder count](r1.md#a-short-arm-extension-of-the-summable-bound) with main lower scale \(D=32\rho R\), so the bins are its small bins. Prices are bounded by a fixed multiple of D, the main price is at least D, and at least one other price is at least \(D/2\). The proof uses these inequalities and the unit change, with a constant upper multiple in place of two. The ratio of the upper bound to D is fixed, however small the original choice of \(\rho\). The middle-target check for one fixed-end path is in [the private-pair argument](two_path_targets.md#a-fixed-end-version-of-the-private-pair-count).

When z is outside both bins, the summable estimate at exponent six costs \(O_\delta(m/\log^6(2R))\) at that scale. This is summable even with the weight. For the second assertion these are all cases, since if both labels are active neither can be in the source bin.

For the unweighted assertion z may be inside either bin. Here it is important that a representative y chosen once per scale may **repeat across scales**. Use the [inside-bin proof](r1.md#targets-in-one-of-the-small-rail-bins) as follows.

* Discard representatives with their a within distance S of Y across all scales together, with S dyadic tending to infinity sufficiently slowly that \(S|Y|=o(m)\) and S less than the least D. The coloring ensures every a occurs at most once. Within each scale light main pairs have summable cost by the unit projection and heavy bin pairs number \(O(m/D)\) by reversal and the four-ear comparison. If z shares a bin with a or y, its passage to that near tip is short by path maximality, so its passage to the opposite tip costs at least \(D-D/128\).
* When z is near y, orient from y to a. Reassign heavy records to smallest available scales as in the cited overlay. The opposite tips a are private across scales and the individual y-site overlay costs \(O(|Y|)\) once plus the summable heavy-label counts. In particular two records reassigned to the same pair with the same y must have z on opposite sides of y, by comparing their two choices to the opposite tips.
* When z shares the bin of a, z is **inactive** by its span. Thus y alone offers the entire interval (2). Split the dyadic exponents of R into a fixed number of residue classes so that two different prices in a class satisfy \(R_{\rm small}\le\rho R_{\rm large}/4\). In one class, two representatives sharing y must have their sources at distance **greater** than \(\rho R_{\rm large}/4\). Otherwise take the smaller arm at its exact power and the larger at
\[
            R_{\rm large}-R_{\rm small}-|a_{\rm large}-a_{\rm small}|.
\]
This is available by (2). The common y misses the intervening source interval by the span of the larger arm. The resulting cycle has length \(R_{\rm large}\), impossible.
* Now orient from a to y and use bins of \(S/128\) sites for the fine source test. In a reassigned label the a sites all lie in one bin of width at most \(\rho R/4\) for **each** participant. Thus their opposite tips y are distinct by the preceding separation and the original within-scale choice. In the comparison of two labels in the overlay, all compared a sites are inside the later, larger source bin. Every compared **later** record has original R at least the scale corresponding to this bin. Hence it cannot share y with any of the earlier records in the comparison. The within-label and between-label reversal and four-ear tests thus use distinct opposite tips whenever required. In particular three sources in a single fine bin at one reassigned label would put the middle source's z strictly between the neighboring sources, contrary to their separation from Y. The interval overlay costs \(O(m/S)\) plus the summable label charges in each residue class. There is no factor counting all scales on \(m/S\).

To recover (5) from the counts of \((R,y)\), restore the other retained triples in the same coloring and for each R,T list the different y in order for each X. As in [the list argument](adjacent_weak.md#two-counts-for-the-long-side) the corresponding sources occur in strictly decreasing order. In any other X list at most one y can lie in the interval spanned by the first list after removing two extreme entries at each end. Otherwise these two entries and two suitable extreme entries give the alternating four-ear lengthening, with four distinct labels. Overlay these middle intervals. Trimming or splitting costs at most two partial old cells per insertion and all wholly consumed cells are deleted. This charges \(O(1)\) per list plus the number of distinct y for that R,T. Summing over T counts each \((R,y)\) just once. Equation (3) pays for the lists even with the weight. This proves the estimates for the retained list uniformly. Take expectations and restore the factor four to obtain both estimates for (5) on the original family.

### The final multiplicity step

Restrict first to records with a single active label. Two with the same triple (5) would give the single-label hit by (2). Thus they cost \(o(m)\).

For two active labels in the same target bin, each triple occurs at most twice. Otherwise in the middle of three occurrences compare the arm to its other label with the two outer arms to y, separately. One main price pays both bin gaps. Reversal would place the other label strictly on both sides of y. Hence these records also cost \(o(m)\).

The remaining records have two active labels in different bins. Within a fixed R,X at most two can carry any given unordered pair, by the median hit and (2). The number of different pairs there is at most (4) on the actual labels in that list, which all contribute weighted triples in the second bound of (5). Thus these last records too cost \(o(m)\).

## Application to the hanging components

Take the records of [the two-label reduction](two_path_targets.md). Expand all slots within W and from W to x and C. Retain x with just the incidences into this side. Fold **all** C ends here to a single new vertex r. Call the fold successful if it is simple with all incidences preserved and no dyadic cycle. This requires a test. A duplicate or a dyadic through r opens at distinct old labels to a physical power path allowing price two. Endpoints at the same old site cannot cause such a failure, by original simplicity and dyadic exclusion. No successful fold is being presumed.

For a successful fold the following facts hold in the actual expansion.

1. It is smaller than the physical body under consideration, since at least two different old labels are replaced by one vertex. Everything except x and r retains full degree. The degree at r is at least two. If it were at least three, prune x only if a leaf, leaving at most one bivalent and minimum degree at least two. This contradicts N. Likewise x has degree at most two. Thus there are exactly two exit edges at C, one each to the actual y,z. The inward ends v,w are distinct by simplicity of the fold.
2. If x has degree two here, put \(u=x\). Otherwise prune its sole lead and put u at its inward end. This costs one extra edge of access. The graph B before adjoining r is connected, since W is connected and slot interiors after deleting an exterior end stay connected to their inner base. For \(u=x\), also \(B-u\) is connected. If the pruned lead gave \(u=v\) or \(u=w\), that coincidence must be an original site of W, since interiors of different slots are private. The other logical sites of W would be separated by this site and the other label in the original skeleton. There are other sites since the patch is large. Thus u,v,w are distinct and have degree at least two in B. All others have degree at least three.
3. The trimmed successful fold F is a connected full pole with ports u,r. Both ports must be bivalent since a larger degree would contradict N. Its price menu is **exactly** \(P_y\cup P_z\) by the last edge at r. The maximum M tends to infinity since the two-label construction passes through a patch of growing circumference after leaving x. The access e in (1) can be the shortest realization on the given private link from a to x, plus the pruned edge if any. This access is not included in the pole menu.

Fix the maximizing-route parameters once. If every block of F has a decomposition controlled at these parameters, (1)'s interval condition holds for sufficiently large M with a **fixed** positive \(\delta\). Indeed the pole is a serial chain of nonbridge bodies with bivalent ports. An off-chain component would give a smaller one-defect comparison at its joint, pruning a leaf if needed. Neither end can lead off by a bridge, by its bivalence and the same test. Each successive interface is an edge or an identification. With k bodies and j connecting edges the actual price is the sum of their charged prices minus \(k-j\), with \(j\le k-1\). The [independent-price estimate](lowest_route.md#independent-prices-on-the-interior) gives excess at least \(\eta\) times the sum of the charged maxima less a fixed constant, and subtracting \(k-j\) increases that excess. Thus one can use \(\delta=\eta/2\) for large enough M.

Consequently any linear family of these hanging records retains a linear subfamily of at least one of the following kinds, after a subsequence.

* The original fold fails.
* It succeeds but the private access costs more than \(\epsilon M\).
* It succeeds and there is a **strictly smaller** full pole containing a route violation. Indeed if the trimmed F lacks the interval, some block has an uncontrolled decomposition. Use that block and descend to a lowest violating node. Its order is strictly below the current physical body order by the fold comparison. Even in this case F itself can have two defects, so it gives no immediate contradiction at N.

One can minimize the physical order of a violating body over all such bodies below N at the fixed parameters and eliminate the third case at that selection. The other cases and ordinary high linkage remain. Moreover this new minimization does **not** guarantee a growing sequence at those parameters. A single large host cannot supply that quantifier. The descent here decreases the order of an obstruction to route control, without claiming any decrease of N.

## Verification scope

Run `python -B check_median_reflection.py` for [the finite checks](check_median_reflection.py) and compare with [the receipt](check_median_reflection.txt). They exercise the discounts with adversarial label choices, the limitation with just two sources, and the distant-scale arithmetic. The ladder and interval dependencies remain written inputs, and this is not an unrestricted solution.
