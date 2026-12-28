# A bridge bivalent with at most one divergent success

Use the same growing reference hypotheses as [exact tagged cells](exact_tagged_cell.md), with the additional preliminary tests below in the sparse schedule. This local statement concerns a bivalent x of the continuing core whose extra directions are pendant, for instance an internal site of a bridge gap. Assume there are two infinite sides at x. An active success is an individual maximal original reference success with diverging physical maximum, including one beyond the bounded failed skeleton. Open those bounded failed skeletons for counting. Count the actual disjoint maximal successful sides, rather than counting their common projection to a single visible group owner.

The following alternatives suffice whenever x has at most one active success in its own group.

* There is a finite power arm from x to an actual external label, using only its private group.
* There is an active success directly based at x, usable as the original W.

The same conclusion applies to a larger group if some single open direction at x meets the hypotheses below. The argument does not extend by merely counting one projected tag per group when several active successes lie inside it.

## Preliminary tests

Use the reference G in the original logical graph, sparse C and later Y. Keep all visible group edges and all actual direct contact slots. Keep the old failed parts with maximal old successes as in [the inheritance statement](priority_separator.md#which-failures-at-a-reference-cut-can-be-new). All these supports apart from open successes have fixed finite logical footprint in any one test, and all ordinary slots on a visible group and its direct contacts have finite maximum by [direct transfer](live_cap_transfer.md#direct-price-transfer). The bounded-price fold on \(C\cup Y\) therefore applies to the entire physical part obtained by **omitting** the active open successes, with their leads. All bounded old success prices are finite in this sense, irrespective of physical volume. Failed skeleton edges are bare, and direct contacts there are covered by the same connector mean using a contact in a different group. If there were an old failure using no active success, its opening would be bounded, impossible by the fixed-price projection.

We require also the following two sparse tests on the reached part.

1. No nonbare reference G edge off T with two disjoint tag paths from its respective ends survives. This is the preliminary access test of [the low gcd note](tagged_low_gcd.md#all-live-turns-are-bare). Consequently at a visible site w bearing an active success, a later Y contact must be bare unless it has already been paid. Indeed two disjoint open occurrences at the same surviving y off T give the test at the first edge wy, with the other tag path using the second occurrence via y. There are only \(o(n)\) distinct labels y. For y on T, a nonbare edge to a marked w already gives the forbidden nonbare approach. A maximal disjoint family of such two-site occurrences has size \(o(m)\) and deleting the whole family hits every such edge. Put these preliminary deletions in S before calling its labels paid.
2. At a single site w an active W cannot coexist with a nonbare direct contact to \(C\cup S\) or with a second active W. The four offsets give an opening between their real labels. Each W has at most one lead and the direct slot has at most two by [lead accounting](exact_two_sites.md). Price two by duplication would already be covered by the fixed-price test. For a divergent opening both prescribed arms are adjustable, so [mixed entry](true_slot_mixed_entry.md) excludes positive linked families. At a hidden failed site include its bounded failed access off G, trimming to its G joint as in [the tagged schedule](tagged_infinite_block.md#why-the-extra-test-is-sparse). Equivalently at such a site use the old terminal bridge classification whenever this is the terminal leaf. W here is genuinely active, so it is not the exceptional bounded one-site R. Include the same test for a W pair connected by a bounded bare path off T in G. Only the two-adjustable-end case, not a joint fold on arbitrary pendants, is used.

Each of the tests uses bounded connected footprints and the usual thinning and [bounded-footprint separator](two_contractions.md#one-cut-for-all-bounded-obstructions) at the reference stage. The role of membership in Y in the first test is read *after* imposing the tests on all indicated edges. No assertion that all Y is a sparse cut relative to m is required.

## The degree check

If there is a direct contact at x, use its finite power from [direct slots](true_slot_contacts.md#bare-chains-without-any-mixed-opening-input). If there is an old success at x use it, either as the stated active alternative or by taking a power on its bounded-price fold. A direction with no active success likewise restores its entire finite-price group with both its true direct and old exits. As in [finite side entry](finite_side_entry.md#reading-a-group-with-a-tag) this gives a full pole with at most one lead and a finite power. The ordinary terminal power comparisons are in [two edge rows](two_edge_rows.md#actual-midpoint-choices).

Thus take a remaining whole direction at x with one active success, based at \(w\ne x\). Start with this direction and x. Remove the active success from w, including its optional lead. Keep all other incidences of the direction and fold their actual external ends to a fresh z. Let b be the number of surviving **physical** incidences at z. If \(b=0\), a visible open part would have needed a Y contact, and an old failed part needs a terminal opening involving two different decorations. Hence this would have been a successful side at x itself.

Let \(b\ge1\). The resulting connected physical graph R is simple and dyadic-free by the finite-price test. It has all internal stars full except possibly w. This site has lost at most two incidences, so its degree is at least one. Site x has degree at least one. We only need one direction at x. If x and z are adjacent or have a common neighbor, take the power one or two immediately.

If w is bivalent or full and \(\deg_R(x)+b\ge3\), merge x and z. The merger is simple with at most one bivalent and minimum degree at least two. A forced dyadic opens to a power from x to z, since R itself was dyadic-free. If w is a leaf, first prune it. It is joined to x by an internal route avoiding z, so its sole neighbor is not z. The remaining x,z graph is connected, and x still has at least one edge. If pruning lowers an internal vertex to a bivalent, the merged x,z degree is still at least three. If pruning lowers the merging degree to two, the unique deficit is there instead. The same comparison applies. Every opened route uses a genuine finite arm of R.

This leaves only the case
\[
                            b=\deg_R(x)=1 .
\]

## The single surviving incidence

Every other individually successful side would supply two distinct label incidences, by its own one-defect comparison and host connectivity. Consequently there is exactly one remaining direct contact, based at a site d and using a single slot. There are no other old successful sides in the direction.

First suppose the active W is below an old failed part. The terminal failed-block classification inherited in [priority separator](priority_separator.md#which-failures-at-a-reference-cut-can-be-new) requires a terminal failed bridge, with an active W and a rigid D or an R as in [the leaf classification](failed_depth_projection.md#classification-at-a-leaf). R would require another successful side and two finite label incidences. Thus the one contact is bare D at \(d=w\). It is a C contact outside the reference core G. There cannot be any nonempty visible part in the direction, since that would require another direct contact to Y. There is just one terminal failed leaf, because each terminal leaf needs an active W for its unbounded opening.

All old failed edges are bare. No failed nonbridge can occur in the direction. Each would have to be exact and would require additional internal bivalent decorations, unavailable with the single D and W already at the terminal leaf. More explicitly any internal bivalent off its two continuing poles needs a full star via a direct contact, an extra success or another failed continuation, whereas the failed nonbridge has only its single allowed continuing site. The exact nonpath has at least four such bivalents by the parallel decomposition. Thus the failed part is a bridge path to w, and an intermediate site would have degree two with no extra incidence. The path is one bare edge. The D gives a finite price two at x.

Otherwise there is no old failed part, since any one would need the active W. The direction consists of a visible finite logical graph K at x, the W at w and the one direct slot at d. Its label y must be in Y by return-core visibility. The three possible places in K with exterior neighbors are x, w and d. No terminal of the reference is internal.

Every nonbridge block of K would be on the block chain between x and w. Indeed an open branch off that chain would meet the host outside it only at its sole attachment and possibly y, since x and w are on the chain. This contradicts 3-connectivity of the logical host. All omitted incidences are at marked sites outside the retained open part, and the host has sites outside this finite support. On a block of the chain there are at most three bivalents, projecting x,w,d to the block. An off-block component touching none of these three sites is ruled out by the same one-site separation. Every other site has its full logical star within the block.

But such a block has two disjoint tag paths from different corners, one toward w, the other toward x and then into an infinite side of the trunk. These lie in the reference G and miss T. It must have an exact pair by [variable patch cut](variable_patch_cut.md). An exact nonbridge has at least four bivalents, since it has at least two parallel alternatives each with at least two interior bivalents. This is impossible.

Hence K is the single path from x to w, with no other branches. In the reference return core w needs degree at least two because it is not a surviving start. The only possible other reference incidence is the direct edge to y, so \(w=d\). The intermediate sites cannot have degree two in the host. Thus K is just the edge xw. It is bare by the two-tag access test, one tag at w and one in an infinite direction via x. At w the direct slot must be bare. Indeed if y survived the preliminary deletion this follows from the repeated-contact test, and if y was paid it follows from the W and nonbare-slot test at w. This again gives price two.

## Consequence and unresolved step

If every bivalent in a bridge gap had at most one active success in its whole group, the sites lacking a finite power in a private group could not be consecutive. Each such site would have a W directly there and the adjacent-pair offset test would give a W,W opening between two adjustable arms. Hence [the signed deficit bound](exact_tagged_cell.md#stronger-signed-count-and-a-necessary-bridge-deficit) excludes the stationary two-ended case with complete nonbridge cells under this extra assumption.

The need to handle multiple active successes in one group is genuine for this proof. Deleting two at different bases can leave two distinct bivalents even after merging x with the finite-contact apex. A budget of a single bivalent cannot be spent twice. No assumption that a tag is certified by one large-price witness controls the number of other large successes in the same group. The pure double ray requires the following extra argument.


## A double ray of bridges alone

Under the same one-active-success assumption, a stationary pure bridge double ray is excluded as well. At each site with a finite private power price choose one measurably, and write P for the probability that the root has such a price under stationary translation of the oriented double ray. The root here is sampled on the core alone. This is the usual base mass transport restricted to core sites, with a fair independent orientation. The core has positive base probability on this component event by nearest-core transport. There are no adjacent missing prices, so \(P\ge1/2\).

Keep only prices at most K. On n consecutive sites, place \(i+p_i\) and \(i-p_i+D\) for these retained marks, with D a fixed power greater than \(2K\). A same-sign collision would give twice the larger price on the real connecting segment and two arms. A mixed collision would give D. The [finite-price projection](live_cap_transfer.md#the-finite-arm-recurrence-with-other-ws-present) excludes all such pairs, including actual endpoint coincidences. Thus the retained count is at most \((n+O_K(1))/2\). Take expectations, let n and then K increase, and obtain \(P\le1/2\). Equality and absence of adjacent missing prices force exact alternation almost surely, since otherwise a consecutive pair of marked sites would have positive probability.

On the marked parity write \(p_i\) for the chosen powers on the rescaled line. Its stationary law is obtained by restricting to a marked origin and shifting by two. For all \(i<j\) one has
\[
                      p_i+p_j+2(j-i)\ne 2^a                      \tag{1}
\]
at every power. In the original physical comparison the sum is at least four.

### The forced ruler and its infinite mean

The probability of a unit mark in this law is at most one half because two consecutive unit marks violate (1). The probability of an even mark is also at most one half. At the even sites use the powers \(p_i/2\) in the same bounded-price two-image count, now at distance \(j-i\), as a violation after doubling would contradict (1). Thus units and evens strictly alternate. Restrict to the even marks, shift to the corresponding parity and halve their prices. This is again a stationary line obeying (1), since the previous sum is twice the new one. Iterating gives
\[
                     \Pr(p_i=2^k)=2^{-k-1}\qquad(k\ge0).
\]
In particular the mean price is infinite.

At a site with \(p_i\ge2\), no other available finite private price c can be one modulo four. If it were, for a sufficiently large power D the integer \((D-c-1)/2\) would be positive and odd. The mark there from i is a unit, by the first alternation. The resulting physical connector and two actual arms close at D. This test applies to any other realized finite price in that group, even via a different terminal label, since the unit arm belongs to a different group.

### Bounding a marked price directly in the comparison graph

The comparison yielding a finite mark here has a useful extra feature. If the selected arm is not a bare contact or the two-edge option, it can be read in a connected finite physical graph R with two terminals x,z and all other vertices full except possibly one bivalent. For the one-active case use the graph in the degree check before merging x,z, pruning w if it is a leaf. For a completely bounded-price direction simply keep it with its label ends folded. The direct-slot case is even simpler by the fixed true-slot interval. All the x,z prices of R are finite in the local-price sense, and each one gives a genuine arm to an actual exterior label. This assertion uses the complete original group data at a fixed transfer. It does not treat an infinite price arm as a real path.

There is a constant B such that if the maximum x,z price of such R exceeds B, its menu contains four consecutive integers. Indeed trim leaf terminals successively, keeping their edge costs as a fixed offset. Stop if the terminals meet or an edge between two leaf terminals is all that remains. Every removal changes just the new terminal degree. Unless the next site is the other terminal, it has degree at least two after the removal, except when it was the unique extra bivalent. Thus at most three terminal edges in total can be trimmed. The remaining nontrivial graph has terminal degrees at least two and at most one further bivalent. A growing maximum forces the union of its terminal paths to have growing order, so [consecutive prices](consecutive.md) with four terms applies. The original terminal prices restore the same offset. The comparison graphs here obey the stated order convention, by folding actual smaller groups and discarding an active body when applicable. If a terminal coalescence stops the procedure, all original prices are already bounded by three.

At a site with \(p_i\ge2\) four consecutive finite arm prices are impossible, since one is one modulo four. The same bounded-run argument applies when the marked power is supplied by a nonbare direct contact. Consequently the selected \(p_i\) are uniformly bounded at the marked sites, contradicting the forced distribution. This proves the pure double-ray contradiction under the one-active-success assumption. It uses no integrability of the logical or physical order of the off-core groups.

## Controls

The [finite checks](check_one_active_bridge.py) exercise the leaf pruning and terminal merger on labelled graphs through six sites, the path-end degree calculation and the forced-ruler price calculation. The [receipt](check_one_active_bridge.txt) compares actual allowances only. It does not simulate any unbounded old support or establish the one-defect hypothesis.
