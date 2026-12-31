# Unbounded crossings in private fan resources require unbounded contact counts

31 December 2026 UTC. Use [the three-rail setup](three_rail_diameter.md). The width tested here is on the original terminal paths, with no assumption on how far apart the two marks can be in an arbitrary pair of tracks.

## 1. Statement

In a genuine simple 3-connected opening R marked at e and strictly below N let C be a simple logical circuit through e. Take three paths from different C sites to a common vertex v outside C, internally off C, meeting one another only at v. Use a fan of **minimum total logical length** among such choices with C,v fixed. Denote two arms by X,Y, oriented from C toward v. Any two disjoint crossings between their interiors off the fan and C, meeting the arms only at their chosen tips, can swap the suffixes if they invert the order. Indeed this gives another three-path fan with the same three anchors, so the sum of the two logical rail gaps is at most the combined logical lengths of the two crossings.

Consider n **different** connected open logical components off the whole fan and C. Assume

* all contacts of each are strictly internal sites of X or Y, and at most a fixed number k of such contacts occur per component;
* the components have selected contacts \(x_i\) on X and \(y_i\) on Y, different on each rail across components.

Restore the components with all their actual contact incidences and complete physical slots. Let \(p_i\) be the greatest price of any proper passage between any two of the contacts of component i, with no other contact visit. Write w for the maximum consecutive width of the terminal price set in the whole opening after omission of e. Let L bound all simple logical path lengths there and B all individual slot maxima. If for fixed \(\epsilon>0\)
\[
   n\to\infty,\quad w=o(n),\quad L\le n^{2-\epsilon},
                     \quad\log(2+B)=n^{o(1)},
\]
then for all but an arbitrarily small fraction of these components the numbers \(p_i\) are bounded by a fixed constant. No upper bound proportional to n is required on the lengths of the arms of the fan.


In particular there cannot be such a family at linear size in a diameter-denial parameter with the price in each resource tending uniformly to infinity. The condition is on **all** contacts, not merely the tips of the originally selected rungs.

## 2. Information available on any large resource

