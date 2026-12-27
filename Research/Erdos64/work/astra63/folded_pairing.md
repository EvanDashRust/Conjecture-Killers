# Arbitrary pairing and reassignment of the folded arms

This strengthens the [fixed-entry batch comparison](batch_retargeting.md) under the ordinary entry conditions below. A changed donor **need not keep its own entry**. It is permissible to permute entire folded bodies, re-pair their endpoints, assign zero, one or two joining edges to each, and use the original total lead budget. The proof uses the real rigid skeleton and the lexicographic robust-set priority there. A [fresh center comparison](fresh_fold_center.md) has less freedom at equal total, but needs no rigidity.

## Domain of the comparison

Take one physical expansion of a simple 3-connected logical skeleton T of order r with an actual global marker return and the slot privacy of [four-site counting](four_site_potential.md). Select a nonempty family of k successful sides as in [batch retargeting](batch_retargeting.md). Each occupies \(b_i\ge1\) logical sites off its three contacts. Use exactly two physical incidences at its entry \(v_i\) and one each at its two high labels. Retain the disjointness of all records including their entries and the condition that these are not labels of any record. Different records can share labels. Remove each open side and also its entry when the entry is cubic. Precisely:

* For a degree-four entry, put \(\sigma_i=0,\ w_i=v_i\).
* For a cubic entry, put \(\sigma_i=1\), and take \(w_i\) to be its one exterior neighbor, an ordinary cubic site outside all removed parts.

Assume the \(w_i\) are distinct, not labels, and not q. In the one-defect case q stays outside all pieces. Let R be the actual remainder. Assume the only additional bivalents in R are precisely the \(w_i\), with all labels still full. This is a simultaneous condition on actual degrees after deletion. The labels need not be private. For the following logical test, the sole exterior edge at a cubic entry must be a bare logical edge or the initial ordinary link of a physical serial slot. Its other end is either logical, or can be exposed by splitting that slot into the single ordinary edge and the remaining two-terminal part at \(w_i\). This is the usual placement at a cubic logical vertex with one physical incidence on each incident slot.

Write F_i for the successful folded piece on that side and \(L_i\) for its actual terminal lengths. Its two terminals are nonadjacent bivalents. It is simple and internally dyadic-free. Put \(t=\sum\sigma_i\). The sum of the deleted orders is
\[
                          \sum_i (|F_i|-2)+t
\]
and the number of lost edges is \(\sum_i |E(F_i)|+t\). These identities follow separately from (1) of [the reattachment proof](fold_reattachment.md). They require no two pieces sharing an edge.

## Freedom and exact outcome

Expose the required \(w_i\) first, using at most t new logical sites. Permit h further exposed sites from refinements in the unchanged exterior, where
\[
                              h<\sum_i b_i .
\]
Use only permitted refinements with the original physical returns. The outside logical graph remaining after all removals has order at most
\[
                            r+h-\sum_i b_i < r.                  \tag{1}
\]
The t removed cubic entries paid for all the required w exposures. The edges from these entries to their \(w_i\) are removed as single bare links, of zero robust cap count.

On these exterior logical sites choose **any** multigraph of k labeled nonloop edges, assigning one distinct donor to each edge and using all donors. Cover all the \(w_i\) by these incidences. For now leave q untouched. Give each donor a lead cost \(j_i\in\{0,1,2\}\), imposing just
\[
                             \sum_i j_i\le t .                    \tag{2}
\]
At each end use an identification or an ordinary edge with the two lead lengths summing to \(j_i\). Parallel and coincident labeled pairs are allowed. The new physical graph is simple. The donors have no edge between their two terminals and their interiors are disjoint. Each endpoint gains one or two genuine incidences. All inserted sites have degree at least three including the leads.

Write \(\mathcal C\) for the multigraph consisting of R with its **actual edges** and the k assigned edges. Every such assignment forces a simple circuit C in \(\mathcal C\), using at least one assigned edge, with
\[
  \left(|E(C)\cap E(R)|+\sum_{i\in C\ {\rm assigned}}(L_i+j_i)\right)
                                  \cap\mathcal D\ne\varnothing .   \tag{3}
\]
A pair of parallel edges can be that circuit. The real prices then give one simple cycle. In particular variations of the costs in (2) need not respect individual original budgets. All the choices in a single sum are independent.

