# A bounded depth for repeated large three-contact pieces

30 December 2026 UTC. This removes a large-price exception in the study of very narrow menus. The reduction selects a smaller **actual** graph with the same maximum terminal path before doing the ordinary width descent. All later deletions used for minimality are made in that fixed smaller graph. No deletion is justified merely by success of an auxiliary fold.

## 1. The terminal comparison used here

Suppose an ordinary terminal chain below the [one-defect minimum](terminal_comparison.md) N has maximum P growing and longest full interval of width at most \(P^{1-\epsilon}\), for fixed \(\epsilon>0\). Drop exterior unit leads if needed, shifting by at most two, to have two bivalent ends. Retain a fixed longest simple passage Q between those ends. Among subgraphs retaining Q and having minimum degree at least two with all nonterminals of degree at least three, take one with fewest edges. It exists by the hypotheses and is still below N. Both terminals are bivalent. Its component containing Q suffices. The one-defect comparison forbids hanging parts off the block chain, and the [series test](general_pole_geometry.md#physical-bodies-and-decomposition) gives a genuine ordinary chain again. The longest interval cannot increase under this restriction. In particular the [width exit](rigid_width_exit.md) applies, decreasing \(\epsilon\) a little to allow the initial shift.

Use the prescribed-derivation version there, so every occurrence is an actual region with its original interior incidences. Use its rigid occurrence B, with true maximum b and longest interval width w. Its logical opening G, with the terminal marker restored only for topology, is simple and 3-connected. For some fixed \(0<\kappa<1/10\),
\[
       w\le b^{1-\kappa},\qquad
       \sum_{\substack{e\in R-Z\\ e\ {\rm nonbare}}}p_e
                                         \le b^{1-\kappa}        \tag{1}
\]
on every simple logical path R avoiding the marker, where Z consists of at most two exceptional slots. Here \(p_e\) denotes a genuine whole-slot maximum. The fixed initial Q may miss this occurrence completely. If it uses the open part, it traverses the occurrence between its own terminals, by privacy.

### Regions in this fixed opening

Use connected sets U of logical vertices, with exactly three distinct outside neighbors \(x,y,z\), and all actual edges inside U and from U to those contacts. Call x the base. Use these conditions.

* There are one or two edges to x, one to y and one to z. All three contacts and U avoid the marker ends. Take U and these incident edges off the exceptional slots Z. In G, x has at least two other neighbors outside U, while y and z each have at least three other neighbors outside U, all counted without the marker.
* Q misses the interior, including all the open parts of the included slots, and uses none of the indicated edges. No contact is required to be off Q.
* With a single edge to x require the following extra condition. The graph retaining the full interior and all three contacts, with y and z identified and no edges between contacts used, is simple and dyadic-free. A successful larger fold at the labels, retaining the indicated incidences, suffices.

Write \(p(U)\) for the largest physical price among the three **proper** pairs of U. Each proper passage has the two indicated contacts as ends, with all other logical sites in U. Take the true whole slots of the indicated edges. The third contact cannot be visited.

The families used simultaneously at one stage have disjoint nonadjacent U's, and the bases are distinct. Other contacts may repeat. Compressing any such family into trivalent centers preserves simple 3-connectivity by [the compression lemma](three_contact_bill.md#2-compression-and-a-weight). Indeed any site loses at most one in logical degree through simplification, since it is at most one base. A site losing one had degree at least four. Every incident contact therefore has two other neighbors after compression, counting the marker for simplicity of the completion.

If a family is taken **inside** a parent U, require that each of its three contacts also lies in U and the open child avoids the inner neighbors of the parent boundary edges. This ensures that the boundary remains unchanged. No such requirement is made of the first family in G.

## 2. Why a forced entrance cannot carry the marked star

Here are the incidence checks needed in [the three-contact routing lemma](three_contact_marks.md).

1. At y or z the inward logical neighbor has at most two other neighbors in G. Otherwise delete that **whole** incidence slot in the original minimizing graph. Deletion includes all its open vertices, retaining its two poles. Both still have at least three distinct surviving physical incidences from the other logical edges. No other surviving site loses an edge, and Q is intact. This contradicts the choice in §1. The proof does not replace the slot by a unit edge.
2. In the single-incidence case at x, its inward neighbor also has at most two other neighbors. Otherwise in the successful fold omit x and its entire incident slot. All remaining interior sites are full. The identified vertex has at least two incidences and is the only possible low site. This is a nonempty smaller one-defect contradiction. It is here, separately, that the successful fold is used.
3. At a cutvertex h of the logical induced graph on U, every component of \(U-h\) must see at least two different exterior contacts by 3-connectivity. Hence the two sides have one incidence each to x and one each to y or z, with no remaining exterior edge at h. Into either side h has at most two neighbors. If one side supplies at least three, retain it and h and delete the other side with every incident slot, again from the original minimizing graph. At h at least three incidences survive. At x the two outside neighbors and one retained edge into U suffice. The other affected label has its three outside neighbors. This deletion preserves Q and contradicts §1.

The same bounds hold after compressing children. Surviving vertices cannot gain neighbors, and a former cutvertex retains the side bounds. More explicitly, a cutvertex other than a new center was already a cutvertex since paths avoiding it survive contraction as walks, and each new side there comes from a single old side. A cut at a new trivalent center cannot have three neighbors in just one side, since another side also has to meet it.

## 3. A uniform bound on the depth of branching

Fix a large threshold D. Take any finite tree of the above regions with sixteen children at each internal node, all leaves at depth l with \(p(U)\ge D\). Assume the children at every node meet the simultaneous requirements of §1.

At each leaf, two of the three contact pairs have price at least \(D/2\). Indeed [approach the longest path](three_contact_bill.md#2-compression-and-a-weight) from the third contact, up to its first interior hit. Use either tail. Therefore there is a contact such that **every** passage type using that contact has a maximum at least \(D/2\). In the parent compression, mark the edge from the corresponding center to that contact. The claim about a pair is the existence of some high choice on it. We do not require every realized price to be high.

Inductively at height i above the leaves we obtain a contact such that either pair using this contact has a proper passage with
\[
                                2^i
\]
independent whole leaf menus, each of maximum at least \(D/2\). Indeed compress just the sixteen children at this node, marking the edge obtained for each. These are sixteen distinct internal edges, and §2 licenses the three-contact lemma. From **each** contact of the parent it gives a proper passage to some other contact through at least two of the marked edges. Its two chosen centers are distinct. Expand them by induction, fixing all other used centers at any one permitted proper passage. Their supports can meet only at designated contacts on the route. All choices avoid each center's unused third contact, including when it is used elsewhere in the route. Thus every input contact belongs to a pair with the asserted independent family. On three sites at least two pairs are obtained, and their common contact gives the inductive assertion.

At the top compress the root and take a cycle through the marker and the root's marked edge. This exists by 2-connectivity. Open at the marker and expand. We have \(2^l\) independent whole menus on **one actual terminal route of B**. Different routes used to find the marks need not coexist.

The [three-contact physical menu bound](three_contact_bill.md#1-physical-prices) applies to each leaf pair individually. It gives a unit change and excess cardinality at least maximum divided by an absolute F. Here each included slot has at most two incidences per physical pole. Fixed entry and exit edges are permitted. As in [the arbitrary-path proof](three_contact_bill.md#3-the-path-bound), pair the menus arbitrarily. With \(H=\lfloor D/2\rfloor\), take an H-integer window holding at least \(H/(2F)\) prices on the first term of each pair and any unit step on the other. Each pair sum has diameter at most H, difference gcd one and excess cardinality at least \(H/(2F)\). For
\[
                         2^{l-1}\ge128 F
\]
the sum has excess cardinality budget at least \(64H\) and diameter at least as large. By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) there is a full interval of width at least H. Consequently, as soon as \(D\to\infty\) with \(D/w\to\infty\), this depth l is impossible. We may take one fixed positive integer l throughout.

In this argument the upper level received a **choice of a pair for each specified single entrance**. The wheel obstruction of the three-contact lemma is the reason not to assume three such choices without the checks in §2.

## 4. Selecting a place where all large restorations cost only a bounded count

Fix
\[
                \eta=\kappa/(4l+8),\qquad D_i=b^{1-i\eta}
                    \quad(1\le i\le l+1).
\]
Start with G at level zero. Whenever possible, take sixteen simultaneous regions of price at least \(D_{i+1}\) inside the current level i. Continue separately inside **all sixteen**, keeping exactly the data of §1. If no earlier stop were available, one of the initial regions would root a tree of depth l at threshold \(D_{l+1}\), contrary to §3. Stop at any unavailable step. This is a bounded-depth selection, with no price redefinition at a child.

At a nonzero stopping level i, take the node U there. There are fewer than sixteen allowable simultaneous children at the next threshold. Further, we can prescribe **one fixed pair of contacts of U** with the following two properties.

1. The maximum p for proper passage through U at this pair is at least \(D_i/2\).
2. Every such passage is usable between the two terminal sites of B together with an independently usable unit change outside U.

To see this, compress U by itself together with the other fifteen **level-one** regions outside its own level-one branch. These are still disjoint and nonadjacent. Any duplication at a base of U occurs strictly within its own level-one region when \(i>1\). Thus the condition on contact degrees after compression still holds. Mark an edge of U forcing price at least \(D_i/2\) by the first paragraph of §3. Similarly mark one edge forcing \(D_1/2\) in each of the fifteen others. All these edges avoid the marker ends. The prescribed-edge test in [three-contact routing](three_contact_marks.md#2-the-prescribed-edge-test) works here with the first marked edge fixed as well as the marker. At most one of the other edges is forbidden. Choose a circuit through these three edges and open it. The other high center supplies a unit pair by the [bounded-damage turn test](three_contact_bill.md#1-physical-prices). The turn at U supplies p. Fix every other passage. These are the required choices. Neither the initial Q nor a fictitious connection closing the marker is needed.

We always have \(p\le b\). Maximizing the true price **between the chosen pair**, all but \(O(b^{1-\kappa})\) of its length consists of bare logical steps by (1). At \(m\) equal to that bare count we thus have
\[
                 m\ge D_i/3,\quad
          b^{1-\kappa}+w +D_{i+1}=O(m^{1-\eta/2}).
\]
Indeed \(D_{i+1}=b^{-\eta} D_i\), and \(D_i\le3m\le3b\). At a stop at level zero take the [original reserved route](rigid_width_rank.md#1-choice-of-route), with \(m=b^{1-o(1)}\), giving these last upper estimates too.

## 5. Application to sparse-label restorations

At this stop suppose \(H_0\) is a set of h labels. We permit adding at most a bounded number of extra permanently damaged sites, including the inner neighbors of a nonzero stopping region's boundary. Consider pairwise disjoint, nonadjacent logical interiors V at different bases x outside \(H_0\). All three contacts are in the stopping graph, which means **in U** in the nonzero case. Each V has its full set of original incidences except at its contacts. These are precisely x and some labels in \(H_0\). In particular no V contains a permanent damage or a marker end. Suppose

* x retains two other logical neighbors outside its V, apart from the marker,
* folding the label ends of V to a common vertex with the whole indicated slots is simple and dyadic-free, and
* the only permitted overlaps are at the actual contacts.

Then **at most \(O(h+1)\)** of these V have maximum over proper contact pairs at least \(D_{i+1}\). In fact 3-connectivity forces at least two distinct labels in addition to x. At the folded vertex and x separately the physical incidence count is at most two. Otherwise keep the whole side, pruning the other end if a leaf. All remaining sites except possibly one are full, impossible by the strict comparison. Thus there are two distinct labels and at most four logical incidences as required.

Here is the explicit exception count. If working in G drop V's meeting a marker end or an end of Z, including those using a slot of Z at the boundary. This costs boundedly many interiors or bases, since a boundary slot uses its inner end. Drop also any bases equal to marker ends or ends of Z. If a label is a marker end or has fewer than four nonmarker neighbors it can occur in this family at most three times. Drop all such records. At the nonzero stop all original marker and Z restrictions already hold at V itself, and the boundedly many forbidden inner sites of U each cost at most one interior. In any case Q can meet at most \(2h\) remaining interiors with their slots. It has no end in them and any visit must go to a label because it cannot enter and leave at just x.

All other V satisfy precisely the child conditions, with Q the **same** initial passage. Thus at most fifteen of them can reach the threshold. The argument does not require every member of a local packing to have a bounded maximum. It bounds the number of those above the next threshold, relative to the actual cut.

This is a descent for the narrow-menu problem after a permitted initial minimization. The bound counts restorations at individual genuine logical bases, not arbitrarily many approaches funneled through one such base. No conclusion about unbounded width without the power saving in the initial assumption follows yet.