Suppose otherwise. Restrict to a positive fraction with \(p_i\to\infty\) uniformly, renaming n and slightly decreasing \(\epsilon\). On each use [the proper entrance count](proper_terminal_count.md#1-statement) with starting contact \(x_i\). There is a single other contact \(h_i\), on either X or Y, with \(\Omega_k(p_i)\) actual proper prices from \(x_i\). The open physical support is connected since each incidence slot with its outer pole dropped remains attached to its inner pole. There is no damage in the open part. This estimate does not say that the chosen prices furnish consecutive integers.

Also from \(x_i\) there is a **possibly different** choice of landing which supplies a consecutive run of diverging width. Indeed a whole slot of diverging maximum is present by [marked slot loss](marked_slot_loss.md) with at most k contacts marked. Otherwise the logical order and all prices would be bounded. To see the indicated placement, adjoining a new vertex adjacent to the contact sites, with no edges between contacts, makes the graph 2-connected. Any part behind an interior cut site still sees a contact by original 3-connectivity; deletion of a contact leaves the open interior connected. Use a cycle through the added vertex and the chosen slot, opening it and keeping a passage between consecutive contact visits through the slot. If necessary link \(x_i\) to the passage at an interior first hit and continue in the direction through the slot. Apply [fixed consecutive choices](cheap_consecutive_prices.md). All growth assertions here are uniform by taking any contrary sequence of one resource per example.

Every two contacts of i on X are at logical distance at most \(p_i\) on X, by replacing their connecting segment with any one proper passage. Otherwise this shortens the minimum fan. The same holds on Y. Rail distances in the next sections are logical.


## 3. All contact ranges are short in selected ranks

After deleting \(o(n)\) records a logical crossing from \(x_i\) to \(y_i\) can be fixed of length \(o(n)\) uniformly. Indeed a linear list having crossings of length \(\Omega(n)\) would give \(n^{2-o(1)}\) steps on one logical path by [the two-order traversal](almost_linear_rungs.md#1-statement). In the remaining list, rank displacement between the \(x_i\) and \(y_i\) orders is uniformly \(o(n)\), by the inversion inequality of §1. An inversion partner must be within \(o(n)\) X ranks, and there are at most twice this many.

Fix a resource i. Let a,b be its first and last contacts on X, supposed different. Use the subgraph consisting of i, all its contacts and **all** its incidence edges but no edges between contacts. The longest interval width between a and b here is at most w. Indeed any simple passage, even one visiting several contacts internally, can replace the interval on X while holding the third arm. The rest of X is outside \([a,b]\), and Y's open rail is completely unused. Close by the C arc through e and open at e to obtain an actual terminal path. All real choices outside the replaced portion are held fixed. The graph has at most k damaged logical sites. Thus [near-quadratic distance](nearly_quadratic_sparse_stars.md) gives a logical path of length \(o(n)\) from a to b inside the resource with contacts restored. A contrary sequence at distance \(\Omega(n)\) would have \(w=o(\operatorname{dist}(a,b))\), violate the required lower bound for L and meet the logarithmic hypothesis. The same argument applies on Y.

The short path could use opposite-rail contacts. We claim still that only \(o(n)\) selected X tips lie between a and b. If there are more, take a different index j with \(x_j\) in that interval, far from **every** visited contact on either axis, in the respective ranks. This is possible since there are at most k contacts and we need only avoid rank distance \(o(n)\) from each, larger than both the length of the short path and that of any of the fixed crossings together.


Read successive visits to contacts on the short path, classifying each as before or after \(x_j\) on X or \(y_j\) on Y. Their first and last classifications differ. A change on the same rail gives a proper passage shorter than the corresponding rail gap. A change on opposite rails gives an inversion against j, with combined rail gaps greater than the two logical crossing costs together. Both contradict minimality; in the second case the actual proper parts are disjoint since the resources are different. This proves the claim. It is uniform on both axes, also for nonsampled contacts between consecutive ranked tips. In particular the selected ranks that lie in a resource's hull are all within \(o(n)\) ranks of its chosen one on the corresponding rail.

## 4. Installing dense menus and discarding large resources

Suppose we keep K ordered pairs of resources in such a way that the two contact hulls of each pair, one on each axis and including both members, are disjoint from the respective hulls of all other pairs. We can use the dense menu of §2 on one designated member i of each pair independently.

* If \(h_i\) is on X, simply replace the part of X between \(x_i\) and \(h_i\) in the appropriate direction.
* If \(h_i\) is on Y, use the selected x,y crossing of the other member \(j\) to return to X, holding it at one price. Use the Y part between \(h_i\) and \(y_j\), of length zero if equal. This is an X detour between two distinct starts, even if its endpoints are encountered in the opposite order.

All these actions fit on one true terminal path using X, the third arm, and the C arc containing e minus that edge. No alignment between the **orders** of the two lists of pair hulls is needed. Either choice can instead use the alternative landing at i supplying a full run. In particular a bounded w would already contradict §3 by selecting two such resources. Thus we may assume w grows.


For every such list the designated members obey
\[
                            \sum_i\min(w,p_i)=O_k(w).            \tag{2}
\]
Indeed if the sum divided by w diverges, use one member as the run reserve. For the others take prices in a translated interval of width \(\min(w,p_i)\) with \(\gtrsim_k\min(w,p_i)\) entries by partitioning their range. For large n the difference gcd is bounded in terms of k only. Retain a common gcd carrying a constant fraction of the sum, translate down by minima and divide. The [uneven sumset estimate](uneven_sumsets.md) gives a progression of width \(\omega(w)\) and bounded step: the combined diameters dominate the indicated sum and the endpoint losses are \(O_k(w)\). The reserve fills the step, impossible. These are genuine sums of prices on the same contacts.

There can be only \(o(n)\) records with \(p_i>w\). Otherwise for any fixed K select \(2K\) of them in increasing X order separated by a fixed positive fraction of n in rank, depending on K. The rank alignment and the short rank hulls in §3 imply their Y order agrees and that **all** the corresponding hulls on each rail are disjoint for large n. Group consecutive pairs. Taking K arbitrarily large contradicts (2). We may therefore retain a list of linear size with \(p_i\le w\) throughout.

## 5. Pairable and separated positions

Call i pairable if there is some \(j\ne i\) in the retained list with
\[
       p_j\le p_i,\qquad
       |x_i-x_j|\le3p_i,\qquad |y_i-y_j|\le3p_i
\]
in logical coordinates. For every such i choose one witness j. The contact hulls of the pair lie in the two intervals of radius \(4p_i\) about the designated x and y coordinates. Keep pairable i greedily in decreasing \(p_i\) if these intervals are disjoint on **each** rail from all previously selected intervals.


The selected pairs meet the conditions of §4 and do not reuse any record. Thus the selected \(p_i\)'s sum to \(O_k(w)\). Every rejected pairable center lies within \(8p_i\) of a selected center on at least one rail, using the latter's \(p_i\). Both lists of designated tips are distinct, so the number of pairable records is \(O_k(w)=o(n)\).

Among nonpairable records, for any two indices i,j at least one of their gaps exceeds \(3\max(p_i,p_j)\). Thus their selected orders agree by the same inversion test. Moreover if i precedes j, every X contact of i is at or before \(x_j\), and every X contact of j is at or after \(x_i\). If the X gap is the large one, this follows from §2. Otherwise the Y gap is large. A contact of i strictly beyond \(x_j\) can cross to \(y_i\) by a proper passage of length at most \(p_i\), inverting j and contradicting the large Y gap. A contact of j strictly before \(x_i\) is excluded by the same logic. Interchange the rails for the two Y inequalities.

Thus taking every third nonpairable record gives disjoint ordered hulls on both rails. Group them in successive pairs. Formula (2) gives \(O_k(w)\) pairs since every designated maximum lies between one and w. This contradicts a remaining list of linear size, completing §1.

## Scope

The rank argument in §3 is where the opposite free arm matters. Distances were taken in a graph permitting **intermediate visits to its restored contacts**. They do not assert a short proper passage at a specified pair. This result does not handle a resource meeting the third arm or C internally, or an unlimited number of contacts in each resource.