## Why equality in the budget is allowed

The changes in both order and edge count are \(\sum_i j_i-t\). Below equality the prescribed degree check already suffices at either minimum. Assume equality. We show the robust vector decreases.

The old r logical sites give a robust r-set. Separately each original slot cap, after the permitted refinements, contributes its entire count at all sizes at least four. At any altered donor, the new cap contribution from that donor **including its leads**, considered as one two-terminal slot, is bounded above by that of \(F_i\) with a direct cap edge at its two terminals. This follows by the separation argument or the serial invariance: after closing, the extra ordinary leads and the closure give a path of one to three edges between the terminals of \(F_i\), whose internal sites have degree two in this capped slot. No robust four-set contains one of these sites. Any k-set within \(F_i\) robust after attaching the path is robust with the direct cap edge.

That direct cap on \(F_i\) is composed of the old slots of the side with the two labels renamed, together with one new bare edge at its two poles. It has only \(b_i+2\le r-1\) logical sites. The old slot interiors remain private. Therefore at sizes at least r every donor cap contribution is at most the sum of the corresponding old slot contributions. No equality of terminal prices across different donors is needed. The same upper bound for each unchanged exterior slot is immediate. Finally (1) leaves no independent contribution of size at least r on the new exterior skeleton. Relative to the original count there is a strict loss at size r and no increase at any larger size. The degree and earlier priorities agree. This proves that a dyadic is compulsory.

An internal cycle of a donor or R is unavailable. Otherwise each visited donor contributes one simple passage between different ends. Contracting just those passages gives one circuit, and conversely their physical disjointness permits every independent choice in it. This proves (3).

One can include q as an exposed target under the same count if it is legitimately exposed and exactly one of the \(w_i\) is instead left uncovered. There is still one bivalent. If all \(w_i\) and q are covered, the result is full, and at equality in (2) some endpoint receives two or more incidences since \(t\le k<2k\). Such an endpoint was at least bivalent in R, hence is now high. Deleting one of its edges yields a same-order strict edge decrease. The defect preference alone would not suffice.

## Common center and actual costs

For example, fix a common exterior logical site x away from q and all entries \(w_i\). Let \(\pi\) be any permutation. Put \(F_{\pi(i)}\) on the pair \(w_i,x\) and give this placement cost \(c_i\), with \(0\le c_i\le2\) and \(\sum c_i\le t\). Then for some i or some distinct i,j one has
\[
 \begin{aligned}
    &(P^R_{w_i x}+L_{\pi(i)}+c_i)\cap\mathcal D\ne\varnothing,\\
    \text{or}\quad
    &(P^{R-x}_{w_i w_j}+L_{\pi(i)}+L_{\pi(j)}+c_i+c_j)
                                                     \cap\mathcal D\ne\varnothing .
 \end{aligned}
\]
Indeed a simple circuit meets x only once. This test is on the same exterior R over every permutation and every charge vector. It permits the true total lead count, including when every \(\sigma_i=0\). It can be stronger to keep one center already present in the graph under the robust priority than to introduce a new one at the cost of an extra site.

The conclusion is a set of simultaneous constraints. It does not force any of the new cycles to make the original pairing or achieve the missing terminal price there.


## Local control

Run `python -B check_folded_pairing.py` with [the shared graph helpers](check_batch_retargeting.py). The [receipt](check_folded_pairing.txt) records 407 placement and lead choices, including 222 at equal order and 198 using an additional junction in the designated marker. The topology calculation counts robust sets directly at equal order. A second version uses two successful folds with private paths and checks the full physical cycle-length sets against independent donor prices, including eleven assignments with parallel labels. These are incidence and lifting controls, not a verification of a large minimum. The topology examples may have dyadics and the successful folds have extra bivalents.
