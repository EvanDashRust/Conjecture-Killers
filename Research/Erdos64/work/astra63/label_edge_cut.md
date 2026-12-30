# Only two-edge cuts at the original deleted labels need an extra charge

30 December 2026 UTC. This removes the ambient three-neighbor assumption from the [folded estimate](folded_t3_count.md) and [its transfer](unmerged_t3_count.md), at a specific price. It isolates cuts having exactly **one** edge at an original deleted label and **one** further edge to the rest. Two-vertex separations in general, two-edge cuts internal to the retained graph and all maximum degrees are unrestricted. We give the local comparison details since the distinction between a lead at a near and at a far end matters here.

## 1. Statement

Let X be finite simple and dyadic-free of order at most the one-defect minimum N. Take real vertices Y, \(h=|Y|\), and put \(U=X-Y\). Mark d sites of U including two distinct connected terminals x,y and all sites of degree below three **in X** outside Y. Put m equal to the maximum simple x,y length in U. Write K for savings from m in U, including zero, and \(q=|3K-K|-1\). Let L be a sufficiently large integer with \(2^L\ge16(2+\mu)\), where \(\mu\) bounds all simple path lengths in U.

Call a nonempty connected set F of unmarked vertices a pocket here if
\[
                     e_X(F,Y)=1,\qquad e_U(F,U-F)=1.            \tag{1}
\]
Counts are edges. Let z be the maximum number of mutually vertex-disjoint such sets. Then
\[
                    \boxed{m\le C L^{250}(q+d+h+z+1).}         \tag{2}
\]
With one actual apex \(h=1\), exponent 200 suffices. If a simultaneous replacement of all the Y ends by a single vertex yields a **simple dyadic-free** graph, with no incidence lost in this replacement, use exponent 200 and omit h. Edges wholly within Y are irrelevant to that last graph. No (W) or (V) premise is used.

In particular it suffices that every nonempty set of unmarked sites has three outgoing **edges**, even if its contacts repeat. More generally, a component attached to the retained graph by one edge and to Y by one may cost a mark. A component attached by one edge and by two to Y, or by two and one respectively, has no such automatic cost.

Restrict U to the terminal component, keeping Y and all incidences of that component. This preserves the path menu, and no new pocket appears. Each set of (1) is the entire far side of a bridge in that component rooted at x. Indeed it misses x and has just one edge to its complement in U. The sets are laminar, so the inclusion-minimal ones are disjoint. Mark one site of each. All further tests have at most \(d+z\) marked sites and no remaining pocket. Thus we may suppose there is none.

## 2. What the comparisons actually use

Use the [embedded matching proof](t3_positive_matching.md) and [the tripod charge](ancestral_signatures.md). The only uses of the three-neighbor test needed in these inputs are to obtain and use the restorations. We make two changes.

### Either one-lead placement

At a successful fold consider a connected off-core side B with its joint r and a folded end v, retaining all actual incidences at B. All B sites are unmarked and full in the retained graph, and there is at least one joint incidence. There must be an incidence to v since otherwise B and r, pruning a possible leaf r, violate N. The same argument bounds the incidences to r and v by two each. Indeed if one end is full only the other can be low. All support graphs here are strictly smaller, omitting all but at most twenty path sites and adding at most one new vertex.

