# Choosing private intervals for the two prices at a moving endpoint

31 December 2026 UTC. This is a coupling reduction for the **exact alternative** of [simultaneous changes](simultaneous_changes.md#2-physical-setup). Coordinates in a bin refer to successive ordinary cycle vertices. The comparison made here is always on two actual states in the same outside pairing. A state need not have the starting pairing.

## 1. Data and conclusion

Take the final cycle C and disjoint unprotected bins on it, each an interval of at most B sites in one cyclic direction. Take \(g=e/\gcd(e,4)\ge11\) for the divisor e of the exact alternative. Assume \(20B\le\min(V,n^{1-\beta/20})\) using its notation. At most four closed arcs will be needed in a test.

Each record has two sites \(x<z\) in a source bin I and one site y in a different target bin J. All these sites are distinct over the records. There are true proper paths to y from either x or z of price zero modulo g, and a proper x,z path. Require
\[
                                 z-x\not\equiv0\bmod g .
\]
The paths cost at most B, have no internal cycle visit, use no cycle edge and avoid all protected vertices. Across records the open supports are disjoint. Different paths in one record need not be compatible. In fact the x,z path has price \(z-x\bmod e\), by substituting it in the source bin.

If there are k bins and t records, we can select at least \(t/8-O(k^2)\) of them with **all closed intervals \([x,z]\) mutually disjoint and missing every selected y**. Thus it suffices to control records in this disjoint version up to an absolute factor and a quadratic additive term.

## 2. Inside one bin pair

Use a bipartition of bins retaining a quarter of the records with the designated source class and the opposite target class, by averaging. Within one ordered bin pair the following restrictions hold.

* There is **no nested pair** of source intervals. For an outer and inner pair, choose the endpoint of the outer interval placing it relative to the whole inner interval in the same order as the two y sites. Then either tip of the inner record works in a two-rung change. Both choices give one circuit by interlacing in the cyclic order, with the two starts of the whole bins joined and the two finishes joined. But changing the inner endpoint changes the total price modulo g by plus or minus the inner interval length, a contradiction. This argument also shows that disjoint source intervals have their y sites in reverse order.
* For strictly interlacing source intervals, twice the length of their overlap vanishes modulo e. Use just their x,z paths in a reversal inside the source bin. Relative to the original arc the change is twice the overlap modulo e. Both are simple traversals between the two ends of that bin. This observation works also for different target bins.
* No three intervals cross pairwise. In order \(x_1<x_2<x_3<z_1<z_2<z_3\) we would have
\[
      2(z_2-x_2)=2(z_2-x_3)+2(z_1-x_2)-2(z_1-x_3)
                                      \equiv0\bmod e,
\]
contradicting the condition modulo g.

Consequently the source intervals within one bin pair have overlap depth at most two. Split into two disjoint families by greedy coloring in left-end order and retain the larger family. In this step a site cannot be a shared end by the original distinctness.

## 3. Between target bins

For each surviving ordered bin pair discard its first two and last two intervals in the source order, or the whole list if shorter. Consider two target bins J and K in cyclic order after the same source I. If retained intervals to J and K meet, the first two of the J list and the last two of the K list **before this discard** have all four source intervals in this order and disjoint. Within the two lists the target order is reversed.

Choose one source tip per record. In cyclic order write the eight sites as \(x_1,x_2,z_1,z_2,a_1,a_2,b_1,b_2\), with the a sites in J and b sites in K. Take the four crossings \(x_1a_2,x_2a_1,z_1b_2,z_2b_1\). As in [the four-jump calculation](many_prescriptions.md#3-which-contacts-can-interact), omit the four short gaps and follow
\[
                       x_1,a_2,b_1,z_2,a_1,x_2,z_1,b_2,x_1 .
\]
This is one circuit. Vary just the tip \(x_1\) between its two options, leaving all indicated orders unchanged. This gives the same pairing at the six ends of I,J,K. For example the initial end of I is joined to the final end of J in both. The price changes by a nonzero residue modulo g because the two paths to \(a_2\) have prices zero modulo g. These states use only the three bins and at most five paths. This is impossible.

Thus the remaining intervals are disjoint even across target choices. The discarded terms number at most \(4k^2\), proving the assertion. The roles were separated initially so no target lies on any selected interval.

## 4. Combining with matching estimates

Suppose for the specified bins the number of disjoint proper paths of length at most B with tips in different bins and price nonzero modulo g is at most \(M_1\). Suppose that a set of disjoint moving-end records as above with disjoint source intervals avoiding all their targets has size at most \(M_2\). In this paragraph record supports include their three paths, with interiors private **between** records.

Take disjoint open components W with fresh contacts as in [the preparation for many bins](many_fresh_bins.md#1-scope-and-reduction), using now the bins of this test. Require each W to have at most T sites and at most \(T^2\) distinct fresh contacts, each fresh site used at most T times, with \(T+1\le B\). A proper passage between two fresh contacts uses no other ring site and avoids all removed or protected sites internally. Extra incidences at exterior sites need not be used in these passages.

Apart from components accounting for
\[
                           O(T^3(M_1+M_2+k^2))
\]
fresh positions in all, **every** W meeting at least two bins has all its proper prices between different fresh sites divisible by g, including prices between sites on one bin. Indeed first choose one violating cross-bin path per component if possible. Thin for distinct tips at a factor at most \(2T\) and apply the first matching bound. Else a same-bin violation gives a record by taking any third fresh contact in another bin, since the same-bin prices agree with their separation modulo e. Choose one per offending component, thin for distinct tips at cost \(3T\), apply §§1–3 and then the second bound. Charge at most \(T^2\) positions per omitted component. No comparison treats all the possible paths in one record as independent.

In particular such surviving components require additional exterior incidences for fullness by [the contact tree test](contact_tree.md), when the order with contacts is below N. [Controls](check_moving_hulls.txt) check the two- and four-rung changes, overlap arithmetic and the disjoint selection.