Whenever the count at v is two, this is a W restoration of [short strands](unbounded_group_strands.md#physical-setting) after pruning the possible joint leaf. W here is the **type of graph** with a pole and at most one lead.

If the two counts at r,v are two and one, respectively, remove the leaf v. The resulting connected pole on B and r with second terminal the inward neighbor u of v has both degrees at least two and full internal stars. Make a copy, use its r terminal as a new vertex next to the real base by one edge, and identify its u terminal with the common v. This uses the original number of sites and gives exactly the same r-to-v prices. Replacing different arms this way preserves simplicity and dyadic avoidance. Outside cycles can use a changed arm only in full between the same two distinct terminals, and its interior is private. Inside cycles are old. The bare core stays untouched. Thus all the price and congruence exclusions of the short-strand argument apply. Its individual fresh comparisons need only the indicated poles and bounded connectors, paid by the omitted P sites as in [the order check](t3_positive_matching.md#1-hypotheses-inherited-under-refolding).

If all labels available at B were original Y sites, the remaining case of two leaf ends is impossible by (1). The point requiring care is that the extra folds in the matching proof also use labels **on the longest path P**. A double lead to one of those sites has not been ruled out by (1).

### Pricing a prescribed path label regardless of placement

Take any such successful component comparison. Let its unmarked interior have ordered fresh feet on P, and keep one incidence whose final label is a specified older site h' on P. If the inward end belongs to the fresh-foot return core, use the direct unit there. Otherwise let r be the joint of its hanging component B. In the small-matching and main scans there are at least two fresh feet. Thus r is an interior site, since every fresh foot's neighbors lie on proper passages through the connected interior.

Even in the two-leaf case there is a price from r through this side to h' of the form
\[
                     Q+e,\qquad Q=1,2,4,8,\ldots,\quad
                                      e\in\{0,1\}.              \tag{3}
\]

Write u for the inward end at h'. If r has two incidences use \(a=r\) and retain r with its two internal edges. Otherwise put a equal to its sole neighbor in B and omit r for this test. Remove the folded end altogether. If \(a=u\) use the two-edge path. If au exists use that edge between a and u. Otherwise add au. The minimum degree is now at least two with at most one bivalent. Indeed a and u both had degree at least two except that, with a single r incidence, a may also have lost the **other** folded incidence. Then it had degree at least one and is the only possible remaining bivalent. Outside a,u at most that same other incidence can be missing. Thus a dyadic uses the new edge and opens to a path of price \(Q-1\). Restoring the fixed last edge and the possible first lead proves (3). This is an actual path in U ending at h', so \(Q\le\mu\).

## 3. The small matching after new labels are introduced

Take the failure assumption for the folded goal with exponent 200 or the separate-label goal with exponent 250, at sufficiently large L. In the former use the original apex as the only initial label, and set \(h_*=1\). In the latter use every Y site separately and set \(h_*=h\). An empty Y is already [the ordinary signed count](linear_signed_count.md), so assume the initial set nonempty. The tests below keep genuine U stars outside the exceptions. The original graph or fold need only have order **at most** N, since the auxiliary tests are strict and the original U omits an apex or a label.

Follow the [matching proof](t3_positive_matching.md#2-excluding-a-small-matching), using [separate labels](unmerged_t3_count.md#extraction-with-unmerged-original-labels) when applicable. Neither the preliminary physical counts nor any of the ordered extraction after the small matching uses a three-neighbor condition. Suppose the positive matching has fewer than \(m/L^4\) records. The preliminary label set \(H_1\), including the initial labels, then satisfies
\[
                  h_1=O(m/L^4+L(q+d+h_*+1)).
\]
Every remaining component under consideration has at most two fresh feet. With two, every proper path between them costs their span. Such a component always has a neighbor among the initial labels.

Among these two-foot components call a component bad if its fold at \(H_1\) fails or if it sees a member of \(H_1\cap P\). Take a maximal subfamily of bad ones with disjoint pairs of feet.

* Failed folds cost \(2Lh_1\) members by the fixed-power projection.
* For the others count each pair at its smallest splitting node. At each fixed depth use [the two tripod scans](ancestral_signatures.md#two-scans) on the pairs at this depth, using (3) at the chosen h'. A proper passage between the two fresh feet through r exists by the definition of the core. The positive-saving hypothesis in that count was needed only to ensure \(q_J\ge1\) for a participating node J containing both the pair and h'. Even with exact fresh passage it holds here. Indeed the three pairwise distances of the tripod cannot all equal their P spans. Its middle leaf in P order has a strictly positive leg, whereas the spans add exactly. Since no price exceeds its span on P, some substitution gives a positive saving.

There are at most L depths. Thus the total cost is \(O(Lh_1+L^3q)\). Add both feet of all these components to obtain \(H_2\) of size \(h_2=O(Lh_1+L^3q)=o(m/L)\).

Every component still having two fresh feet had these same two at the earlier step, its fold succeeded, and it sees no path label of \(H_2\). In particular all the restorations on its exact two-terminal core now have the permitted form of §2. The short-strand conclusion forces the span to be at most three and the bare core to be a path. The span is at least two, and two gives a square, leaving just three.

Now use the disjoint twenty-site groups in the matching proof, avoiding \(H_2\), and in each take a subinterval with ends outside the strict interiors of the surviving three-spans. Keep the chosen subinterval, the components meeting its internal sites and all their contacts. Fold their label ends at \(H_2\) jointly together with the direct contacts from interval interiors. The use of (1) in this test is as follows.

* For a remaining two-foot component, its proper core is part of the interval core, since the transit substitutes in the interval itself. The parts hanging off that transit touch only initial labels beyond their respective joints, as just shown.
* A component with a **single** remaining fresh foot attaches only there in the graph with the folded vertex deleted. Its folded end receives at least one initial-label edge. If any further edge goes to an old P label it already has at least two incidences on a successful fold. Otherwise all its folded contacts were initial, so (1) again excludes two leaf ends.

Consequently, in a successful test the short-strand hypothesis holds at every internal bivalent. Every through length in the interval core is exact by substitution and the coordinate triangle inequality, as in the original proof. The interval is longer than three, contradicting that conclusion. The failed interval tests cost at most \(2Lh_2=o(m)\) groups. This contradiction proves the required matching bound.

## 4. Finish at one or many labels

Return from the temporary label enlargement to the ordinary extraction, with \(O(L(q+d+h_*+1))\) labels H. At its final common depth use [the tripod scans](ancestral_signatures.md) with (3) once more, now on the positive records. **Remove all records touching an old P label before applying a difference-gcd test to any rung.** This loses \(O(|H|+L^2q)\) records. All remaining E sites have full stars with exterior contacts just the fresh feet and original label incidences.

With a common safe apex use [the middle subpiece test](t3_positive_matching.md#3-removing-the-extra-feet-from-a-congruence-test). In that subpiece every internal star is present except for original label contacts. An off-core side meets only one joint and those labels, so the proof in §2 applies. Hence the difference gcd in each orientation is one or two. For the end test in [the folded count](folded_t3_count.md#4-end-prices-inside-this-ladder), each nontrivial arm can be used with its original placements. The donor argument already allows leaf ends. Thus the same proof gives the exponent 200. The privacy needed for the power test at the chosen two ends is in a **single** successful original augmentation, even when the common apex represents many true sites.

For separate labels use each successful individual fold as a child, with the two to four fresh feet marked. Any set violating the no-pocket condition there lies entirely inside E, since the feet are marked. It would have the same two original boundary edges, and in particular its unique label edge goes to the original Y, not to a newly deleted P site. This contradicts (1) in the reduced case of no pockets. Apply the just-proved exponent 200 and [the separated signed ranges](unmerged_t3_count.md#signed-count-including-the-first-record-in-every-node). There are enough records after the old-label deletion, and this gives exponent 250 as claimed.

This is a written deduction including the earlier small comparisons. A single physical two-edge side may still have enormous order. Conversely the loss z is a count of disjoint open sets needing protection, **not their orders**. An arbitrary full graph can have many such cuts at a vertex. The [two-lead numerical obstruction](no_raw_fan.md) concerns that remaining geometry, not the one-lead test used here.
